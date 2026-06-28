import type { EvidenceItem } from "@/lib/api";

const TYPE_ICONS: Record<string, string> = {
  interaction: "💬",
  similar_case: "📋",
  graph_path: "🔗",
  attendance: "👤",
  infrastructure: "🖥️",
  deadline: "⏰",
  playbook: "📘",
  product_doc: "📄",
  crm: "🏢",
  risk_signal: "⚠️",
};

export function EvidenceTree({ items }: { items: EvidenceItem[] }) {
  if (!items.length) return <p className="text-sm text-slate-500">No evidence available</p>;
  return (
    <ul className="space-y-2">
      {items.map((item, i) => (
        <li key={i} className="rounded-lg border border-slate-800 bg-slate-950/50 p-3">
          <div className="flex items-center gap-2 text-xs text-slate-400">
            <span>{TYPE_ICONS[item.type] || "📌"}</span>
            <span className="uppercase tracking-wide">{item.type.replace("_", " ")}</span>
            <span className="text-slate-600">·</span>
            <span className="font-mono text-indigo-400">{item.ref}</span>
            {item.similarity != null && (
              <span className="ml-auto text-emerald-400">{(item.similarity * 100).toFixed(0)}% match</span>
            )}
          </div>
          <p className="mt-1 text-sm text-slate-300">{item.excerpt}</p>
        </li>
      ))}
    </ul>
  );
}

export function ConfidenceMeter({ value }: { value: number }) {
  const pct = Math.round(value * 100);
  const color = pct >= 90 ? "bg-emerald-500" : pct >= 75 ? "bg-amber-500" : "bg-rose-500";
  return (
    <div className="flex items-center gap-3">
      <div className="h-2 flex-1 overflow-hidden rounded-full bg-slate-800">
        <div className={`h-full ${color} transition-all duration-500`} style={{ width: `${pct}%` }} />
      </div>
      <span className="text-sm font-semibold tabular-nums">{pct}%</span>
    </div>
  );
}
