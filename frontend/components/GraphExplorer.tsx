"use client";

import { useEffect, useRef } from "react";
import cytoscape, { Core } from "cytoscape";
import type { GraphEdge, GraphNode } from "@/lib/api";

const LABEL_COLORS: Record<string, string> = {
  Shot: "#4F46E5",
  Asset: "#8B5CF6",
  Artist: "#10B981",
  RenderNode: "#F59E0B",
  Milestone: "#F43F5E",
  Project: "#6366F1",
  Sequence: "#64748B",
  Client: "#94A3B8",
};

interface GraphExplorerProps {
  nodes: GraphNode[];
  edges: GraphEdge[];
  highlightIds?: string[];
  nodeColors?: Record<string, string>;
  height?: string;
}

export function GraphExplorer({
  nodes,
  edges,
  highlightIds = [],
  nodeColors,
  height = "400px",
}: GraphExplorerProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const cyRef = useRef<Core | null>(null);

  useEffect(() => {
    if (!containerRef.current || nodes.length === 0) return;

    const elements = [
      ...nodes.map((n) => ({
        data: {
          id: n.id,
          label: n.name || n.id,
          nodeLabel: n.label,
          color: (nodeColors ?? LABEL_COLORS)[n.label] || "#64748B",
          highlighted: highlightIds.includes(n.id),
        },
      })),
      ...edges.map((e) => ({
        data: { id: `${e.source}-${e.target}`, source: e.source, target: e.target, label: e.type },
      })),
    ];

    if (cyRef.current) cyRef.current.destroy();

    cyRef.current = cytoscape({
      container: containerRef.current,
      elements,
      style: [
        {
          selector: "node",
          style: {
            label: "data(label)",
            "background-color": "data(color)",
            color: "#e2e8f0",
            "text-valign": "bottom",
            "text-margin-y": 6,
            "font-size": 10,
            width: 36,
            height: 36,
            "border-width": 2,
            "border-color": "#1e293b",
          },
        },
        {
          selector: "node[highlighted = true]",
          style: {
            "border-color": "#F43F5E",
            "border-width": 4,
            width: 44,
            height: 44,
          },
        },
        {
          selector: "edge",
          style: {
            width: 2,
            "line-color": "#475569",
            "target-arrow-color": "#475569",
            "target-arrow-shape": "triangle",
            "curve-style": "bezier",
            label: "data(label)",
            "font-size": 8,
            color: "#64748B",
          },
        },
      ],
      layout: { name: "breadthfirst", directed: true, padding: 30, spacingFactor: 1.2 },
    });

    return () => {
      cyRef.current?.destroy();
      cyRef.current = null;
    };
  }, [nodes, edges, highlightIds, nodeColors]);

  return (
    <div
      ref={containerRef}
      className="w-full rounded-xl border border-slate-800 bg-slate-900/50"
      style={{ height }}
    />
  );
}
