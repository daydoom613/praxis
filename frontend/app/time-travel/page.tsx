"use client";

import { useEffect, useState } from "react";
import { api, type TimeTravelEvent } from "@/lib/api";
import { useDomain } from "@/lib/domain";

export default function TimeTravelPage() {
  const { domainId } = useDomain();
  const [data, setData] = useState<{
    title: string;
    events: TimeTravelEvent[];
    root_cause: string;
    final_impact: string;
  } | null>(null);
  const [selected, setSelected] = useState<number>(0);

  useEffect(() => {
    api.timeTravel(domainId).then((d) => {
      setData(d);
      setSelected(Math.max(d.events.length - 1, 0));
    }).catch(console.error);
  }, [domainId]);

  if (!data) return <p className="text-slate-500">Loading timeline...</p>;

  const event = data.events[selected];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Time Travel</h1>
        <p className="mt-1 text-slate-400">{data.title}</p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2">
        <div className="card border-rose-500/30">
          <p className="text-xs text-rose-400 uppercase">Root Cause</p>
          <p className="mt-1 font-medium">{data.root_cause ?? "—"}</p>
        </div>
        <div className="card border-amber-500/30">
          <p className="text-xs text-amber-400 uppercase">Final Impact</p>
          <p className="mt-1 font-medium">{data.final_impact ?? "—"}</p>
        </div>
      </div>

      <div className="relative">
        <div className="absolute left-4 top-0 bottom-0 w-0.5 bg-slate-800" />
        <ul className="space-y-4">
          {data.events.map((evt, i) => (
            <li key={evt.id} className="relative pl-10">
              <button
                onClick={() => setSelected(i)}
                className={`absolute left-2.5 h-3 w-3 rounded-full border-2 transition ${
                  selected === i
                    ? "border-indigo-400 bg-indigo-400 scale-125"
                    : "border-slate-600 bg-slate-900 hover:border-indigo-500"
                }`}
              />
              <div
                onClick={() => setSelected(i)}
                className={`card cursor-pointer transition ${
                  selected === i ? "border-indigo-500/50" : "hover:border-slate-700"
                }`}
              >
                <div className="flex items-center justify-between">
                  <span className="text-xs font-mono text-indigo-400">{evt.event_type}</span>
                  <span className="text-xs text-slate-600">{new Date(evt.timestamp).toLocaleDateString()}</span>
                </div>
                <p className="mt-1 text-sm">{evt.summary}</p>
              </div>
            </li>
          ))}
        </ul>
      </div>

      {event && (
        <div className="card">
          <h3 className="font-semibold">Event Detail</h3>
          <dl className="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <div><dt className="text-slate-500">Entity</dt><dd>{event.entity_type}: {event.entity_id}</dd></div>
            <div><dt className="text-slate-500">Actor</dt><dd>{event.actor}</dd></div>
            <div className="sm:col-span-2">
              <dt className="text-slate-500">Payload</dt>
              <dd className="mt-1 font-mono text-xs text-slate-400">{JSON.stringify(event.payload)}</dd>
            </div>
          </dl>
        </div>
      )}
    </div>
  );
}
