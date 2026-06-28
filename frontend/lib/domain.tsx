"use client";

import { createContext, useContext, useEffect, useState, type ReactNode } from "react";

export interface DomainConfig {
  id: string;
  name: string;
  primary_entity: { type: string; label: string; id_prefix?: string };
  ui: Record<string, unknown>;
  demo_interaction: { project_id: string; subject_id: string; text: string; source?: string };
  tools: string[];
  knowledge_sources: string[];
}

interface DomainContextValue {
  domainId: string;
  config: DomainConfig | null;
  setDomainId: (id: string) => void;
  loading: boolean;
  apiError: string | null;
}

const DomainContext = createContext<DomainContextValue>({
  domainId: "vfx",
  config: null,
  setDomainId: () => {},
  loading: true,
  apiError: null,
});

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

function isDomainConfig(data: unknown): data is DomainConfig {
  return (
    typeof data === "object" &&
    data !== null &&
    "id" in data &&
    "primary_entity" in data &&
    "demo_interaction" in data
  );
}

export function DomainProvider({ children }: { children: ReactNode }) {
  const [domainId, setDomainIdState] = useState("vfx");
  const [config, setConfig] = useState<DomainConfig | null>(null);
  const [loading, setLoading] = useState(true);
  const [apiError, setApiError] = useState<string | null>(null);

  useEffect(() => {
    const saved = typeof window !== "undefined" ? localStorage.getItem("praxis_domain") : null;
    if (saved) setDomainIdState(saved);
  }, []);

  useEffect(() => {
    setLoading(true);
    setApiError(null);

    fetch(`${API_URL}/api/v1/health`)
      .then(async (healthRes) => {
        if (!healthRes.ok) {
          throw new Error(`Backend unreachable (${healthRes.status}). Is uvicorn running on ${API_URL}?`);
        }
        const health = await healthRes.json();
        if (!health.domains) {
          throw new Error(
            "Stale backend detected — restart with: uvicorn backend.main:app --reload --port 8000"
          );
        }
        const configRes = await fetch(`${API_URL}/api/v1/domain/config?domain_id=${domainId}`);
        if (!configRes.ok) {
          throw new Error(`Domain config failed (${configRes.status})`);
        }
        const data = await configRes.json();
        if (!isDomainConfig(data)) {
          throw new Error("Invalid domain config response from API");
        }
        setConfig(data);
      })
      .catch((err: Error) => {
        setConfig(null);
        setApiError(err.message);
      })
      .finally(() => setLoading(false));
  }, [domainId]);

  function setDomainId(id: string) {
    setDomainIdState(id);
    localStorage.setItem("praxis_domain", id);
  }

  return (
    <DomainContext.Provider value={{ domainId, config, setDomainId, loading, apiError }}>
      {apiError && (
        <div className="border-b border-rose-500/40 bg-rose-950/80 px-4 py-2 text-center text-sm text-rose-200">
          API Error: {apiError}
        </div>
      )}
      {children}
    </DomainContext.Provider>
  );
}

export function useDomain() {
  return useContext(DomainContext);
}
