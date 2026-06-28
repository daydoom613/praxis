"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { api, type NBA } from "@/lib/api";
import { useDomain } from "@/lib/domain";
import { GraphExplorer } from "@/components/GraphExplorer";
import { ConfidenceMeter, EvidenceTree } from "@/components/EvidenceTree";

export default function NBADetailPage() {
  const params = useParams();
  const router = useRouter();
  const { config } = useDomain();
  const id = params.id as string;
  const [nba, setNba] = useState<NBA | null>(null);
  const [loading, setLoading] = useState(false);
  const [selectedRec, setSelectedRec] = useState(0);

  useEffect(() => {
    api.nba(id).then(setNba).catch(console.error);
  }, [id]);

  async function handleApprove() {
    setLoading(true);
    try {
      const updated = await api.approveNba(id);
      setNba(updated);
    } finally {
      setLoading(false);
    }
  }

  async function handleReject() {
    setLoading(true);
    try {
      const updated = await api.rejectNba(id, "Needs manual review");
      setNba(updated);
    } finally {
      setLoading(false);
    }
  }

  if (!nba) return <p className="text-slate-500">Loading...</p>;

  const rec = nba.recommendations[selectedRec];
  const highlightIds = (config?.ui?.graph_highlights as string[]) ?? [];

  return (
    <div className="space-y-6">
      <div className="flex items-start justify-between">
        <div>
          <button onClick={() => router.back()} className="text-sm text-slate-500 hover:text-slate-300">
            ← Back
          </button>
          <h1 className="mt-2 text-2xl font-bold">Next Best Actions</h1>
          <p className="text-slate-400">Review evidence and approve or reject</p>
        </div>
        <span
          className={
            nba.hitl_status === "approved"
              ? "badge-success"
              : nba.hitl_status === "rejected"
              ? "badge bg-rose-500/20 text-rose-300"
              : "badge-pending"
          }
        >
          {nba.hitl_status}
        </span>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="space-y-4">
          <div className="card">
            <p className="text-xs text-slate-500 uppercase">Overall Confidence</p>
            <div className="mt-2">
              <ConfidenceMeter value={nba.confidence} />
            </div>
          </div>

          {nba.recommendations.map((r, i) => (
            <div
              key={i}
              onClick={() => setSelectedRec(i)}
              className={`card cursor-pointer transition ${
                selectedRec === i ? "border-indigo-500 ring-1 ring-indigo-500/30" : "hover:border-slate-700"
              }`}
            >
              <div className="flex items-center gap-2">
                <span className="flex h-6 w-6 items-center justify-center rounded-full bg-indigo-600 text-xs font-bold">
                  {r.rank}
                </span>
                <span className={`badge ${r.priority === "critical" ? "badge-warning" : "badge-pending"}`}>
                  {r.action_type}
                </span>
                <span className="ml-auto text-sm text-emerald-400">{(r.confidence * 100).toFixed(0)}%</span>
              </div>
              <p className="mt-2 font-medium">{r.action}</p>
              <p className="mt-1 text-sm text-slate-500">Owner: {r.owner}</p>
            </div>
          ))}

          {nba.hitl_status === "pending" && (
            <div className="flex gap-3">
              <button onClick={handleApprove} disabled={loading} className="btn-success flex-1">
                Approve All Actions
              </button>
              <button onClick={handleReject} disabled={loading} className="btn-danger">
                Reject
              </button>
            </div>
          )}
        </div>

        <div className="space-y-4">
          {rec && (
            <div className="card">
              <h3 className="font-semibold">Evidence — Action #{rec.rank}</h3>
              <div className="mt-3">
                <EvidenceTree items={rec.evidence} />
              </div>
            </div>
          )}

          <div className="card">
            <h3 className="font-semibold">Blast Radius</h3>
            <p className="mt-1 text-xs text-slate-500">Downstream pipeline impact</p>
            <div className="mt-3">
              <GraphExplorer
                nodes={nba.blast_radius?.nodes || []}
                edges={nba.blast_radius?.edges || []}
                highlightIds={highlightIds}
                nodeColors={(config?.ui?.node_colors as Record<string, string>) ?? undefined}
                height="320px"
              />
            </div>
          </div>

          {nba.agent_logs && (
            <div className="card">
              <h3 className="font-semibold">Agent Activity</h3>
              <ul className="mt-2 max-h-48 space-y-1 overflow-y-auto font-mono text-xs text-slate-500">
                {nba.agent_logs.map((log, i) => (
                  <li key={i}>{log}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
