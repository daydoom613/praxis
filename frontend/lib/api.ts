const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

async function fetchApi<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    ...options,
    headers: { "Content-Type": "application/json", ...options?.headers },
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(text || `API error ${res.status}`);
  }
  return res.json();
}

export interface Project {
  id: string;
  domain_id?: string;
  name: string;
  client_name: string;
  status: string;
  deadline: string | null;
  risk_level: string;
}

export interface EvidenceItem {
  type: string;
  ref: string;
  excerpt: string;
  similarity?: number;
}

export interface Recommendation {
  rank: number;
  action: string;
  owner: string;
  action_type: string;
  priority: string;
  confidence: number;
  estimated_hours?: number;
  evidence: EvidenceItem[];
}

export interface NBA {
  id: string;
  interaction_id: string | null;
  project_id: string | null;
  domain_id?: string;
  recommendations: Recommendation[];
  evidence: Record<string, unknown>;
  confidence: number;
  hitl_status: string;
  blast_radius: { nodes?: GraphNode[]; edges?: GraphEdge[] } | null;
  agent_logs: string[] | null;
  created_at: string;
}

export interface GraphNode {
  id: string;
  label: string;
  name?: string;
  status?: string;
  department?: string;
}

export interface GraphEdge {
  source: string;
  target: string;
  type: string;
}

export interface TimeTravelEvent {
  id: string;
  event_type: string;
  entity_type: string;
  entity_id: string;
  caused_by: string | null;
  summary: string;
  payload: Record<string, unknown>;
  timestamp: string;
  actor: string;
}

export interface StudioStats {
  domain_id?: string;
  organization?: string;
  studio: string;
  period: string;
  projects: number;
  interactions: number;
  nbas: number;
  pending_nbas: number;
  approved_nbas: number;
  events: number;
  memory_patterns: number;
  graph_nodes: number;
  graph_edges: number;
  tools?: string[];
  knowledge_sources?: string[];
}

export interface InteractionSummary {
  id: string;
  domain_id?: string;
  project_id: string;
  subject_id?: string;
  shot_id: string;
  source: string;
  text: string;
  intent: string;
  created_at: string;
}

export interface DomainInfo {
  id: string;
  name: string;
}

function domainQuery(domainId: string) {
  return `domain_id=${encodeURIComponent(domainId)}`;
}

export const api = {
  health: () => fetchApi<{ status: string; domains: DomainInfo[]; tools: string[] }>("/api/v1/health"),
  domains: () => fetchApi<DomainInfo[]>("/api/v1/domains"),
  domainConfig: (domainId: string) =>
    fetchApi<Record<string, unknown>>(`/api/v1/domain/config?${domainQuery(domainId)}`),
  projects: (domainId: string) =>
    fetchApi<Project[]>(`/api/v1/projects?${domainQuery(domainId)}`),
  nbas: (domainId: string) => fetchApi<NBA[]>(`/api/v1/nba?${domainQuery(domainId)}`),
  nba: (id: string) => fetchApi<NBA>(`/api/v1/nba/${id}`),
  submitInteraction: (
    domainId: string,
    text: string,
    subjectId: string,
    projectId: string,
    source?: string
  ) =>
    fetchApi<{ id: string; nba_id: string }>("/api/v1/interactions", {
      method: "POST",
      body: JSON.stringify({
        domain_id: domainId,
        text,
        subject_id: subjectId,
        project_id: projectId,
        source: source || "interaction_portal",
      }),
    }),
  approveNba: (id: string, reason?: string) =>
    fetchApi<NBA>(`/api/v1/nba/${id}/approve`, {
      method: "POST",
      body: JSON.stringify({ reason }),
    }),
  rejectNba: (id: string, reason?: string) =>
    fetchApi<NBA>(`/api/v1/nba/${id}/reject`, {
      method: "POST",
      body: JSON.stringify({ reason }),
    }),
  graphSubgraph: (domainId: string, entityId: string) =>
    fetchApi<{ nodes: GraphNode[]; edges: GraphEdge[] }>(
      `/api/v1/graph/subgraph?${domainQuery(domainId)}&entity_id=${encodeURIComponent(entityId)}`
    ),
  graphFull: (domainId: string) =>
    fetchApi<{ nodes: GraphNode[]; edges: GraphEdge[] }>(`/api/v1/graph/full?${domainQuery(domainId)}`),
  timeTravel: (domainId: string, query?: string) =>
    fetchApi<{ title: string; events: TimeTravelEvent[]; root_cause: string; final_impact: string }>(
      `/api/v1/time-travel/query?${domainQuery(domainId)}${query ? `&q=${query}` : ""}`
    ),
  memoryPatterns: (domainId: string) =>
    fetchApi<Array<{ issue_type: string; success_count: number; failure_count: number; issue_text?: string }>>(
      `/api/v1/memory/patterns?${domainQuery(domainId)}`
    ),
  stats: (domainId: string) => fetchApi<StudioStats>(`/api/v1/stats?${domainQuery(domainId)}`),
  interactions: (domainId: string, limit = 30, projectId?: string) =>
    fetchApi<InteractionSummary[]>(
      `/api/v1/interactions?${domainQuery(domainId)}&limit=${limit}${projectId ? `&project_id=${projectId}` : ""}`
    ),
  tools: () => fetchApi<{ tools: string[] }>("/api/v1/tools"),
};
