"use client";

import { useEffect, useState } from "react";
import { api, type GraphEdge, type GraphNode } from "@/lib/api";
import { useDomain } from "@/lib/domain";
import { GraphExplorer } from "@/components/GraphExplorer";

export default function GraphPage() {
  const { domainId, config } = useDomain();
  const highlights = (config?.ui?.graph_highlights as string[]) ?? [];
  const [graph, setGraph] = useState<{ nodes: GraphNode[]; edges: GraphEdge[] }>({ nodes: [], edges: [] });
  const [entityId, setEntityId] = useState(highlights[0] ?? "shot_105");

  useEffect(() => {
    if (highlights[0]) setEntityId(highlights[0]);
  }, [domainId, highlights]);

  useEffect(() => {
    api.graphSubgraph(domainId, entityId).then(setGraph).catch(console.error);
  }, [domainId, entityId]);

  const nodeOptions = graph.nodes.length
    ? graph.nodes.slice(0, 12)
    : highlights.map((id) => ({ id, name: id, label: config?.primary_entity?.label ?? "Node" }));

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold">Graph Explorer</h1>
          <p className="mt-1 text-slate-400">Connected organizational knowledge — one change, see everything affected</p>
        </div>
        <select
          value={entityId}
          onChange={(e) => setEntityId(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
        >
          {nodeOptions.map((n) => (
            <option key={n.id} value={n.id}>{n.name ?? n.id}</option>
          ))}
        </select>
      </div>

      <GraphExplorer
        nodes={graph.nodes}
        edges={graph.edges}
        highlightIds={highlights}
        nodeColors={(config?.ui?.node_colors as Record<string, string>) ?? undefined}
        height="600px"
      />
    </div>
  );
}
