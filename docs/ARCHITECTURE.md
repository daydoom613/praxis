# Praxis AI — Architecture

## Overview

Praxis AI is a **reusable Agentic Decision Intelligence Platform**. It ingests customer interactions, gathers organizational context from multiple enterprise knowledge sources, orchestrates specialized agents via a dynamic planner, and recommends explainable Next Best Actions with human-in-the-loop review and institutional memory.

## Four Layers

```
Experience (Next.js + Domain Switcher)
       ↓
API (FastAPI — domain-aware endpoints)
       ↓
Platform Core (Planner + ToolRegistry + Knowledge Sources)
       ↓
Domain Adapters (YAML config + seed data) + Data (SQLite/Neo4j)
```

## Platform Core (`backend/platform/`)

| Module | Purpose |
|--------|---------|
| `adapter.py` | Loads domain config from `adapters/{domain}/` |
| `tools.py` | ToolRegistry — reusable agent tools |
| `tool_impl.py` | Tool implementations (graph, memory, risk, recommend) |
| `knowledge.py` | Multi-source retrieval: memory, playbooks, docs, CRM, history |
| `planner.py` | Dynamic agent sequence from `planner.yaml` |
| `memory_service.py` | HITL-driven institutional memory updates |

## Dynamic Agent Pipeline

```
Interaction (any domain)
       ↓
Planner — reads planner.yaml, selects agent sequence by intent
       ├── Context Agent      → intent + multi-source knowledge
       ├── Dependency Agent   → graph blast radius (skipped for escalation-only)
       ├── Risk Agent         → rules.yaml thresholds + risk entities
       └── Recommendation Agent → actions.yaml templates + evidence assembly
       ↓
HITL Dashboard               → approve / reject
       ↓
Memory Update                → domain-scoped pattern learning
```

## Registered Tools

- `context.parse_intent` — keyword intent from adapter config
- `context.gather_knowledge` — playbooks, docs, CRM, history, memory
- `memory.similar_patterns` — DB + seed pattern retrieval
- `graph.entity_impact` — domain graph traversal
- `graph.blast_radius` — subgraph for visualization
- `risk.evaluate` — rules-driven risk assessment
- `recommend.generate` — template-matched NBAs with evidence

## Domain Adapter Pattern

Each domain in `adapters/` provides:

| File | Purpose |
|------|---------|
| `schema.yaml` | Graph nodes, edges, primary entity |
| `rules.yaml` | Business rules, severity keywords, risk entities |
| `planner.yaml` | Agent pipeline and skip rules |
| `intents.yaml` | Intent classification keywords |
| `actions.yaml` | NBA action templates |
| `knowledge_sources.yaml` | Playbooks and product docs |
| `ui.yaml` | Frontend labels, demo interaction, time travel config |
| `seed_data.json` | Graph, CRM, memory patterns, events |

Platform core contains **zero hardcoded domain logic** — all business terms come from adapter config.

## Knowledge Sources (Multi-Source Retrieval)

| Source | Data |
|--------|------|
| Knowledge Graph | Neo4j / in-memory fallback per domain |
| Institutional Memory | `memory_patterns` table (domain-scoped) |
| Playbooks | `knowledge_sources.yaml` |
| Product Documentation | `knowledge_sources.yaml` |
| CRM Records | `seed_data.json` → `crm.records` |
| Customer History | `seed_data.json` → `customer_history` |
| Event Log | Time Travel causal chains |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/v1/domains` | List available domain adapters |
| GET | `/api/v1/domain/config` | Domain UI + entity config for frontend |
| GET | `/api/v1/tools` | Registered platform tools |
| POST | `/api/v1/interactions` | Ingest interaction, trigger NBA workflow |
| GET | `/api/v1/nba` | List NBAs (domain-filtered) |
| POST | `/api/v1/nba/{id}/approve` | HITL approve + memory update |
| GET | `/api/v1/graph/subgraph` | Blast radius visualization |
| GET | `/api/v1/time-travel/query` | Causal event chain (domain-configured) |
| GET | `/api/v1/memory/patterns` | Institutional memory patterns |

All endpoints accept `domain_id` query parameter (`vfx` | `saas_sales`).

## Deployment

Local development works fully with SQLite + in-memory graph — no cloud required.

Delete `praxis.db` and run `python scripts/seed_all.py` after schema upgrades.
