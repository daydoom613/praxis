"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/lib/api";
import { useDomain } from "@/lib/domain";

export default function InteractionPortalPage() {
  const router = useRouter();
  const { domainId, config } = useDomain();
  const demo = config?.demo_interaction;
  const subjectOptions = (config?.ui?.subject_options as Array<{ id: string; label: string }>) ?? [];

  const [text, setText] = useState("");
  const [subjectId, setSubjectId] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (demo) {
      setText(demo.text);
      setSubjectId(demo.subject_id);
    }
  }, [demo, domainId]);

  const portalTitle = (config?.ui?.interaction_portal_title as string) ?? "Interaction Portal";
  const entityLabel = config?.primary_entity?.label ?? "Subject";

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!demo) return;
    setLoading(true);
    setError("");
    try {
      const result = await api.submitInteraction(
        domainId,
        text,
        subjectId,
        demo.project_id,
        demo.source
      );
      router.push(`/nba/${result.nba_id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Submission failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold">{portalTitle}</h1>
        <p className="mt-1 text-slate-400">
          Ingest customer interactions — meetings, CRM updates, emails, transcripts — and trigger the NBA workflow
        </p>
      </div>

      <form onSubmit={handleSubmit} className="card space-y-4">
        <div>
          <label className="block text-sm font-medium text-slate-300">{entityLabel} ID</label>
          <select
            value={subjectId}
            onChange={(e) => setSubjectId(e.target.value)}
            className="mt-1 w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
          >
            {subjectOptions.map((opt) => (
              <option key={opt.id} value={opt.id}>{opt.label}</option>
            ))}
          </select>
        </div>

        <div>
          <label className="block text-sm font-medium text-slate-300">Interaction Notes</label>
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            rows={5}
            className="mt-1 w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
            placeholder="Meeting notes, CRM update, email thread, or conversation transcript..."
            required
          />
        </div>

        {error && <p className="text-sm text-rose-400">{error}</p>}

        <button type="submit" disabled={loading || !config} className="btn-primary w-full">
          {loading ? "Planner orchestrating agents..." : "Submit & Generate Next Best Actions"}
        </button>
      </form>

      <div className="card">
        <h3 className="text-sm font-medium text-slate-400">Dynamic agent pipeline</h3>
        <ol className="mt-2 list-decimal list-inside space-y-1 text-sm text-slate-500">
          <li>Planner selects agent sequence from domain config</li>
          <li>Context Agent — intent + memory + playbooks + CRM + docs</li>
          <li>Dependency Agent — graph blast radius (when applicable)</li>
          <li>Risk Agent — business rules from adapter config</li>
          <li>Recommendation Agent — ranked NBAs with evidence</li>
        </ol>
        {config?.knowledge_sources && (
          <p className="mt-3 text-xs text-indigo-400">
            Knowledge sources: {config.knowledge_sources.join(", ")}
          </p>
        )}
      </div>
    </div>
  );
}
