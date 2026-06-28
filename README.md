# Praxis AI

**Reusable Agentic Decision Intelligence Platform** — transforms customer interactions and enterprise knowledge into explainable Next Best Actions.

The platform is **domain-agnostic**. Switch between business domains (VFX Production, SaaS Sales, and more) via the UI or API — each domain loads its own schema, rules, actions, knowledge sources, and seed data from `adapters/`.

> *We built a reusable platform that understands dependencies, gathers organizational context, and recommends the next best action with evidence. VFX and SaaS Sales are reference implementations.*

## Platform Capabilities (Hackathon Alignment)

| Capability | Implementation |
|------------|----------------|
| Dynamic planner orchestration | LangGraph + `planner.yaml` conditional agent routing per domain |
| Reusable agent & tool architecture | `ToolRegistry` with 7 registered tools (`context.*`, `memory.*`, `graph.*`, `risk.*`, `recommend.*`) |
| Shared memory | DB `memory_patterns` + in-process session memory; HITL updates institutional memory |
| Multi-source enterprise knowledge | Graph + memory + playbooks + product docs + CRM + customer history |
| Explainable recommendations | Evidence trees with confidence breakdown, graph blast radius, agent logs |
| Configurable workflows & rules | `adapters/{domain}/rules.yaml`, `planner.yaml`, `actions.yaml` |
| Extensible framework | Domain adapter pattern — add `adapters/your-domain/` without changing core |
| Intuitive UX | Command Center, Interaction Portal, NBA Inbox, Graph Explorer, Time Travel, domain switcher |

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+

### 1. Backend

```bash
cd xl_ventures
pip install -r backend/requirements.txt
python scripts/seed_all.py
uvicorn backend.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

**First run after upgrade:** delete `praxis.db` if schema changed, then re-run `seed_all.py`.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000 — use the **Domain** dropdown to switch between VFX and SaaS Sales.

### 3. Demo Flow

**VFX domain:**
1. Interaction Portal — submit cape clipping note for Shot 105
2. NBA Inbox — ranked actions with evidence from graph + playbooks + memory
3. Approve — memory pattern success count increments

**SaaS Sales domain:**
1. Switch domain to SaaS Sales
2. Submit churn-risk interaction for Acme Corp renewal deal
3. Review NBAs citing playbooks, CRM data, usage signals, and customer history
4. Time Travel — "Why did Acme renewal slip?"

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

```
Domain Adapters (YAML)  →  Platform Core  →  Experience Layer
         ↓                      ↓                    ↓
  schema/rules/actions    Planner + Tools      Next.js UI
  knowledge/seed data     Knowledge Sources    Domain Switcher
```

## Domain Adapters

| Adapter | Path | Status |
|---------|------|--------|
| VFX Production | `adapters/vfx/` | Full demo with 12 months seed data |
| SaaS Sales | `adapters/saas-sales/` | Full demo with accounts, deals, churn scenario |

Add a new domain: copy adapter folder structure (`schema.yaml`, `rules.yaml`, `planner.yaml`, `intents.yaml`, `actions.yaml`, `knowledge_sources.yaml`, `ui.yaml`, `seed_data.json`).

## Tests

```bash
pytest tests/ -v
```

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `WinError 10013` on port 8000 | Port in use or blocked. Kill stale process: `netstat -ano \| findstr :8000` then `taskkill /PID <pid> /F`. Or use `--port 8001` and set `NEXT_PUBLIC_API_URL=http://localhost:8001` in `frontend/.env.local` |
| `praxis.db in use` | Stop running backend, or seed will reset schema in place automatically |
| Neo4j connection refused | Expected without Docker — in-memory graph fallback is used automatically |
| Frontend shows API Error banner | Backend is stale or not running. Restart: `uvicorn backend.main:app --reload --port 8000` |
| `cd frontend` path not found | Run from project root: `cd xl_ventures` then `cd frontend` (don't double `cd frontend`) |

## License

Hackathon project — XL Ventures 2026
