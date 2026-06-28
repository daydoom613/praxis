"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { api, type NBA, type Project } from "@/lib/api";
import { useDomain } from "@/lib/domain";
import { ConfidenceMeter } from "@/components/EvidenceTree";

export default function NBAInboxPage() {
  const { domainId } = useDomain();
  const [nbas, setNbas] = useState<NBA[]>([]);
  const [projects, setProjects] = useState<Record<string, string>>({});
  const [filter, setFilter] = useState<string>("all");

  useEffect(() => {
    Promise.all([api.nbas(domainId), api.projects(domainId)]).then(([n, p]) => {
      setNbas(n);
      const map: Record<string, string> = {};
      p.forEach((proj) => { map[proj.id] = proj.name; });
      setProjects(map);
    }).catch(console.error);
  }, [domainId]);

  const filtered = filter === "all" ? nbas : nbas.filter((n) => n.hitl_status === filter);
  const projectFiltered = filter.startsWith("project:")
    ? nbas.filter((n) => n.project_id === filter.replace("project:", ""))
    : filtered;

  const list = filter.startsWith("project:") ? projectFiltered : filtered;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold">NBA Inbox</h1>
          <p className="mt-1 text-slate-400">{nbas.length} recommendations — human-in-the-loop review</p>
        </div>
        <div className="flex flex-wrap gap-2">
          {["all", "pending", "approved", "rejected"].map((f) => (
            <button
              key={f}
              onClick={() => setFilter(f)}
              className={`rounded-lg px-3 py-1 text-sm capitalize ${
                filter === f ? "bg-indigo-600 text-white" : "bg-slate-800 text-slate-400 hover:text-white"
              }`}
            >
              {f}
            </button>
          ))}
        </div>
      </div>

      <div className="flex flex-wrap gap-2">
        {Object.entries(projects).slice(0, 6).map(([id, name]) => (
          <button
            key={id}
            onClick={() => setFilter(`project:${id}`)}
            className={`rounded-full px-3 py-1 text-xs ${
              filter === `project:${id}` ? "bg-violet-600/30 text-violet-300" : "bg-slate-800 text-slate-500"
            }`}
          >
            {name.split("—")[0].trim()}
          </button>
        ))}
      </div>

      <div className="space-y-3">
        {list.map((n) => (
          <Link
            key={n.id}
            href={`/nba/${n.id}`}
            className="card block hover:border-indigo-500/50 transition"
          >
            <div className="flex items-start justify-between gap-4">
              <div>
                <p className="text-xs text-indigo-400">{projects[n.project_id ?? ""] ?? "Unknown project"}</p>
                <p className="font-medium">
                  {n.recommendations[0]?.action.slice(0, 90)}
                  {(n.recommendations[0]?.action.length ?? 0) > 90 ? "…" : ""}
                </p>
                <p className="mt-1 text-xs text-slate-500">
                  {n.recommendations.length} action(s) · {new Date(n.created_at).toLocaleString()}
                </p>
              </div>
              <span
                className={
                  n.hitl_status === "approved"
                    ? "badge-success"
                    : n.hitl_status === "rejected"
                    ? "badge bg-rose-500/20 text-rose-300"
                    : "badge-pending"
                }
              >
                {n.hitl_status}
              </span>
            </div>
            <div className="mt-3">
              <ConfidenceMeter value={n.confidence} />
            </div>
          </Link>
        ))}
        {list.length === 0 && (
          <div className="card text-center text-slate-500">
            <p>No recommendations match this filter.</p>
          </div>
        )}
      </div>
    </div>
  );
}
