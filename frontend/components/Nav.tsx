"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import clsx from "clsx";
import { useDomain } from "@/lib/domain";
import { useEffect, useState } from "react";
import { api, type DomainInfo } from "@/lib/api";

const links = [
  { href: "/", label: "Command Center" },
  { href: "/interact", label: "Interaction Portal" },
  { href: "/nba", label: "NBA Inbox" },
  { href: "/graph", label: "Graph Explorer" },
  { href: "/time-travel", label: "Time Travel" },
];

export function Nav() {
  const pathname = usePathname();
  const { domainId, setDomainId, config } = useDomain();
  const [domains, setDomains] = useState<DomainInfo[]>([]);

  useEffect(() => {
    api.domains().then(setDomains).catch(console.error);
  }, []);

  return (
    <header className="border-b border-slate-800 bg-slate-950/90 backdrop-blur sticky top-0 z-50">
      <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-3 px-4 py-3">
        <Link href="/" className="flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-indigo-600 font-bold text-sm">P</div>
          <div>
            <span className="font-semibold tracking-tight">Praxis AI</span>
            <p className="text-xs text-slate-500">{config?.name ?? "Decision Intelligence Platform"}</p>
          </div>
        </Link>

        <div className="flex items-center gap-3">
          <label className="text-xs text-slate-500">Domain</label>
          <select
            value={domainId}
            onChange={(e) => setDomainId(e.target.value)}
            className="rounded-lg border border-slate-700 bg-slate-900 px-2 py-1 text-sm"
          >
            {domains.map((d) => (
              <option key={d.id} value={d.id}>{d.name}</option>
            ))}
            {!domains.length && (
              <>
                <option value="vfx">VFX Production Studio</option>
                <option value="saas_sales">SaaS Sales</option>
              </>
            )}
          </select>
        </div>

        <nav className="flex flex-wrap gap-1">
          {links.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              className={clsx(
                "rounded-lg px-3 py-1.5 text-sm transition",
                pathname === l.href
                  ? "bg-indigo-600/20 text-indigo-300"
                  : "text-slate-400 hover:text-slate-200 hover:bg-slate-800"
              )}
            >
              {l.label}
            </Link>
          ))}
        </nav>
      </div>
    </header>
  );
}
