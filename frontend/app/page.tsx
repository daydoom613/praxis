"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { api, type GraphEdge, type GraphNode, type InteractionSummary, type NBA, type Project, type StudioStats } from "@/lib/api";
import { useDomain } from "@/lib/domain";
import { GraphExplorer } from "@/components/GraphExplorer";
import { ConfidenceMeter } from "@/components/EvidenceTree";

const PROJECT_NAMES: Record<string, string> = {};

export default function HomePage() {
  const { domainId, config } = useDomain();
  const [projects, setProjects] = useState<Project[]>([]);
  const [nbas, setNbas] = useState<NBA[]>([]);
  const [stats, setStats] = useState<StudioStats | null>(null);
  const [recent, setRecent] = useState<InteractionSummary[]>([]);
  const [graph, setGraph] = useState<{ nodes: GraphNode[]; edges: GraphEdge[] }>({ nodes: [], edges: [] });

  const highlights = (config?.ui?.graph_highlights as string[]) ?? [];
  const defaultEntity = highlights[0] ?? config?.demo_interaction?.subject_id ?? "105";
  const entityPrefix = config?.primary_entity?.id_prefix ?? "";
  const graphEntity = defaultEntity.startsWith(entityPrefix)
    ? defaultEntity
    : `${entityPrefix}${defaultEntity}`;

  useEffect(() => {
    Promise.all([
      api.projects(domainId),
      api.nbas(domainId),
      api.stats(domainId),
      api.interactions(domainId, 8),
      api.graphSubgraph(domainId, graphEntity),
    ]).then(([p, n, s, r, g]) => {
      setProjects(p);
      setNbas(n);
      setStats(s);
      setRecent(r);
      setGraph(g);
      p.forEach((proj) => { PROJECT_NAMES[proj.id] = proj.name; });
    }).catch(console.error);
  }, [domainId, graphEntity]);

  const pending = nbas.filter((n) => n.hitl_status === "pending");
  const subtitle = (config?.ui?.command_center_subtitle as string) ?? "Command Center";

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">Command Center</h1>
        <p className="mt-1 text-slate-400">
          {subtitle} — {stats?.organization ?? stats?.studio ?? config?.name} · {stats?.period ?? "12 months of data"}
        </p>
        {stats?.knowledge_sources && (
          <p className="mt-1 text-xs text-indigo-400/80">
            Enterprise knowledge: {stats.knowledge_sources.join(" · ")} · {stats.tools?.length ?? 0} platform tools
          </p>
        )}
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {[
          { label: "Active Projects", value: stats?.projects ?? projects.length, color: "text-indigo-400" },
          { label: "Interactions", value: stats?.interactions ?? 0, color: "text-violet-400" },
          { label: "Pending NBAs", value: stats?.pending_nbas ?? pending.length, color: "text-amber-400" },
          { label: "Memory Patterns", value: stats?.memory_patterns ?? 0, color: "text-emerald-400" },
        ].map((kpi) => (
          <div key={kpi.label} className="card">
            <p className="text-xs text-slate-500 uppercase tracking-wide">{kpi.label}</p>
            <p className={`mt-1 text-3xl font-bold ${kpi.color}`}>{kpi.value}</p>
          </div>
        ))}
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        <div className="card lg:col-span-1">
          <h2 className="font-semibold">Projects / Accounts</h2>
          <ul className="mt-3 max-h-72 space-y-2 overflow-y-auto">
            {projects.map((p) => (
              <li key={p.id} className="flex items-center justify-between rounded-lg bg-slate-950/50 px-3 py-2">
                <div>
                  <p className="text-sm font-medium">{p.name}</p>
                  <p className="text-xs text-slate-500">{p.client_name}</p>
                </div>
                <span className={
                  p.risk_level === "high" ? "badge-warning" :
                  p.status === "completed" ? "badge-success" : "badge-pending"
                }>
                  {p.risk_level === "high" ? "at risk" : p.status}
                </span>
              </li>
            ))}
          </ul>
        </div>

        <div className="card lg:col-span-1">
          <div className="flex items-center justify-between">
            <h2 className="font-semibold">NBA Inbox</h2>
            <Link href="/nba" className="text-xs text-indigo-400 hover:underline">View all ({nbas.length})</Link>
          </div>
          <ul className="mt-3 space-y-2">
            {pending.slice(0, 4).map((n) => (
              <li key={n.id}>
                <Link href={`/nba/${n.id}`} className="block rounded-lg bg-slate-950/50 px-3 py-2 hover:bg-slate-800/50 transition">
                  <p className="text-xs text-slate-500">{PROJECT_NAMES[n.project_id ?? ""] ?? n.project_id}</p>
                  <p className="text-sm">{n.recommendations.length} ranked action(s)</p>
                  <ConfidenceMeter value={n.confidence} />
                </Link>
              </li>
            ))}
            {pending.length === 0 && (
              <p className="text-sm text-slate-500">No pending actions. Submit an interaction to start.</p>
            )}
          </ul>
        </div>

        <div className="card lg:col-span-1">
          <h2 className="font-semibold">Recent Interactions</h2>
          <ul className="mt-3 max-h-72 space-y-2 overflow-y-auto">
            {recent.map((r) => (
              <li key={r.id} className="rounded-lg bg-slate-950/50 px-3 py-2">
                <p className="text-xs text-indigo-400">
                  {config?.primary_entity?.label ?? "Subject"} {r.subject_id ?? r.shot_id} · {r.intent?.replace("_", " ")}
                </p>
                <p className="text-sm text-slate-400 line-clamp-2">{r.text}</p>
                <p className="mt-1 text-xs text-slate-600">{new Date(r.created_at).toLocaleDateString()}</p>
              </li>
            ))}
          </ul>
        </div>
      </div>

      <div className="card">
        <h2 className="font-semibold">Impact Graph — {config?.primary_entity?.label ?? "Entity"} View</h2>
        <p className="mt-1 text-xs text-slate-500">
          {stats?.graph_nodes ?? 0} nodes · {stats?.graph_edges ?? 0} edges
        </p>
        <div className="mt-3">
          <GraphExplorer
            nodes={graph.nodes || []}
            edges={graph.edges || []}
            highlightIds={highlights}
            nodeColors={(config?.ui?.node_colors as Record<string, string>) ?? undefined}
            height="340px"
          />
        </div>
      </div>
    </div>
  );
}
