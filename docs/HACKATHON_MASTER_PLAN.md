# Praxis AI — Intelligent Next Best Action Platform
## Hackathon Master Plan & Engineering Specification

**Team:** XL Ventures Hackathon — Project 2  
**Version:** 1.2  
**Date:** June 28, 2026  
**Status:** Implementation-Ready — awaiting build start signal

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Hackathon Alignment](#3-hackathon-alignment)
4. [Solution Overview](#4-solution-overview)
5. [Platform vs Domain Architecture (Generalization)](#5-platform-vs-domain-architecture-generalization)
6. [Business Domain: VFX Creative Production](#6-business-domain-vfx-creative-production)
7. [Business Process, Journey, Decision Points & KPIs](#7-business-process-journey-decision-points--kpis)
8. [Functional Requirements (SRS)](#8-functional-requirements-srs)
9. [Non-Functional Requirements](#9-non-functional-requirements)
10. [Agent Architecture](#10-agent-architecture)
11. [Knowledge Graph Schema](#11-knowledge-graph-schema)
12. [Memory Architecture](#12-memory-architecture)
13. [Technology Stack](#13-technology-stack)
14. [System Architecture](#14-system-architecture)
15. [End-to-End Workflow](#15-end-to-end-workflow)
16. [Explainability & Time Travel](#16-explainability--time-travel)
17. [Human-in-the-Loop (HITL)](#17-human-in-the-loop-hitl)
18. [UI/UX Design](#18-uiux-design)
19. [Honest Viability Assessment](#19-honest-viability-assessment)
20. [Presentation & Positioning Principles](#20-presentation--positioning-principles)
21. [Complete Implementation Backlog](#21-complete-implementation-backlog)
22. [Evaluation Methodology](#22-evaluation-methodology)
23. [Winning Strategy Matrix](#23-winning-strategy-matrix)
24. [Risks & Mitigations](#24-risks--mitigations)
25. [Future Roadmap & Generalization](#25-future-roadmap--generalization)
26. [Repository Structure](#26-repository-structure)
27. [Appendix](#27-appendix)

---

## 1. Executive Summary

### 1.1 What We Are Building

**Praxis AI** is a reusable **Agentic Decision Intelligence Platform** — an intelligence layer that sits **on top of** existing systems (trackers, chats, folders), connects organizational knowledge, and recommends **explainable Next Best Actions (NBAs)**.

It is **not** a chatbot. It is **not** a simple RAG app. It is **not** an AI ERP.

It is a **planner-orchestrated decision engine** for dependency-driven workflows: something changed → what is affected → who should act → what is the best action → why.

**Positioning sentence (use everywhere):**

> *"We built a platform that understands dependencies inside an organization and recommends the next best action with evidence. We demonstrate it using a VFX production studio because it is one of the most dependency-heavy industries — but the platform is domain-agnostic."*

### 1.2 Why VFX as the Demo Domain

Your uncle's remote VFX production studio (Nature Guru Creations–style workflow) is an ideal **stress-test domain** because:

| Property | Why It Matters for Judges |
|----------|---------------------------|
| Extreme dependency chains | Proves graph reasoning, not just text retrieval |
| Multi-modal inputs | Text, images, video QC notes, meeting transcripts |
| Real business pain | Communication breakdown, cache propagation, deadline risk |
| Visually intuitive demo | One change → graph lights up → judges understand instantly |
| Credible backstory | Real VFX production manager; not an imaginary problem |
| Measurable outcomes | Time-to-impact-analysis, intervention accuracy |

The platform is **generalized by design**. VFX is the **reference implementation** that proves the architecture works under maximum complexity.

### 1.3 One-Line Pitch

> **"When one thing changes, Praxis AI shows what breaks, who should act, and why — in seconds, with evidence."**

### 1.4 The Three Ideas Judges Must Remember

Everything in this project supports exactly three concepts — repeat these, not the tech stack:

```
Connected Knowledge  →  Reasoning  →  Next Best Action
```

| Idea | What It Means | What We Show |
|------|---------------|--------------|
| **Connected Knowledge** | Dependencies live in one graph, not scattered tools | Rig → Animation → Lighting → Comp lights up |
| **Reasoning** | Agents analyze impact, risk, and history — not just retrieve text | Evidence tree: graph path + past resolution + artist status |
| **Next Best Action** | Concrete actions that change something — not answers | "Adjust collision tolerance", "Reassign Artist B", "Route render to Node B" |

### 1.5 Hackathon Deliverables Checklist

| Deliverable | Our Plan |
|-------------|----------|
| 5-min Demo Video | Problem → one polished workflow → business value → platform generalization (30 sec) |
| 5-min Architecture Walkthrough | Separate video: technical deep-dive for engineers who want detail |
| GitHub Repository | Monorepo with setup scripts, seed data, demo scenario, README |

### 1.6 Scope Discipline (Critical)

**We are NOT building:** AI ERP, AI HR, AI Finance, AI Marketing, AI IT ops suite.

**We ARE building:** One decision loop, deeply solved:

```
Signal → Context → Reasoning → Recommendation → Approval → Learning
```

Uncle's full vision (HR, Aadhar, CEO dashboard, marketing, Houdini integration) lives in **Future Roadmap only**. Mention in passing; do not demo.

---

## 2. Problem Statement

### 2.1 Hackathon Problem (Official)

XL Ventures asks teams to build a **reusable Agentic Decision Intelligence Platform** that:

1. Ingests customer interactions (meetings, transcripts, CRM, emails)
2. Gathers organizational context (playbooks, docs, history)
3. Analyzes opportunities, risks, and missing information
4. Recommends next best actions
5. Explains reasoning with evidence and confidence
6. Supports human-in-the-loop review
7. Learns from previous interactions via memory

**Evaluation:** 70% Platform quality | 30% Business use case

### 2.2 Real-World Problem (Uncle's VFX Studio)

Modern creative production runs on **connected data** but most tools treat it as **isolated records**:

```
Spreadsheets  +  Chat threads  +  Folder structures  +  Production trackers
                              ↓
              No single view of "what breaks if this changes?"
```

**Uncle's pipeline requirements (from WhatsApp):**

| # | Requirement | Platform Mapping |
|---|-------------|------------------|
| 1 | Concept development with versions, notes, previews, QC | Interaction ingestion + QC Agent |
| 2 | Concept → 3D / Gaussian splat environments | Pipeline Agent + asset graph |
| 3 | 14 departments (modeling → comp) | Department nodes + `PASSES_CACHE_TO` edges |
| 4 | Auto cache propagation on upstream updates | Dependency Agent + invalidation protocol |
| 5 | Job assignment, deadlines, feedback tracking | Coordinator workflows + NBA engine |
| 6 | Online QC with versions, notes, supervisor feedback | QC ingestion + HITL dashboard |
| 7 | HR: resumes, tests, hiring by department | HR Agent (future MCP adapter) |
| 8 | IT: GPU, A/C, Aadhar login, access control | IT Agent + governance layer |
| 9 | CEO view: projects, costing, clients, financial health | CEO/Finance Agent + executive dashboard |
| 10 | AI in Houdini/Katana pipeline | Pipeline MCP servers (extensibility demo) |
| 11 | Salaries, attendance, employee QC reports | HR Agent |
| 12 | SW/HW subscriptions, allocation | IT Asset Agent |
| 13 | Social media, events, marketing analysis | Marketing Agent |
| 14 | Company-wide unified intelligence | Enterprise Knowledge Graph |

### 2.3 Generalized Problem (Beyond VFX)

Any large B2B operation faces the same structural failure:

> **Decisions require connected context, but data lives in silos.**

| Domain | Siloed Data | Connected Question |
|--------|-------------|-------------------|
| VFX Production | Trackers, folders, chats | "What shots break if this rig changes?" |
| SaaS Sales | CRM, emails, support tickets | "Which accounts are at churn risk this week?" |
| Staffing | ATS, calendars, client reqs | "Who should we assign given skills + availability?" |
| Customer Success | Usage logs, QBR notes | "What action prevents this renewal from slipping?" |
| Energy / Ops | IoT, maintenance logs | "What assets fail if we defer this maintenance?" |

**Praxis AI solves the meta-problem:** ingest signals → connect context → reason → recommend → explain → learn.

### 2.4 Why Uncle's Problem = Hackathon PS

| Hackathon Requirement | Uncle's Studio Equivalent |
|-----------------------|---------------------------|
| Ingest customer interactions | Client QC notes, review videos, briefs |
| Gather organizational context | Pipeline SOPs, shot history, artist performance |
| Analyze risks & opportunities | Deadline impact, missing inputs, GPU capacity |
| Recommend next best actions | Reassign artist, rerun sim, escalate to client |
| Explain with evidence | "Artist offline + 3 downstream shots blocked" |
| Human-in-the-loop | VFX supervisor approves before execution |
| Memory & learning | "Cape clipping → collision tolerance fix worked 92%" |

**Conclusion:** Same problem. VFX is the proof domain. Platform is the product.

---

## 3. Hackathon Alignment

### 3.1 Evaluation Criteria Mapping

#### Platform (70%)

| Criterion | How Praxis AI Scores |
|-----------|---------------------|
| **Agentic AI architecture** | LangGraph planner orchestrating 6 specialized agents with typed tools |
| **Reusability & extensibility** | Domain Adapter pattern — swap VFX for SaaS Sales via config + graph schema |
| **Memory & orchestration** | 3-tier memory (Redis / Postgres / pgvector) + event-sourced graph |
| **User experience** | Command center dashboard, graph viz, evidence drawer, HITL approval flow |
| **Creativity & innovation** | **Time Travel** — reconstruct why delivery slipped across event chain |

#### Business Use Case (30%)

| Criterion | How Praxis AI Scores |
|-----------|---------------------|
| **Domain understanding** | 14-dept pipeline, cache propagation, remote studio ops |
| **Business reasoning** | Multi-objective NBA: deadline + cost + capacity + quality |
| **NBA quality** | Ranked actions with confidence, owner, deadline, blast radius |
| **Evaluation methodology** | Simulated A/B: manual coordinator vs Praxis (time-to-resolution, accuracy) |

### 3.2 What Judges Will Penalize (Avoid)

| Anti-Pattern | Our Approach |
|--------------|--------------|
| Fancy UI, weak reasoning | Graph-grounded NBAs with evidence trees |
| 25 agents, no orchestration | 1 Planner + 5 Executors + 1 Explainability |
| LangChain soup | LangGraph state machine with explicit nodes |
| Vector-only RAG | Hybrid: graph traversal + keyword + vector |
| Kubernetes microservices | Monorepo, 4 services max for hackathon |
| Scope creep | **One polished workflow** for demo; rest as roadmap |

### 3.3 Winning Formula

```
Clean architecture
+ One end-to-end polished workflow
+ Explainability with evidence
+ Knowledge graph (secret weapon)
+ Memorable demo moment (Time Travel)
= High score
```

---

## 4. Solution Overview

### 4.1 Product Definition

**Praxis AI** = Platform Core + Domain Adapters + Experience Layer

```
┌─────────────────────────────────────────────────────────┐
│                   EXPERIENCE LAYER                       │
│  Dashboard │ Graph Explorer │ NBA Inbox │ Time Travel     │
└──────────────────────────┬──────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────┐
│                 ORCHESTRATION LAYER                      │
│              Planner Agent (LangGraph)                   │
│    Meeting │ Knowledge │ Dependency │ Risk │ Recommend  │
└──────────────────────────┬──────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────┐
│                  INTELLIGENCE LAYER                      │
│         LLM (GPT-4o/5) + SLM for classification          │
│         Recommendation Agent (+ Evidence Output)          │
└──────────────────────────┬──────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────┐
│                    DATA LAYER                            │
│  PostgreSQL │ pgvector │ Neo4j │ Redis │ Object Storage  │
└──────────────────────────────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────┐
│              TRUST & GOVERNANCE LAYER                    │
│  RBAC │ Audit Log │ HITL Gates │ MCP Tool Sandboxing     │
└──────────────────────────────────────────────────────────┘
```

### 4.2 Core Value Propositions

1. **Connected Intelligence** — Relationships, not rows
2. **Agent-Native NBA** — Dynamic actions, not static journeys
3. **Explainable by Construction** — Evidence from graph queries, not LLM guesses
4. **Human Authority** — AI recommends; humans approve
5. **Institutional Memory** — Every approved action strengthens future recommendations

### 4.3 MVP Scope (Hackathon Build — Reduced)

**Build fully (this is the entire hackathon):**

| Component | Scope |
|-----------|-------|
| **One workflow** | QC feedback on Shot 105 → impact analysis → 3 NBAs → HITL approve → memory update |
| **Planner** | LangGraph orchestrator with dynamic agent routing |
| **4 executor agents** | Context, Dependency, Risk, Recommendation (+ explainability built into Recommendation) |
| **Knowledge graph** | Neo4j — production pipeline only (shots, assets, departments, artists, tasks) |
| **Memory** | Postgres + pgvector (events, decisions, semantic patterns) |
| **Session state** | Redis OR in-process cache if Redis setup is risky |
| **Time Travel** | Event log replay — "why did delivery slip?" |
| **UI** | Command center, NBA inbox + evidence, graph blast-radius animation, QC portal, Time Travel |

**Do NOT build for hackathon:**

| Removed from MVP | Why |
|------------------|-----|
| HR / resumes / Aadhar / attendance | Scope creep; judges see "AI ERP" |
| CEO / finance / costing dashboard | Roadmap only; tiny project summary card is enough |
| Marketing / social media | Roadmap only |
| IT / GPU / A/C control | At most: one seeded "render node alert" as Risk Agent input |
| Houdini/Katana MCP (real) | Roadmap; optional mock "action preview" text only |
| 14-department full automation | Graph schema models it; demo shows 4-node chain |
| Live domain switcher demo | One static slide showing adapter pattern; no second domain build |

**Optional if time allows:**

- SaaS adapter schema file (`adapters/saas-sales/`) — proves adapter concept in README
- React Flow agent orchestration panel (logs panel is sufficient fallback)
- WebSocket real-time NBA push (polling fallback is fine)

---

## 5. Platform vs Domain Architecture (Generalization)

### 5.1 Design Principle: Separate Cognition from Domain

The hackathon rewards **reusability**. We achieve this via a **Domain Adapter** pattern:

```
Platform Core (domain-agnostic)
├── Planner Agent
├── Agent Registry
├── Memory Manager
├── Graph Engine Interface
├── Retrieval Engine (hybrid)
├── Explainability Engine
├── HITL Workflow Engine
└── Event Bus

Domain Adapter (pluggable per vertical)
├── Entity Schema (graph node/edge types)
├── Business Rules (config YAML)
├── Tool Registry (MCP servers)
├── KPI Definitions
├── Ingestion Parsers
└── UI Widgets (domain-specific panels)
```

### 5.2 Domain Adapter Interface

```typescript
interface DomainAdapter {
  id: string;                          // "vfx" | "saas_sales" | "staffing"
  name: string;
  graphSchema: GraphSchemaDefinition;
  businessRules: BusinessRuleSet;
  agents: AgentConfig[];               // which executors to enable
  mcpServers: MCPServerConfig[];
  kpiDefinitions: KPIDefinition[];
  ingestionParsers: ParserConfig[];
  demoScenario: DemoScenario;
}
```

### 5.3 The Universal Decision Pattern (Why This Is NOT "VFX Only")

VFX is the **reference implementation**, not the product. The product is **dependency-driven decision intelligence**.

```
Something Changed → What Is Affected? → Who Should Act? → Best Action → Why?
```

| Domain | "Something Changed" | Downstream Impact |
|--------|---------------------|-------------------|
| **VFX** (demo) | Client QC note on hero cape | Cloth sim → Lighting → Comp blocked |
| Software | DB schema change | API → Frontend → Deployment blocked |
| Manufacturing | Supplier delay | Raw material → Assembly → Shipping delayed |
| Customer Success | Support ticket spike | Usage drops → Renewal at risk |
| Staffing | Candidate rejects offer | Project understaffed → Delivery risk |

**Entities change. The decision loop does not.**

Judges do NOT need to see five domains working. They need **one sentence + one slide**:

```
Praxis Core (Planner, Memory, Graph, Recommendation)
         │
    VFX · Software · Manufacturing · Staffing · Customer Success
```

30 seconds. Done.

### 5.4 Generalization Examples (Reference Only — Not Built)

| Platform Capability | VFX Adapter | SaaS Sales Adapter | Staffing Adapter |
|--------------------|-------------|-------------------|------------------|
| Interaction ingestion | QC video notes | Sales call transcript | Client requirement email |
| Graph entity | Shot, Asset, Artist | Account, Deal, Contact | Candidate, Client, Role |
| Dependency edge | `DEPENDS_ON` (pipeline) | `INFLUENCES` (deal stage) | `REQUIRES_SKILL` |
| Risk signal | Missing plate, blocked shot | Low engagement, support ticket spike | Bench time, skill gap |
| NBA example | Reassign lighting artist | Schedule exec QBR | Propose 3 candidates |
| Success metric | Delivery date met | Renewal closed | Time-to-fill reduced |

### 5.5 Why This Wins on "Reusability" (70% Platform Score)

Judges see:
1. **Same decision loop** documented for multiple domains (table above)
2. **Domain Adapter YAML** in repo (`adapters/vfx/`, `adapters/saas-sales/` schema files)
3. **Platform core** has zero VFX-specific logic in planner code

We do **not** need a live second-domain demo to score reusability — we need **clear architectural separation** plus one deeply polished VFX workflow.

---

## 6. Business Domain: VFX Creative Production

### 6.1 Domain Profile

| Attribute | Value |
|-----------|-------|
| Business type | B2B remote VFX/CG production studio |
| Clients | Film production houses, studios |
| Team model | Small, flat hierarchy — manager talks to client AND artists directly |
| Core pain | Communication gaps, dependency blindness, manual coordination |
| Data modality | Text, images, video, 3D caches (Alembic/USD), metadata |

### 6.2 Production Pipeline (14 Departments)

```
Concept → Modeling → Texturing → Grooming → Rigging → Muscle
    → Animation → Cloth Modeling → Lookdev → FX
    → Cloth Sim → Muscle Sim → Hair Sim → Lighting → Compositing
```

Each department:
- Receives **caches** from upstream
- Produces **caches** for downstream
- Attaches **versions**, **notes**, **QC status**

**Critical rule:** Update in base department → cascade invalidation downstream.

### 6.3 Two Connected Graphs (from Samyama Reference)

#### Graph A: Project Delivery & Quality Control

**Purpose:** Deadline visibility, blockers, missing inputs, ownership

**Entities:** Project, Client, Sequence, Shot, Asset, Task, Milestone, Deadline, Owner, Artist, Vendor, Review Note, Quality Issue, Missing Input, Approval, Delivery Package

**Key relationships:**
- `belongs_to_project`, `has_deadline`, `depends_on`, `blocked_by`
- `missing_input_for`, `owned_by`, `assigned_to`, `reviewed_by`
- `quality_issue_on`, `impacts_delivery`, `resolved_by`

#### Graph B: VFX / CG Production Pipeline

**Purpose:** Asset impact analysis, version provenance, cache dependencies

**Entities:** Script, Digital Character, Model, Rig, Texture, Simulation, Plate, Version, Render, Cache

**Key relationships:**
- `contains_shot`, `uses_asset`, `version_of`, `passes_cache_to`
- `approved_by`, `reused_from`, `requested_change`

Both graphs **connect** via shared nodes: Project, Shot, Asset, Artist.

### 6.4 Stakeholders & Personas

| Persona | Role | Primary Need |
|---------|------|--------------|
| **Suresh (Studio Head)** | VFX Manager / Coordinator | Delivery confidence, blocker visibility |
| **Supervisor** | QC / creative lead | Review feedback, approve NBAs |
| **Artist** | Department specialist | Clear next task, no surprise rework |
| **Client** | Production house | QC portal, milestone visibility |

---

## 7. Business Process, Journey, Decision Points & KPIs

### 7.1 Business Process (End-to-End)

```
1. INTAKE
   Client submits brief (text/image/drawing)
   → Concept versions generated → QC previews

2. PRODUCTION
   Concept approved → 3D pipeline execution
   → Caches flow dept-to-dept
   → Auto-invalidation on upstream changes

3. QC & REVIEW
   Renders published → Supervisor/client feedback
   → Notes mapped to shots/assets

4. DECISION & ACTION
   Praxis ingests signal → analyzes graph → recommends NBA
   → Supervisor approves → agents execute (or human executes)

5. DELIVERY
   Approved versions packaged → client delivery → memory update
```

*(HR, IT, finance, marketing run in parallel in uncle's real studio — out of hackathon scope; see Section 25.)*

### 7.2 Customer Journey (Client Perspective)

| Stage | Touchpoint | Platform Role |
|-------|-----------|---------------|
| Briefing | Upload references + script | Ingestion → graph nodes created |
| Production | Milestone updates | Automated status from graph state |
| Review | QC portal (video + notes) | QC ingestion → triggers Planner |
| Change request | Annotated frame + text | Dependency analysis → impact report |
| Delivery | Final package | Delivery node + approval chain |

### 7.3 Critical Decision Points

| Decision Point | Inputs | NBA Output Example |
|----------------|--------|-------------------|
| **Resource allocation** | Workload, skills, attendance, deadline | "Assign lighting fix to Maya (mid-level, online, 40% capacity)" |
| **Pipeline invalidation** | Upstream cache hash change | "Invalidate hair sim + lighting + comp for Shots 105, 108, 112" |
| **QC remediation** | Client note severity + dependency graph | "Adjust Houdini collision tolerance → low-res test sim" |
| **Deadline risk** | Critical path + blockers | "Escalate missing plate request to client — blocks 4 shots" |
| **Infrastructure** | GPU load (seeded alert) | "Route render to Node B; avoid fluctuating Node A" |

### 7.4 Success Metrics (KPIs)

| KPI | Definition | Target (Demo) | Measurement |
|-----|------------|---------------|-------------|
| **Cycle Time Reduction** | Time to propagate asset update across pipeline | -40% vs manual | Event timestamps in graph |
| **Time-to-NBA** | Signal ingestion → recommendation displayed | < 30 seconds | Platform telemetry |
| **Intervention Accuracy** | HITL approval rate without modification | > 80% | Approval logs |
| **Blocker Discovery Speed** | Time to identify all affected downstream tasks | < 5 seconds | Graph query benchmark |
| **Resource Utilization** | Active task time / available artist hours | > 75% | Workload graph |
| **Memory Improvement** | NBA confidence on repeated issue types | +10% over 30 days | Embedding similarity + outcome |

---

## 8. Functional Requirements (SRS)

### 8.1 Module: Interaction Ingestion

| ID | Requirement | Priority |
|----|-------------|----------|
| ING-01 | Ingest text notes (client, supervisor, meeting) | P0 |
| ING-02 | Ingest meeting transcripts (Whisper / paste) | P0 |
| ING-03 | Ingest QC annotations linked to shot/timecode | P0 |
| ING-04 | Ingest email/CRM updates (webhook or paste) | P1 |
| ING-05 | Ingest image references with OCR | P1 |
| ING-06 | Parse intent: feedback, change request, approval, blocker | P0 |
| ING-07 | Normalize to Interaction entity in graph | P0 |

### 8.2 Module: Organizational Context Retrieval

| ID | Requirement | Priority |
|----|-------------|----------|
| CTX-01 | Hybrid retrieval: graph + keyword + vector | P0 |
| CTX-02 | Query playbooks and SOPs (embedded documents) | P0 |
| CTX-03 | Retrieve similar past projects/issues | P0 |
| CTX-04 | Multi-hop dependency traversal (OpenCypher) | P0 |
| CTX-05 | Artist workload and availability lookup | P0 |
| CTX-06 | Client history and contract terms | P1 |
| CTX-07 | GPU/license availability | P1 |

### 8.3 Module: Analysis & Risk Detection

| ID | Requirement | Priority |
|----|-------------|----------|
| ANA-01 | Identify blocked shots/tasks | P0 |
| ANA-02 | Compute deadline impact paths | P0 |
| ANA-03 | Detect missing inputs | P0 |
| ANA-04 | Flag resource conflicts | P0 |
| ANA-05 | Calculate financial impact of proposed actions | P1 |
| ANA-06 | Detect repeated quality issue patterns | P1 |
| ANA-07 | Infrastructure risk (power, GPU) | P2 (mock) |

### 8.4 Module: Next Best Action Engine

| ID | Requirement | Priority |
|----|-------------|----------|
| NBA-01 | Generate ranked list of actions (max 5) | P0 |
| NBA-02 | Each action: title, owner, deadline, priority | P0 |
| NBA-03 | Confidence score (0-100%) | P0 |
| NBA-04 | Evidence chain per action | P0 |
| NBA-05 | Blast radius visualization (affected nodes) | P0 |
| NBA-06 | Support action types: assign, invalidate, escalate, execute script | P0 |
| NBA-07 | Multi-objective optimization (deadline + cost + quality) | P1 |

### 8.5 Module: Explainability

| ID | Requirement | Priority |
|----|-------------|----------|
| EXP-01 | Evidence tree: source → inference → recommendation | P0 |
| EXP-02 | Link to source artifacts (transcript, QC note, graph path) | P0 |
| EXP-03 | Confidence breakdown by evidence type | P0 |
| EXP-04 | Counterfactual: "What if we don't act?" | P1 |
| EXP-05 | Time Travel: event chain reconstruction | P0 |

### 8.6 Module: Human-in-the-Loop

| ID | Requirement | Priority |
|----|-------------|----------|
| HITL-01 | NBA inbox with pending recommendations | P0 |
| HITL-02 | Approve / Modify / Reject actions | P0 |
| HITL-03 | Modification captures reason (feeds memory) | P0 |
| HITL-04 | Role-based visibility (supervisor vs artist vs CEO) | P1 |
| HITL-05 | Audit log of all decisions | P0 |

### 8.7 Module: Memory & Learning

| ID | Requirement | Priority |
|----|-------------|----------|
| MEM-01 | Short-term: conversation/session context (Redis) | P0 |
| MEM-02 | Long-term: structured decisions + outcomes (Postgres) | P0 |
| MEM-03 | Semantic: issue→resolution embeddings (pgvector) | P0 |
| MEM-04 | Strengthen successful patterns on approval | P0 |
| MEM-05 | Decay/revise patterns on rejection | P1 |

### 8.8 Module: Production Pipeline (VFX-Specific)

| ID | Requirement | Priority |
|----|-------------|----------|
| VFX-01 | 14-department graph model | P0 (schema) |
| VFX-02 | Cache version tracking | P0 |
| VFX-03 | Cascade invalidation on upstream change | P1 |
| VFX-04 | QC portal with version publishing | P1 |
| VFX-05 | Houdini/Katana MCP integration | P2 (stub) |

### 8.9 Module: Executive & Admin (Roadmap Only — Not Hackathon Scope)

| ID | Requirement | Priority |
|----|-------------|----------|
| ADM-01 | CEO dashboard: projects, costing, margins | **Roadmap** |
| ADM-02 | HR: resume parsing, dept categorization | **Roadmap** |
| ADM-03 | IT: GPU tracking, access logs | **Roadmap** (seed one alert for demo) |
| ADM-04 | Marketing: social engagement correlation | **Roadmap** |

> **Implementation note:** These appear in uncle's requirements and Future Roadmap (Section 25). Do not implement for hackathon MVP.

---

## 9. Non-Functional Requirements

| Category | Requirement | Target |
|----------|-------------|--------|
| **Performance** | Graph dependency query (3-hop) | < 500ms |
| **Performance** | End-to-end NBA generation | < 30s |
| **Performance** | Dashboard initial load | < 3s |
| **Scalability** | Concurrent users (hackathon) | 10+ |
| **Scalability** | Graph size (demo) | 10K nodes |
| **Availability** | Uptime during demo | 99% (cloud deploy) |
| **Security** | Authentication | Supabase Auth / Clerk |
| **Security** | RBAC | Role-based graph query filters |
| **Security** | Audit trail | All NBA decisions logged |
| **Security** | LLM data isolation | No raw client assets sent to LLM; send graph summaries |
| **Maintainability** | Agent addition | New agent = new LangGraph node + config |
| **Extensibility** | New domain | New adapter YAML + schema, no core changes |
| **Usability** | NBA comprehension | Supervisor understands action in < 10s |
| **Reliability** | Graceful LLM failure | Fallback to rule-based graph recommendations |

---

## 10. Agent Architecture

### 10.1 Orchestration: LangGraph State Machine

We use **LangGraph** (not generic LangChain chains) because NBA is inherently a **graph of decisions**.

```python
# Conceptual LangGraph flow
State = {
    "interaction": Interaction,
    "context": RetrievedContext,
    "graph_subgraph": GraphSubgraph,
    "risks": list[Risk],
    "recommendations": list[NBA],
    "evidence": EvidenceTree,
    "hitl_status": str,
    "memory_updates": list[MemoryUpdate]
}
```

### 10.2 Agent Roster (Reduced — 5 Total)

| Agent | Type | Responsibility | Tools |
|-------|------|----------------|-------|
| **Planner Agent** | Orchestrator | Intent parse, decompose, delegate, synthesize | Agent dispatch, memory read |
| **Context Agent** | Executor | Parse interaction + hybrid retrieval (docs, SOPs, similar past issues) | pgvector, keyword search, entity linker |
| **Dependency Agent** | Executor | Graph traversal, impact analysis, blast radius | Neo4j Cypher, path algorithms |
| **Risk Agent** | Executor | Deadline pressure, artist availability, blockers | Graph analytics, workload lookup |
| **Recommendation Agent** | Executor | Synthesize ranked NBAs **+ build evidence tree** | Scoring, citation linker |

**Merged for simplicity:** Meeting Agent + Knowledge Agent → **Context Agent**. Explainability Agent → built into **Recommendation Agent** output schema.

**Not separate agents:** HR, IT, CEO, Marketing — these were scope creep. Risk Agent reads seeded infrastructure alerts from graph nodes if needed.

### 10.3 Planner Agent Workflow

```
1. RECEIVE signal (QC note, transcript, manual query)
2. CLASSIFY intent (remediation | allocation | impact_query | escalation)
3. PLAN which agents to invoke (dynamic, not all every time)
4. DISPATCH agents (parallel where possible)
5. SYNTHESIZE agent outputs into unified context
6. DELEGATE to Recommendation Agent (includes evidence tree)
7. PRESENT to HITL queue
8. ON APPROVAL → trigger Memory Update
```

### 10.4 Agent Communication Pattern

```
                    ┌─────────────┐
                    │   Planner   │
                    └──────┬──────┘
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
    ┌────────────┐  ┌────────────┐  ┌────────────┐
    │  Context   │  │ Dependency │  │    Risk    │
    │   Agent    │  │   Agent    │  │   Agent    │
    └──────┬─────┘  └──────┬─────┘  └──────┬─────┘
           └───────────────┼───────────────┘
                           ▼
                    ┌────────────┐
                    │ Recommend  │
                    │ (+ Evidence)│
                    └──────┬─────┘
                           ▼
                    ┌────────────┐
                    │   HITL     │
                    │  Dashboard │
                    └────────────┘
```

### 10.5 MCP Tool Integration (Extensibility)

For hackathon, implement **1 real MCP server** + document others:

| MCP Server | Status | Purpose |
|------------|--------|---------|
| `graph-query-server` | **Build** | Neo4j Cypher tools for agents |
| `qc-webhook-server` | **Build** | Receive QC portal submissions |

**Roadmap (document only):** `pipeline-mock-server`, `houdini-hom-server`, `katana-api-server`

**MCP principle:** Agents never hardcode tool APIs. Tools are discovered dynamically.

---

## 11. Knowledge Graph Schema

### 11.1 Node Types

```cypher
// Core Production
(:Project {id, name, status, budget, deadline, client_id})
(:Sequence {id, name, project_id})
(:Shot {id, name, frame_range, status, complexity_score})
(:Asset {id, name, type, version, hash, department_origin})
(:Cache {id, path, format, hash, version, created_at})
(:Department {id, name, order_index})
(:Task {id, title, status, priority, due_date})
(:Version {id, number, status, preview_url})

// People & Org
(:Client {id, name, company})
(:Artist {id, name, department, skill_tags, availability})
(:Supervisor {id, name, role})

// Quality & Interaction
(:ReviewNote {id, text, severity, timecode, created_at})
(:QualityIssue {id, type, severity, status, repeat_count})
(:MissingInput {id, type, description, status})
(:Interaction {id, source, text, timestamp, intent})
(:Approval {id, status, approver, timestamp})

// Infrastructure (demo)
(:RenderNode {id, name, gpu_model, vram_gb, status, power_alert})
(:SoftwareLicense {id, product, seats, available})

// Business
(:Milestone {id, name, due_date, status})
(:CostEntry {id, amount, category, timestamp})
```

### 11.2 Relationship Types

```cypher
// Production flow
(Shot)-[:BELONGS_TO]->(Sequence)
(Sequence)-[:PART_OF]->(Project)
(Asset)-[:USED_IN]->(Shot)
(Asset)-[:CREATED_BY]->(Department)
(Department)-[:PASSES_CACHE_TO]->(Department)
(Cache)-[:PRODUCED_BY]->(Asset)
(Asset)-[:DEPENDS_ON]->(Asset)
(Shot)-[:BLOCKED_BY]->(MissingInput)
(Task)-[:ASSIGNED_TO]->(Artist)
(Task)-[:FOR_SHOT]->(Shot)
(Version)-[:VERSION_OF]->(Asset)

// Quality
(ReviewNote)-[:ON_SHOT]->(Shot)
(QualityIssue)-[:AFFECTS]->(Asset)
(Approval)-[:FOR_VERSION]->(Version)
(Interaction)-[:REFERENCES]->(Shot)

// Impact
(Asset)-[:INVALIDATES]->(Cache)
(Task)-[:IMPACTS_DELIVERY]->(Milestone)
(MissingInput)-[:BLOCKS]->(Task)

// Infrastructure
(RenderNode)-[:PROCESSES]->(Task)
(SoftwareLicense)-[:REQUIRED_BY]->(Department)
```

### 11.3 Example Impact Query

```cypher
// "What is affected if Asset 'HeroRig_v12' changes?"
MATCH (a:Asset {name: 'HeroRig_v12'})
MATCH path = (a)-[:DEPENDS_ON|USED_IN|PASSES_CACHE_TO*1..5]->(downstream)
RETURN path, downstream
```

### 11.4 Vector Properties

Embed and store on nodes:
- `ReviewNote.text` → find similar past issues
- `Project.brief` → find similar projects
- `Interaction.text` → semantic linking

---

## 12. Memory Architecture

### 12.1 Three-Tier Memory Model

| Tier | Technology | Stores | TTL |
|------|------------|--------|-----|
| **Short-term** | Redis | Session context, active planner state, pub/sub events | Minutes–hours |
| **Long-term** | PostgreSQL | Users, projects, NBA history, HITL decisions, outcomes | Permanent |
| **Semantic** | pgvector (in Postgres) | Embeddings of notes, SOPs, resolutions | Permanent |

**Why not one vector DB?** Judges appreciate intentional separation. Relational for facts, vectors for meaning, graph for relationships.

### 12.2 Memory Record Schema

```sql
CREATE TABLE nba_decisions (
    id UUID PRIMARY KEY,
    interaction_id UUID,
    recommendations JSONB,
    evidence JSONB,
    confidence FLOAT,
    hitl_status TEXT,  -- pending | approved | modified | rejected
    hitl_modifier UUID,
    hitl_reason TEXT,
    outcome JSONB,
    created_at TIMESTAMPTZ,
    resolved_at TIMESTAMPTZ
);

CREATE TABLE memory_patterns (
    id UUID PRIMARY KEY,
    issue_embedding VECTOR(1536),
    issue_type TEXT,
    resolution TEXT,
    success_count INT,
    failure_count INT,
    last_used TIMESTAMPTZ
);
```

### 12.3 Learning Loop

```
Interaction → NBA → HITL Decision → Outcome Tracked
                                        ↓
                              Approved + Success?
                              ↙              ↘
                    Strengthen pattern    Weaken/revise pattern
                    in pgvector           in pgvector
                              ↘              ↙
                         Update graph edge weights
                         (e.g., RESOLVED_BY relationships)
```

### 12.4 Event Sourcing (Time Travel Foundation)

Every state change emits an event:

```json
{
  "event_id": "evt_001",
  "timestamp": "2026-06-27T14:32:00Z",
  "type": "cache_invalidated",
  "actor": "system",
  "entity": {"type": "Asset", "id": "HeroRig_v12"},
  "caused_by": "evt_000",
  "payload": {"downstream_shots": ["105", "108", "112"]}
}
```

Stored in Postgres `events` table → powers Time Travel replay.

---

## 13. Technology Stack

### 13.1 Final Stack (Hackathon-Optimized)

| Layer | Technology | Justification |
|-------|------------|---------------|
| **Frontend** | Next.js 15 + TypeScript | Fast dev, great UX, easy Vercel deploy |
| **UI** | shadcn/ui + Tailwind CSS | Polished components, consistent design |
| **Charts** | Recharts | KPI dashboards, deadline charts |
| **Graph Viz** | Cytoscape.js | Dependency blast radius, impact paths |
| **Workflow Viz** | React Flow | Agent orchestration view (architecture demo) |
| **Backend** | Python + FastAPI | AI ecosystem, async, OpenAPI docs |
| **Agent Framework** | LangGraph | Graph-native orchestration, stateful agents |
| **LLM** | GPT-4o / GPT-5 (API) | Strong reasoning; use structured outputs |
| **Primary DB** | PostgreSQL (Supabase) | Projects, users, memory, events |
| **Vector Search** | pgvector | Semantic memory, hybrid retrieval |
| **Knowledge Graph** | Neo4j Aura (free tier) | Relationship queries, impact analysis |
| **Cache / Pub-Sub** | Redis (Upstash) | Session memory, real-time updates |
| **Auth** | Supabase Auth | Don't build auth from scratch |
| **Storage** | Supabase Storage | QC previews, documents |
| **Speech** | OpenAI Whisper API | Meeting transcription |
| **OCR** | Tesseract (local) or Google Vision | QC screenshot text |
| **Deploy** | Vercel + Railway + Neo4j Aura | Deploy in < 1 hour |

### 13.2 What We Explicitly Avoid

| Avoid | Use Instead |
|-------|-------------|
| LangChain everywhere | LangGraph only |
| Pinecone / Weaviate | pgvector |
| MongoDB | PostgreSQL |
| Kafka / RabbitMQ | Redis Pub/Sub |
| Kubernetes | Railway / Vercel |
| 25 agents | 7 focused agents |
| Microservices | Modular monolith |

### 13.3 Optional: Samyama Graph

The reference docs highlight **Samyama Graph** as a unified graph+vector engine. For hackathon:

| Option | Pros | Cons |
|--------|------|------|
| **Neo4j + pgvector** (recommended) | Familiar, fast setup, great viz tools | Two data stores |
| **Samyama Graph** | Single engine, impressive technically | Less familiar, setup risk |

**Recommendation:** Neo4j for hackathon reliability. Mention Samyama as production evolution in architecture video.

### 13.4 Development Tools

| Tool | Purpose |
|------|---------|
| Docker Compose | Local Neo4j + Postgres + Redis |
| pytest | Backend tests |
| Playwright | E2E demo flow test |
| GitHub Actions | CI lint + test |
| Swagger (FastAPI) | API docs for judges |

---

## 14. System Architecture

### 14.1 High-Level Architecture Diagram

```mermaid
flowchart TB
    subgraph Experience["Experience Layer"]
        UI[Next.js Dashboard]
        QC[QC Portal]
        GraphUI[Graph Explorer]
        TT[Time Travel View]
    end

    subgraph API["API Layer"]
        FAST[FastAPI Backend]
    end

    subgraph Orchestration["Orchestration Layer"]
        LG[LangGraph Planner]
        CA[Context Agent]
        DA[Dependency Agent]
        RA[Risk Agent]
        REC[Recommendation Agent]
    end

    subgraph Intelligence["Intelligence Layer"]
        LLM[GPT-4o / GPT-5]
        WH[Whisper]
    end

    subgraph Data["Data Layer"]
        PG[(PostgreSQL + pgvector)]
        NEO[(Neo4j)]
        REDIS[(Redis)]
        S3[Supabase Storage]
    end

    UI --> FAST
    QC --> FAST
    GraphUI --> FAST
    TT --> FAST

    FAST --> LG
    LG --> CA & DA & RA
    CA & DA & RA --> REC
    REC --> FAST

    CA --> WH
    CA & DA & RA & REC --> LLM

    LG --> PG & NEO & REDIS
    KA --> PG
    DA --> NEO
    FAST --> S3
```

### 14.2 Component Responsibilities

| Component | Responsibility |
|-----------|----------------|
| **Next.js Dashboard** | NBA inbox, project overview, HITL approval, KPI cards |
| **QC Portal** | Submit feedback with shot link + optional image |
| **Graph Explorer** | Interactive Cytoscape.js dependency visualization |
| **Time Travel View** | Event timeline with causal chain |
| **FastAPI** | REST + WebSocket, auth middleware, agent invocation |
| **LangGraph Planner** | State machine, agent routing, error recovery |
| **Neo4j** | All relationship queries, impact analysis |
| **PostgreSQL** | Structured data, events, memory patterns |
| **Redis** | Active session state, real-time NBA notifications |

### 14.3 Data Flow Diagram

```mermaid
sequenceDiagram
    participant Client
    participant QC as QC Portal
    participant API as FastAPI
    participant Planner as LangGraph Planner
    participant Dep as Dependency Agent
    participant Risk as Risk Agent
    participant Rec as Recommendation Agent
    participant Neo4j
    participant PG as PostgreSQL
    participant UI as Dashboard

    Client->>QC: Submit feedback on Shot 105
    QC->>API: POST /interactions
    API->>Planner: Trigger NBA workflow
    Planner->>Dep: Analyze shot dependencies
    Dep->>Neo4j: Cypher impact query
    Neo4j-->>Dep: 3 downstream shots, 2 artists
    Planner->>Risk: Assess deadline + resource risk
    Risk->>PG: Check artist availability
    PG-->>Risk: Original artist offline
    Planner->>Rec: Synthesize recommendations + evidence
    Rec-->>API: 3 ranked NBAs with evidence trees
    API->>UI: Push to supervisor inbox
    UI->>API: Supervisor approves Action 1
    API->>PG: Log decision + emit event
    API->>Neo4j: Update graph state
```

### 14.4 Deployment Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Vercel    │     │   Railway   │     │ Neo4j Aura  │
│  (Frontend) │────▶│  (FastAPI)  │────▶│   (Graph)   │
└─────────────┘     └──────┬──────┘     └─────────────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
        ┌──────────┐ ┌──────────┐ ┌──────────┐
        │ Supabase │ │  Upstash │ │  OpenAI  │
        │ Postgres │ │  Redis   │ │   API    │
        └──────────┘ └──────────┘ └──────────┘
```

---

## 15. End-to-End Workflow

### 15.1 Demo Scenario: "Cape Clipping on Shot 105"

This is the **one polished workflow** for the hackathon demo.

#### Setup (Pre-loaded Seed Data)

- **Project:** "Film X — Hero Sequence"
- **Shot 105:** Hero cape cloth sim + lighting + comp
- **Asset chain:** Rig → Animation → Cloth Sim → Lighting → Comp
- **Artist A:** Cloth sim (logged out)
- **Artist B:** Lighting (online, 40% capacity)
- **Render Node A:** Power fluctuation alert active
- **Client note (seed):** "Cape clipping through armor, lighting too flat"

#### Step-by-Step Flow

| Step | System Action | Agent |
|------|---------------|-------|
| 1 | Client submits QC note via portal | Ingestion |
| 2 | Parse intent: `{type: remediation, severity: high, shots: [105]}` | Context Agent |
| 3 | Retrieve similar issues: "cape clipping" → 92% resolved via collision tolerance | Context Agent |
| 4 | Traverse graph: Shot 105 → Cloth Sim → Lighting → Comp; 200 frames affected | Dependency Agent |
| 5 | Risks: Artist A offline, Node A power alert, deadline in 48h | Risk Agent |
| 6 | Generate 3 NBAs with evidence trees | Recommendation Agent |
| 7 | Push to supervisor HITL inbox | Platform |
| 8 | Supervisor approves Action 1 | HITL |
| 9 | Graph updated; memory pattern strengthened | Platform |

#### Generated NBAs (Expected Output)

| Rank | Action | Owner | Confidence | Key Evidence |
|------|--------|-------|------------|--------------|
| 1 | Adjust Houdini collision tolerance + low-res test sim | Pipeline (auto) | 94% | Similar issue 92% success; 200 frames affected |
| 2 | Reassign lighting tweak to Artist B | Artist B | 87% | Artist A offline; B at 40% capacity |
| 3 | Route render to Node B (avoid power alert) | IT (auto) | 91% | Node A fluctuation last 4h |

### 15.2 Evidence Tree Example (Action 1)

```
Recommendation: Adjust collision tolerance (94%)
├── Meeting Transcript / QC Note
│   └── "Cape clipping through armor in Shot 105"
├── Similar Past Resolution (pgvector)
│   └── Project Y, Shot 67: collision tolerance +0.02 → resolved
├── Dependency Graph (Neo4j)
│   └── Shot 105 → ClothSim_Cape → Lighting_Key → Comp_Final
├── Artist Availability (Postgres)
│   └── Artist A: offline since 18:00
└── Deadline Analysis (Risk Agent)
    └── 48h to milestone; 6h estimated fix → within buffer
```

---

## 16. Explainability & Time Travel

### 16.1 Explainability Design (Judge Differentiator)

**Principle:** Every NBA must answer three questions:
1. **What** should we do?
2. **Why** should we do it?
3. **How confident** are we — and why?

**Implementation:**
- Evidence is **structured JSON**, not prose
- Each evidence item links to **clickable source** (graph node, document, event)
- Confidence is **decomposable**: graph certainty + semantic match + historical success rate

```json
{
  "recommendation_id": "nba_001",
  "action": "Adjust Houdini collision tolerance parameter",
  "confidence": 0.94,
  "confidence_breakdown": {
    "graph_impact_certainty": 0.98,
    "semantic_match_score": 0.91,
    "historical_success_rate": 0.92
  },
  "evidence": [
    {"type": "interaction", "ref": "int_105", "excerpt": "Cape clipping through armor"},
    {"type": "similar_case", "ref": "proj_y_shot_67", "similarity": 0.89},
    {"type": "graph_path", "ref": "cypher_q_12", "nodes": ["Shot105", "ClothSim", "Lighting"]},
    {"type": "attendance", "ref": "artist_a", "status": "offline"}
  ]
}
```

### 16.2 Time Travel Feature (Memorable Demo Moment)

**User query:** *"Why did delivery slip on Project Film X?"*

**System reconstructs causal chain from event log:**

```mermaid
flowchart LR
    E1[Client change request<br/>Jun 20] --> E2[Rig updated v11→v12<br/>Jun 21]
    E2 --> E3[Animation rework<br/>Jun 22]
    E3 --> E4[Cloth sim invalidated<br/>Jun 23]
    E4 --> E5[Lighting blocked<br/>Jun 24]
    E5 --> E6[Render failed Node A<br/>Jun 25]
    E6 --> E7[Delivery missed<br/>Jun 26]
```

**UI:** Interactive timeline. Click any event → see graph state at that moment, who was assigned, what NBA was recommended (if any), whether HITL approved.

**Why judges love this:** Proves the system reasons over **events**, not just retrieves text.

### 16.3 Counterfactual Analysis (P1)

For each NBA, optionally show:
- **If approved:** projected delivery date, cost impact
- **If rejected:** projected risk escalation

---

## 17. Human-in-the-Loop (HITL)

### 17.1 HITL Workflow States

```
GENERATED → PENDING_REVIEW → APPROVED → EXECUTING → COMPLETED
                          ↘ MODIFIED → EXECUTING
                          ↘ REJECTED → ARCHIVED (feeds memory)
```

### 17.2 HITL UI Requirements

| Element | Description |
|---------|-------------|
| **NBA Card** | Action title, priority badge, confidence meter |
| **Evidence Drawer** | Expandable tree with source links |
| **Blast Radius Mini-Graph** | Cytoscape preview of affected nodes |
| **Action Buttons** | Approve (green), Modify (yellow), Reject (red) |
| **Modify Modal** | Edit action details + reason field (required) |
| **Audit Trail** | Who decided what, when |

### 17.3 Role-Based Access

| Role | Can View | Can Approve |
|------|----------|-------------|
| Supervisor | All NBAs for their project | Yes |
| Studio Head (CEO) | All NBAs + financial impact | Yes (escalations) |
| Artist | NBAs assigned to them | No (execute only) |
| Coordinator | All NBAs | Modify + route |

### 17.4 Guardrails

- **No auto-execution** of financial or HR actions without approval
- **Pipeline scripts** shown as preview before execution
- **Rate limit** LLM-generated actions to 5 per interaction

---

## 18. UI/UX Design

### 18.1 Information Architecture

```
/                       → Executive overview (projects at risk, pending NBAs)
/projects/[id]          → Project detail (shots, timeline, graph)
/nba                    → NBA inbox (HITL queue)
/nba/[id]               → NBA detail (evidence, approve/reject)
/graph                  → Full graph explorer
/time-travel            → Event replay
/qc                     → QC submission portal (client/supervisor)
```

### 18.2 Key Screens

#### A. Command Center (Home)

```
┌────────────────────────────────────────────────────────────┐
│  PRAXIS AI          Project: Film X ▼    Supervisor ▼     │
├──────────────┬─────────────────────────┬───────────────────┤
│              │                         │                   │
│  PROJECTS    │   DEPENDENCY GRAPH      │  NBA INBOX (3)    │
│  AT RISK     │   [Cytoscape.js view]   │                   │
│  ─────────   │                         │  ⚡ Action 1 94%  │
│  Film X  ⚠   │   Shot 105 highlighted  │  ⚡ Action 2 87%  │
│  Film Y  ✓   │   Blast radius shown    │  ⚡ Action 3 91%  │
│              │                         │                   │
├──────────────┴─────────────────────────┴───────────────────┤
│  KPIs: Cycle Time ↓32%  │  GPU Util 78%  │  Margin 4.2%   │
└────────────────────────────────────────────────────────────┘
```

#### B. NBA Detail (Evidence-First)

- Left: Recommendation + action buttons
- Center: Evidence tree (clickable)
- Right: Blast radius graph
- Bottom: Timeline of related events

#### C. Time Travel

- Horizontal event timeline
- Graph snapshot panel (state at selected event)
- "Root cause" and "contributing factors" AI summary (grounded in events)

### 18.3 Design System

| Token | Value |
|-------|-------|
| Primary | Deep indigo `#4F46E5` |
| Success | Emerald `#10B981` |
| Warning | Amber `#F59E0B` |
| Danger | Rose `#F43F5E` |
| Background | Slate 950 (dark mode default — feels "production studio") |
| Font | Inter (UI) + JetBrains Mono (code/evidence) |

### 18.4 UX Principles for Judges

1. **10-second comprehension** — Supervisor understands NBA without reading docs
2. **Evidence always visible** — Never a black-box recommendation
3. **Graph is first-class** — Not buried in a tab
4. **Dark, professional aesthetic** — Matches VFX studio culture

---

## 19. Honest Viability Assessment

### 19.1 Can This Win? — Yes, With Caveats

**Realistic tier placement if executed well:**

| Outcome | Condition |
|---------|-----------|
| **Strong finalist** | Solid E2E workflow + working graph + evidence on every NBA |
| **Winner contender** | Above + memorable graph animation + Time Travel + clear story |
| **Also-ran** | Architecture-heavy demo, weak E2E, or judges think "AI ERP" |

This project has **genuine potential to be in the top 1–3** of 40–60 submissions because most teams will ship chatbots or RAG wrappers. You are building **decisions, not answers**.

### 19.2 Strengths (Why Judges Will Care)

| Strength | Why It Matters |
|----------|----------------|
| **Real problem** | Uncle's studio = credibility; not invented |
| **Visual impact** | Graph blast radius explains the platform in 5 seconds |
| **Actions, not chat** | "Reassign Artist B" beats "I detected clipping" |
| **Explainability** | Evidence tree answers "why should I trust this?" without saying "because GPT" |
| **Time Travel** | Almost nobody builds event replay — memorable |
| **Hackathon alignment** | Maps 1:1 to all 7 required workflow steps |
| **Reusability story** | Domain adapter pattern matches brief exactly |

### 19.3 Downsides That Could Stop You

| Risk | Severity | What Happens | Mitigation |
|------|----------|--------------|------------|
| **Presentation > code** | 🔴 Critical | Judges don't understand what you built | Problem-first story; three ideas only (Section 1.4) |
| **Scope creep** | 🔴 Critical | Half-built ERP; no polished workflow | Strict MVP (Section 4.3); uncle's extras → roadmap |
| **"VFX only" perception** | 🟡 Medium | Judges think it's niche | Positioning sentence (Section 1.1); universal pattern table (Section 5.3) |
| **Over-engineering** | 🟡 Medium | 7 agents, 5 DBs — demo breaks | 5 agents, 2 DBs + optional Redis; pre-seed demo |
| **Neo4j setup failure** | 🟡 Medium | Graph queries fail live | Docker local + Aura cloud; fallback screenshots |
| **LLM latency/hallucination** | 🟡 Medium | Slow demo or bad NBA | Graph-ground evidence; rule-based fallback for demo path |
| **Competing GPT wrappers** | 🟢 Low | Other teams look simpler | Your edge: "they summarize; we change decisions" |
| **Implementation time** | 🔴 Critical | Full stack is substantial | Work through Section 21 backlog by priority; cut UI polish before cutting E2E |

### 19.4 Does This Fit "Most Businesses"? — Yes

**Not because VFX is universal.** Because the **decision pattern** is universal:

> Signal → Context → Reasoning → Recommendation → Approval → Learning

Any organization with **dependencies** fits: software, manufacturing, staffing, customer success, construction, supply chain. VFX is chosen because dependencies are **visible and dramatic** — one rig change lighting up four departments is easier to demo than a database migration.

**Answer:** VFX is the demo. The product is **organizational decision intelligence for dependency-driven workflows**. That fits most complex B2B operations.

### 19.5 What Judges Should Remember One Week Later

Target identity:

> *"The team whose AI didn't just answer questions — it understood dependencies and recommended the next best action with evidence."*

**Not:** "The team that used LangGraph and Neo4j."

### 19.6 Realistic Prediction

| Build Quality | Story Quality | Likely Result |
|---------------|---------------|---------------|
| 8/10 | 6/10 | Strong finalist |
| 8/10 | 9/10 | **Winner contender** |
| 6/10 | 9/10 | May lose to simpler but clearer project |
| 10/10 | 5/10 | Engineers impressed; judges confused |

**The gap between good project and winning project is clarity and focus — not another agent or database.**

---

## 20. Presentation & Positioning Principles

*(Demo video and live presentation are handled separately by the team. This section defines messaging constraints the implementation must support.)*

### 20.1 Presentation Order (Non-Negotiable)

```
Problem → Demo → Business Value → Platform Generalization
                              ↓
              (Separate 5-min video: Architecture Deep-Dive)
```

**Never open with:** Neo4j, pgvector, Redis, LangGraph, event sourcing.

**Always open with:** Suresh's story — one change, three departments affected, delivery at risk, information scattered.

### 20.2 Sell Transformations, Not Features

| ❌ Don't Say | ✅ Say Instead |
|-------------|---------------|
| "We have Time Travel" | "When delivery slips, managers spend hours reconstructing what happened. Praxis does it in five seconds." |
| "We use a knowledge graph" | "One rig change affects three departments instantly." *(then show graph)* |
| "We have 5 agents" | "The system analyzes context, dependencies, and risk — then recommends actions." |
| "We replace Jira, HRMS, ERP" | "We connect existing systems, reason across them, and recommend the next best action." |
| "AI for VFX studios" | "Agentic decision intelligence for dependency-driven workflows — demonstrated on VFX." |

### 20.3 Implementation Must Support These Demo Moments

The codebase must enable these **without** the builder needing presentation scripts:

| Moment | What Must Work Live |
|--------|---------------------|
| **Impact visualization** | Click NBA → Cytoscape animates Rig → Animation → Lighting → Comp |
| **Evidence on every NBA** | ≥ 3 clickable evidence items; never empty |
| **Concrete actions** | NBAs are verbs: "Reassign", "Adjust", "Route", "Escalate" — not descriptions |
| **HITL approval** | Approve button → graph state updates → memory counter increments |
| **Time Travel** | Pre-seeded event chain; click timeline → see causal chain |
| **Platform slide** | Static adapter diagram in README/docs; no live switch required |

### 20.4 Architecture Deep-Dive Video (Separate Deliverable)

The 5-min architecture walkthrough is a **second video** for technical judges. Structure:

1. Problem & design goals (45 sec)
2. Four layers diagram (75 sec)
3. LangGraph planner flow (75 sec)
4. Graph + hybrid retrieval live query (45 sec)
5. Memory + event sourcing (45 sec)
6. Domain adapter extensibility (45 sec)

This is where tech stack names belong — not in the main demo.

### 20.5 README Messaging (Judge-Facing)

README opening paragraph must follow the same pattern:

1. Real problem (2 sentences)
2. What Praxis does (1 sentence)
3. How to run demo (setup)
4. Architecture (link to ARCHITECTURE.md)

---

## 21. Complete Implementation Backlog

> **Scheduling:** This is the full build scope — not a day-by-day plan. The team decides pacing. Work top-to-bottom within each phase; **Phase P0 must be complete before demo**. Phases P1 and P2 add polish and resilience.

### 21.1 Build Phases Overview

| Phase | Focus | Blocks Demo? |
|-------|-------|--------------|
| **P0 — Core MVP** | E2E workflow: QC → agents → NBA → HITL → memory | Yes — all required |
| **P1 — Demo Polish** | Graph animation, Time Travel, command center | No — but strongly recommended |
| **P2 — Production Readiness** | Deploy, tests, docs, fallback paths | No — but required for submission |

### 21.2 P0 — Core MVP (Must Build)

#### 21.2.1 Repository & Infrastructure

- [ ] Monorepo scaffold (`frontend/`, `backend/`, `adapters/`, `scripts/`, `docs/`)
- [ ] Root `README.md` (problem-first, setup instructions)
- [ ] `docker-compose.yml` — Postgres (pgvector), Neo4j, Redis
- [ ] `.env.example` with all required variables documented
- [ ] FastAPI app skeleton (`backend/main.py`, CORS, health check)
- [ ] Next.js 15 app skeleton (TypeScript, Tailwind, shadcn/ui)
- [ ] Shared environment config pattern (backend + frontend)

#### 21.2.2 Data Layer — PostgreSQL

- [ ] Enable pgvector extension
- [ ] Migration: `users` (or defer to Supabase Auth IDs)
- [ ] Migration: `projects`, `interactions`
- [ ] Migration: `nba_decisions` (recommendations, evidence, confidence, hitl_status)
- [ ] Migration: `events` (event sourcing for Time Travel)
- [ ] Migration: `memory_patterns` (issue embeddings, resolution, success/failure counts)
- [ ] SQLAlchemy / asyncpg models for all tables
- [ ] Embedding pipeline (`scripts/generate_embeddings.py`) — OpenAI embeddings for review notes, SOPs

#### 21.2.3 Data Layer — Neo4j

- [ ] Graph schema definition (`backend/graph/schema.cypher`)
- [ ] Neo4j client wrapper (`backend/graph/neo4j_client.py`)
- [ ] Seed script: **Project "Film X — Hero Sequence"**
  - [ ] 1 project, 1 client, 1 sequence
  - [ ] 5 shots (Shot 105 is hero demo shot)
  - [ ] Asset chain: Rig → Animation → Cloth Sim → Lighting → Comp
  - [ ] 14 department nodes with `PASSES_CACHE_TO` edges (schema present; demo highlights 4-node chain)
  - [ ] 3 artists (Artist A offline, Artist B online 40% capacity, Artist C backup)
  - [ ] 2 render nodes (Node A: power alert; Node B: healthy)
  - [ ] Tasks, deadlines, milestones linked to shots
  - [ ] 2–3 historical `memory_patterns` seeded (e.g. "cape clipping → collision tolerance")
- [ ] Impact query function: given asset/shot → return downstream subgraph
- [ ] Blast-radius subgraph export for Cytoscape (nodes + edges JSON)

#### 21.2.4 Data Layer — Redis (Optional)

- [ ] Session / planner state cache
- [ ] Pub/sub for NBA notifications (or skip — use polling)
- [ ] Fallback: in-process dict if Redis unavailable

#### 21.2.5 Event Sourcing

- [ ] Event emitter middleware — log graph state changes, HITL decisions, interactions
- [ ] Pre-seed 7+ events for Time Travel demo ("why did delivery slip?" chain)
- [ ] `GET /api/v1/time-travel/query` — reconstruct causal chain from events

#### 21.2.6 Agent System — LangGraph

- [ ] Workflow state schema (`backend/workflows/state.py`)
- [ ] LangGraph workflow definition (`backend/workflows/nba_workflow.py`)
- [ ] **Planner Agent** — intent classification, agent routing, synthesis
- [ ] **Context Agent** — parse interaction, hybrid retrieval (pgvector + keyword)
- [ ] **Dependency Agent** — Neo4j Cypher tools, impact analysis, blast radius
- [ ] **Risk Agent** — deadline pressure, artist availability, blocker detection
- [ ] **Recommendation Agent** — ranked NBAs + evidence tree + confidence breakdown
- [ ] Demo safety net: rule-based fallback if LLM fails (hardcoded Shot 105 scenario)
- [ ] Structured output schema (Pydantic) for NBA + evidence JSON

#### 21.2.7 MCP Tool Servers

- [ ] `graph-query-server` — expose Cypher query tools to agents
- [ ] `qc-webhook-server` — receive QC portal submissions (or inline FastAPI route)

#### 21.2.8 Backend API

- [ ] `POST /api/v1/interactions` — ingest QC note / transcript
- [ ] `GET /api/v1/nba` — list pending NBAs
- [ ] `GET /api/v1/nba/{id}` — NBA detail with evidence
- [ ] `POST /api/v1/nba/{id}/approve` — HITL approve → update graph + memory + emit event
- [ ] `POST /api/v1/nba/{id}/reject` — HITL reject → log + weaken memory pattern
- [ ] `POST /api/v1/nba/{id}/modify` — HITL modify with reason
- [ ] `GET /api/v1/graph/impact` — blast radius for entity
- [ ] `GET /api/v1/graph/subgraph` — visualization payload
- [ ] `GET /api/v1/projects` — project list with risk flags
- [ ] `GET /api/v1/time-travel/query` — causal chain
- [ ] `GET /api/v1/health` — health check
- [ ] OpenAPI / Swagger auto-docs

#### 21.2.9 Frontend — Core Screens

- [ ] **QC Portal** (`/qc`) — submit note, link to shot, trigger workflow
- [ ] **NBA Inbox** (`/nba`) — pending recommendations list
- [ ] **NBA Detail** (`/nba/[id]`) — action cards, evidence drawer, approve/reject/modify
- [ ] API client layer (`frontend/lib/api.ts`)
- [ ] Loading / error states for agent processing

#### 21.2.10 End-to-End Integration

- [ ] QC submit → backend → LangGraph → NBAs appear in inbox
- [ ] Every NBA has ≥ 3 evidence items with clickable refs
- [ ] HITL approve → Postgres log + Neo4j update + memory_patterns increment
- [ ] Backend integration test: `test_nba_workflow.py`

---

### 21.3 P1 — Demo Polish (Strongly Recommended)

#### 21.3.1 Graph Visualization

- [ ] Cytoscape.js graph explorer (`/graph`)
- [ ] Blast-radius animation on NBA click — Rig → Animation → Lighting → Comp lights up
- [ ] Highlight affected nodes in brand colors (indigo = selected, rose = blocked)
- [ ] Mini blast-radius preview on NBA detail page

#### 21.3.2 Command Center

- [ ] Home dashboard (`/`) — projects at risk, pending NBA count, KPI strip
- [ ] Project detail page (`/projects/[id]`) — shots, timeline, linked graph

#### 21.3.3 Time Travel

- [ ] Time Travel page (`/time-travel`)
- [ ] Horizontal event timeline (pre-seeded 7-event chain)
- [ ] Click event → show graph snapshot + description
- [ ] "Why did delivery slip?" pre-built query button

#### 21.3.4 Agent Activity UI

- [ ] Agent logs panel showing planner → context → dependency → risk → recommend flow
- [ ] (Optional) React Flow orchestration visualization

#### 21.3.5 UX Polish

- [ ] Dark theme (slate-950 studio aesthetic)
- [ ] Confidence meter component
- [ ] Evidence tree component (expandable, linked)
- [ ] Priority badges, action verb styling on NBA cards
- [ ] Toast notifications on HITL actions

---

### 21.4 P2 — Production Readiness (Submission Quality)

#### 21.4.1 Authentication

- [ ] Supabase Auth integration (or Clerk)
- [ ] Role-based route guards (supervisor vs artist — minimal for demo)

#### 21.4.2 Deployment

- [ ] Frontend → Vercel
- [ ] Backend → Railway (or Render)
- [ ] Neo4j → Aura free tier
- [ ] Postgres → Supabase
- [ ] Redis → Upstash (or skip)
- [ ] Environment variables documented for cloud deploy

#### 21.4.3 Seed & Reset Scripts

- [ ] `scripts/seed_all.py` — one command to reset entire demo
- [ ] `scripts/seed_neo4j.py`
- [ ] `scripts/seed_postgres.py`
- [ ] Demo reproducible from clean state in < 5 min

#### 21.4.4 Testing

- [ ] `test_dependency_agent.py` — impact query returns correct nodes
- [ ] `test_nba_workflow.py` — E2E interaction → NBA
- [ ] `test_evidence_builder.py` — every NBA has ≥ 3 evidence items
- [ ] (Optional) Playwright E2E: QC submit → approve flow

#### 21.4.5 Documentation

- [ ] `README.md` — problem-first, quickstart, demo walkthrough link
- [ ] `docs/ARCHITECTURE.md` — four layers, agent flow, data model (for technical video)
- [ ] `docs/API.md` — endpoint reference
- [ ] Adapter schema files: `adapters/vfx/schema.yaml`, `adapters/vfx/seed_data.json`
- [ ] Optional: `adapters/saas-sales/schema.yaml` (reusability proof, no UI)

#### 21.4.6 CI

- [ ] GitHub Actions — lint + pytest on push
- [ ] `.gitignore` — `.env`, `node_modules`, `__pycache__`

---

### 21.5 Domain Adapter Files (Reusability Proof)

- [ ] `adapters/vfx/schema.yaml` — node labels, edge types, properties
- [ ] `adapters/vfx/rules.yaml` — business rules (deadline thresholds, severity mapping)
- [ ] `adapters/vfx/seed_data.json` — Film X demo data
- [ ] `adapters/saas-sales/schema.yaml` — account, deal, contact entities (reference only)
- [ ] Platform core has **zero** hardcoded VFX strings in planner logic — all domain terms from adapter config

---

### 21.6 Implementation Priority Order (If Cutting Scope)

If time runs short, cut in this order (last = cut first):

| Priority | Keep | Cut First |
|----------|------|-----------|
| 1 | E2E: QC → NBA → HITL approve | — |
| 2 | Evidence tree (≥ 3 items per NBA) | — |
| 3 | Cytoscape blast-radius animation | — |
| 4 | Time Travel (pre-seeded events) | — |
| 5 | Command center dashboard | Minimal version OK |
| 6 | Agent logs panel | — |
| 7 | Supabase Auth | Skip — open routes for demo |
| 8 | Redis | Skip — in-process state |
| 9 | WebSocket | Skip — polling |
| 10 | React Flow | Skip — logs panel only |
| 11 | Playwright E2E | Skip |
| 12 | SaaS adapter schema file | Skip |

---

### 21.7 Definition of Done (Hackathon MVP)

| Criteria | Done When |
|----------|-----------|
| E2E workflow | QC note → NBA → HITL approve works live |
| Explainability | Every NBA has ≥ 3 evidence items with links |
| Graph | Impact query returns correct downstream nodes |
| Memory | Approved NBA updates `memory_patterns` table |
| Time Travel | Shows ≥ 5 event causal chain |
| Deploy | Public URL accessible for judges (or reliable local Docker) |
| Docs | README setup in < 15 min; ARCHITECTURE.md complete |
| Demo-ready | `scripts/seed_all.py` resets scenario reproducibly |

---

### 21.8 Team Roles (Reference)

| Role | Owns |
|------|------|
| **Agent/Backend Lead** | Sections 21.2.5–21.2.8, LangGraph, Neo4j, memory |
| **Frontend Lead** | Sections 21.2.9, 21.3 |
| **Full-stack / Integration** | Seed scripts, deployment, tests, docs |

*(Presentation/video handled separately by team.)*

---

## 22. Evaluation Methodology

### 22.1 How We Prove Business Value

**Simulated A/B Comparison** (present in demo video + README):

| Task | Manual Coordinator | Praxis AI |
|------|-------------------|-----------|
| Identify all shots affected by rig change | ~45 min (manual tracker) | < 5 sec (graph query) |
| Find similar past resolution for QC note | ~20 min (ask senior artist) | < 3 sec (pgvector) |
| Decide artist reassignment | ~15 min (check Slack, tracker) | < 10 sec (Risk Agent) |
| Explain why delivery slipped | ~2 hours (post-mortem meeting) | < 5 sec (Time Travel) |

### 22.2 Platform Quality Metrics

| Metric | Measurement Method | Target |
|--------|-------------------|--------|
| Agent orchestration latency | API telemetry | < 30s total |
| Graph query accuracy | Unit tests vs known seed | 100% |
| Evidence completeness | % NBAs with ≥ 3 evidence sources | 100% |
| HITL approval rate (demo) | Seed scenario pre-tested | ≥ 80% "approve without modify" |

### 22.3 Business Reasoning Quality Rubric (Self-Assessment)

| Score | Criteria |
|-------|----------|
| 5/5 | NBA is actionable, ranked correctly, evidence supports confidence, human would agree |
| 4/5 | NBA is good but missing one evidence source or minor ranking issue |
| 3/5 | NBA is reasonable but generic |
| 2/5 | NBA ignores graph context |
| 1/5 | NBA is LLM hallucination without evidence |

**Target:** All demo scenario NBAs score ≥ 4/5.

---

## 23. Winning Strategy Matrix

### 23.1 Score Optimization Map

| Judge Priority (70% Platform) | Our Edge |
|-------------------------------|----------|
| Agentic architecture | LangGraph with dynamic planner routing |
| Reusability | Domain Adapter pattern + live domain switch |
| Memory design | 3-tier + learning loop + event sourcing |
| UX | Evidence-first HITL, dark studio-grade UI |
| Innovation | Time Travel causal replay |

| Judge Priority (30% Business) | Our Edge |
|-------------------------------|----------|
| Domain depth | Real 14-dept VFX pipeline from uncle's studio |
| Business reasoning | Multi-objective NBA (deadline + cost + capacity) |
| NBA quality | Pre-tested seed scenario with realistic outputs |
| Measurable outcomes | A/B timing comparison table |

### 23.2 Six Principles (Winning Formula)

1. **One polished workflow** — Shot 105 QC → NBA → HITL → memory
2. **Real story** — Uncle's studio; not invented
3. **Decisions, not chat** — Every NBA is an action verb
4. **Evidence always** — Graph path + past case + status; never "because GPT"
5. **VFX = reference implementation** — Platform = decision intelligence layer
6. **Connect, don't replace** — Sits on top of existing trackers/chats/folders

### 23.3 Demo "Wow Moments" Checklist (Implementation Must Deliver)

- [ ] Graph blast radius animates when NBA clicked
- [ ] Evidence links open real source artifacts (QC note, graph path, past case)
- [ ] Time Travel reconstructs delivery slip causal chain in one click
- [ ] NBAs are action verbs, not descriptions
- [ ] HITL approve → visible state change in UI + memory update

---

## 24. Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Neo4j Aura setup fails | High | Local Docker fallback + pre-recorded graph queries |
| LLM latency / rate limits | Medium | Cache common queries; fallback rule-based NBAs |
| Scope creep (uncle's full vision) | High | Section 4.3 strict MVP; HR/IT/finance → Section 25 only |
| Judges think "AI ERP" | High | Remove admin modules from UI; intelligence layer positioning |
| Presentation weak | High | Problem-first principles in Section 20; team handles video |
| Agent orchestration bugs | High | Pre-seed demo scenario; hardcode fallback path |
| Graph viz performance | Medium | Limit to subgraph (50 nodes max) in demo |
| Team unfamiliar with LangGraph | Medium | Spike early; simplify to 4 agents if needed |
| Demo video quality | Medium | Handled separately by team |
| Deployment issues | Medium | Deploy early; keep local Docker backup |

---

## 25. Future Roadmap & Generalization

### 25.1 Phase 2 (Post-Hackathon)

- Real Houdini/Katana MCP integration
- Full cache invalidation automation
- HR module with resume parsing
- IT telemetry with GPU monitoring
- Aadhar auth integration (India-specific)

### 25.2 Phase 3 — Domain Expansion

| Domain | Adapter Name | Key Entities |
|--------|-------------|--------------|
| SaaS Sales | `saas-sales-adapter` | Account, Deal, Contact, Ticket |
| Staffing | `staffing-adapter` | Candidate, Client, Role, Placement |
| Customer Success | `cs-adapter` | Account, Usage, QBR, Renewal |
| Energy/Ops | `energy-adapter` | Asset, Sensor, Maintenance, Incident |

### 25.3 Phase 4 — Enterprise

- Samyama Graph migration (unified graph+vector)
- Multi-tenant isolation
- SSO / SAML
- On-prem deployment option
- Graph-grounded optimization (Jaya/Rao algorithms)

### 25.4 Uncle's Full Vision Mapping

| Uncle's Requirement | MVP | Phase 2 | Phase 3 |
|--------------------|-----|---------|---------|
| Concept → 3D pipeline | Schema only | Partial | Full DCC integration |
| 14-dept cache flow | Graph model | Invalidation logic | Automated |
| QC portal | ✅ Build | Enhanced | Client-facing |
| HR / Aadhar | Mock | Build | Production |
| IT / GPU / A/C | Mock metrics | IoT integration | Full |
| CEO financial view | Basic dashboard | ERP integration | Full |
| Marketing analytics | Roadmap | Phase 3 | Full |
| AI in Houdini/Katana | MCP stub | Phase 2 | Full |

---

## 26. Repository Structure

```
praxis-ai/
├── README.md                    # Judge-facing setup guide
├── docker-compose.yml           # Local dev stack
├── .env.example
│
├── docs/
│   ├── HACKATHON_MASTER_PLAN.md # This document
│   ├── ARCHITECTURE.md          # Technical deep-dive for judges
│   └── API.md                   # OpenAPI reference
│
├── frontend/                    # Next.js app
│   ├── app/
│   │   ├── page.tsx             # Command center
│   │   ├── nba/
│   │   ├── graph/
│   │   ├── time-travel/
│   │   └── qc/
│   ├── components/
│   │   ├── nba-card.tsx
│   │   ├── evidence-tree.tsx
│   │   ├── graph-explorer.tsx
│   │   └── agent-flow.tsx       # React Flow
│   └── lib/
│
├── backend/                     # FastAPI app
│   ├── main.py
│   ├── agents/
│   │   ├── planner.py
│   │   ├── context.py           # merged meeting + knowledge
│   │   ├── dependency.py
│   │   ├── risk.py
│   │   └── recommendation.py    # includes evidence tree output
│   ├── graph/
│   │   ├── neo4j_client.py
│   │   └── schema.cypher
│   ├── memory/
│   │   ├── short_term.py        # Redis
│   │   ├── long_term.py         # Postgres
│   │   └── semantic.py          # pgvector
│   ├── mcp/
│   │   ├── graph_server.py
│   │   └── pipeline_mock.py
│   ├── models/
│   ├── routes/
│   └── workflows/
│       └── nba_workflow.py      # LangGraph definition
│
├── adapters/
│   ├── vfx/
│   │   ├── schema.yaml
│   │   ├── rules.yaml
│   │   └── seed_data.json
│   └── saas-sales/
│       ├── schema.yaml
│       └── seed_data.json
│
├── scripts/
│   ├── seed_neo4j.py
│   ├── seed_postgres.py
│   └── generate_embeddings.py
│
└── tests/
    ├── test_dependency_agent.py
    ├── test_nba_workflow.py
    └── test_evidence_builder.py
```

---

## 27. Appendix

### 27.1 Glossary

| Term | Definition |
|------|------------|
| **NBA** | Next Best Action — ranked recommendation with evidence |
| **HITL** | Human-in-the-Loop — human approval before execution |
| **GraphRAG** | Retrieval augmented by knowledge graph traversal |
| **MCP** | Model Context Protocol — standardized AI tool interface |
| **DCC** | Digital Content Creation (Houdini, Katana, Maya, etc.) |
| **QC** | Quality Control — review of rendered output |
| **Cache** | Exported data file passed between pipeline departments |
| **Blast Radius** | All downstream entities affected by a change |

### 27.2 Reference Documents

| Document | Relevance |
|----------|-----------|
| `Hackathon Project 2- Intelligent Next Best Action Platform.pdf` | Official requirements, evaluation criteria |
| `Samyama_Graph_Strategic_Writeup_Nature_Guru_Creations...pdf` | Graph schema inspiration, NGC use cases |
| `AI-Powered Creative Workflow Platform.pdf` | Full SRS, agent roster, MCP/A2A architecture |

### 27.3 Uncle's Requirements → Feature Traceability

| Uncle Message | Feature ID | Section |
|---------------|-----------|---------|
| Concept development with versions, notes, QC | ING-01, VFX-04 | 8.1, 8.8 |
| Concept to 3D / Gaussian splat | VFX-01 | 8.8 |
| 14 departments | Section 6.2, Graph Schema | 6, 11 |
| Dept-to-dept cache flow + auto update | VFX-03, Dependency Agent | 8.8, 10 |
| Job assignment, deadlines, feedback | NBA-01, ANA-01 | 8.4, 8.3 |
| QC pipeline online | ING-03, QC Portal | 8.1, 18 |
| HR resumes, hiring | ADM-02 | 8.9 |
| IT, GPU, Aadhar, access control | ADM-03 | 8.9 |
| CEO projects, costing, financial health | ADM-01 | 8.9 |
| AI in Houdini/Katana | MCP servers | 10.5 |
| Salaries, attendance, employee QC | ADM-02 | 8.9 |
| SW/HW subscriptions | ADM-03 | 8.9 |
| Social media, marketing | ADM-04 | 8.9 |
| Company-wide unified view | Enterprise Knowledge Graph | 11 |

### 27.4 Sample API Endpoints

```
POST   /api/v1/interactions          # Ingest QC note, transcript, email
GET    /api/v1/nba                   # List pending NBAs
GET    /api/v1/nba/{id}              # NBA detail with evidence
POST   /api/v1/nba/{id}/approve      # HITL approve
POST   /api/v1/nba/{id}/reject       # HITL reject
GET    /api/v1/graph/impact          # Blast radius query
GET    /api/v1/graph/subgraph        # Subgraph for visualization
GET    /api/v1/time-travel/query     # Causal chain reconstruction
GET    /api/v1/projects              # Project list with risk scores
WS     /api/v1/ws/nba                # Real-time NBA notifications
```

### 27.5 Product Naming Options

| Name | Tagline |
|------|---------|
| **Praxis AI** (recommended) | "Connected decisions, explained." |
| Nexus | "Your enterprise nervous system" |
| Cascade | "See what breaks before it breaks" |
| Synapse | "Intelligence that flows" |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-28 | Hackathon Team | Initial master plan |
| 1.1 | 2026-06-28 | Hackathon Team | Reduced scope; viability assessment; presentation principles |
| 1.2 | 2026-06-28 | Hackathon Team | Replaced day-by-day sprint with full implementation backlog (Section 21) |

---

**Next Step:** Team confirms build start → implement full backlog in Section 21 (P0 → P1 → P2). Presentation handled separately by team.

