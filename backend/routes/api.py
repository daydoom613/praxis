from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config import settings
from backend.db.models import Event, Interaction, MemoryPattern, NBADecision, Project
from backend.db.session import get_session
from backend.graph.neo4j_client import graph_client
from backend.platform.adapter import get_adapter, list_domains, reload_adapters
from backend.platform.tools import tool_registry
from backend.schemas import DomainConfigOut, HITLAction, InteractionCreate, InteractionOut, NBAOut, ProjectOut
from backend.services.nba_service import approve_nba, create_interaction, reject_nba

router = APIRouter(prefix="/api/v1")


def _resolve_domain(domain_id: str | None = None) -> str:
    return domain_id or settings.praxis_domain


@router.get("/health")
async def health():
    reload_adapters()
    return {
        "status": "ok",
        "service": "praxis-ai",
        "domains": list_domains(),
        "tools": tool_registry.list_tools(),
    }


@router.get("/domains")
async def domains():
    return list_domains()


@router.get("/domain/config", response_model=DomainConfigOut)
async def domain_config(domain_id: str | None = Query(None)):
    adapter = get_adapter(_resolve_domain(domain_id))
    return DomainConfigOut(
        id=adapter.domain_id,
        name=adapter.name,
        primary_entity=adapter.primary_entity,
        ui=adapter.ui,
        demo_interaction=adapter.demo_interaction(),
        tools=tool_registry.list_tools(),
        knowledge_sources=list(adapter.knowledge_sources.keys()),
    )


@router.get("/stats")
async def studio_stats(
    domain_id: str | None = Query(None),
    session: AsyncSession = Depends(get_session),
):
    domain = _resolve_domain(domain_id)
    adapter = get_adapter(domain)
    project_count = await session.scalar(
        select(func.count()).select_from(Project).where(Project.domain_id == domain)
    )
    interaction_count = await session.scalar(
        select(func.count()).select_from(Interaction).where(Interaction.domain_id == domain)
    )
    nba_count = await session.scalar(select(func.count()).select_from(NBADecision))
    pending = await session.scalar(
        select(func.count()).select_from(NBADecision).where(NBADecision.hitl_status == "pending")
    )
    approved = await session.scalar(
        select(func.count()).select_from(NBADecision).where(NBADecision.hitl_status == "approved")
    )
    event_count = await session.scalar(select(func.count()).select_from(Event))
    pattern_count = await session.scalar(
        select(func.count()).select_from(MemoryPattern).where(MemoryPattern.domain_id == domain)
    )
    graph = await graph_client.get_full_graph(domain)
    org = adapter.seed_data.get("organization_name") or adapter.seed_data.get("studio_name") or adapter.name
    return {
        "domain_id": domain,
        "organization": org,
        "studio": org,
        "period": "Last 12 months",
        "projects": project_count,
        "interactions": interaction_count,
        "nbas": nba_count,
        "pending_nbas": pending,
        "approved_nbas": approved,
        "events": event_count,
        "memory_patterns": pattern_count,
        "graph_nodes": len(graph.get("nodes", [])),
        "graph_edges": len(graph.get("edges", [])),
        "tools": tool_registry.list_tools(),
        "knowledge_sources": list(adapter.knowledge_sources.keys()),
    }


@router.get("/interactions")
async def list_interactions(
    limit: int = 50,
    project_id: str | None = None,
    domain_id: str | None = Query(None),
    session: AsyncSession = Depends(get_session),
):
    domain = _resolve_domain(domain_id)
    q = (
        select(Interaction)
        .where(Interaction.domain_id == domain)
        .order_by(Interaction.created_at.desc())
        .limit(limit)
    )
    if project_id:
        q = q.where(Interaction.project_id == project_id)
    result = await session.execute(q)
    rows = result.scalars().all()
    return [
        {
            "id": r.id,
            "domain_id": r.domain_id,
            "project_id": r.project_id,
            "subject_id": r.subject_id or r.shot_id,
            "shot_id": r.shot_id,
            "source": r.source,
            "text": r.text[:160],
            "intent": r.intent,
            "created_at": r.created_at.isoformat(),
        }
        for r in rows
    ]


@router.get("/projects", response_model=list[ProjectOut])
async def list_projects(
    domain_id: str | None = Query(None),
    session: AsyncSession = Depends(get_session),
):
    domain = _resolve_domain(domain_id)
    result = await session.execute(select(Project).where(Project.domain_id == domain))
    return result.scalars().all()


@router.post("/interactions", response_model=InteractionOut)
async def post_interaction(data: InteractionCreate, session: AsyncSession = Depends(get_session)):
    interaction, nba = await create_interaction(session, data)
    return InteractionOut(
        id=interaction.id,
        domain_id=interaction.domain_id,
        subject_id=interaction.subject_id,
        shot_id=interaction.shot_id,
        text=interaction.text,
        intent=interaction.intent,
        nba_id=nba.id,
    )


@router.get("/nba", response_model=list[NBAOut])
async def list_nbas(
    domain_id: str | None = Query(None),
    session: AsyncSession = Depends(get_session),
):
    domain = _resolve_domain(domain_id)
    id_result = await session.execute(select(Interaction.id).where(Interaction.domain_id == domain))
    interaction_ids = [row[0] for row in id_result.all()]
    if not interaction_ids:
        return []
    result = await session.execute(
        select(NBADecision)
        .where(NBADecision.interaction_id.in_(interaction_ids))
        .order_by(NBADecision.created_at.desc())
    )
    nbas = result.scalars().all()
    return [
        NBAOut(
            id=n.id,
            interaction_id=n.interaction_id,
            project_id=n.project_id,
            domain_id=domain,
            recommendations=n.recommendations,
            evidence=n.evidence,
            confidence=n.confidence,
            hitl_status=n.hitl_status,
            blast_radius=n.blast_radius,
            agent_logs=n.agent_logs,
            created_at=n.created_at.isoformat(),
        )
        for n in nbas
    ]


@router.get("/nba/{nba_id}", response_model=NBAOut)
async def get_nba(nba_id: str, session: AsyncSession = Depends(get_session)):
    nba = await session.get(NBADecision, nba_id)
    if not nba:
        raise HTTPException(404, "NBA not found")
    domain = "vfx"
    if nba.interaction_id:
        interaction = await session.get(Interaction, nba.interaction_id)
        if interaction:
            domain = interaction.domain_id
    return NBAOut(
        id=nba.id,
        interaction_id=nba.interaction_id,
        project_id=nba.project_id,
        domain_id=domain,
        recommendations=nba.recommendations,
        evidence=nba.evidence,
        confidence=nba.confidence,
        hitl_status=nba.hitl_status,
        blast_radius=nba.blast_radius,
        agent_logs=nba.agent_logs,
        created_at=nba.created_at.isoformat(),
    )


@router.post("/nba/{nba_id}/approve", response_model=NBAOut)
async def approve(nba_id: str, body: HITLAction = HITLAction(), session: AsyncSession = Depends(get_session)):
    nba = await approve_nba(session, nba_id, body.reason)
    if not nba:
        raise HTTPException(404, "NBA not found")
    return await get_nba(nba_id, session)


@router.post("/nba/{nba_id}/reject", response_model=NBAOut)
async def reject(nba_id: str, body: HITLAction = HITLAction(), session: AsyncSession = Depends(get_session)):
    nba = await reject_nba(session, nba_id, body.reason)
    if not nba:
        raise HTTPException(404, "NBA not found")
    return await get_nba(nba_id, session)


@router.get("/graph/impact")
async def graph_impact(
    subject_id: str = Query("105"),
    shot_id: str | None = Query(None),
    domain_id: str | None = Query(None),
):
    domain = _resolve_domain(domain_id)
    entity = shot_id or subject_id
    return await graph_client.get_entity_impact(domain, entity)


@router.get("/graph/subgraph")
async def graph_subgraph(
    entity_id: str = Query("shot_105"),
    domain_id: str | None = Query(None),
):
    domain = _resolve_domain(domain_id)
    adapter = get_adapter(domain)
    return await graph_client.get_blast_radius_subgraph(domain, adapter.normalize_entity_id(entity_id))


@router.get("/graph/full")
async def graph_full(domain_id: str | None = Query(None)):
    domain = _resolve_domain(domain_id)
    return await graph_client.get_full_graph(domain)


@router.get("/time-travel/query")
async def time_travel_query(
    q: str = "delivery_slip",
    project_id: str | None = None,
    domain_id: str | None = Query(None),
    session: AsyncSession = Depends(get_session),
):
    domain = _resolve_domain(domain_id)
    adapter = get_adapter(domain)
    tt = adapter.causal_chain_config()
    chain_types = set(tt.get("event_types", []))
    default_project = project_id or tt.get("project_id")
    title = tt.get("title", "Root cause analysis")

    result = await session.execute(select(Event).order_by(Event.timestamp.asc()))
    events = result.scalars().all()

    if q in (tt.get("query_key", "delivery_slip"), "delivery_slip", "renewal_slip"):
        chain = [
            e for e in events
            if e.event_type in chain_types
            and (not default_project or (e.payload or {}).get("project_id") == default_project)
        ]
    else:
        chain = [
            e for e in events
            if e.event_type not in ("interaction_received", "nba_generated")
            and (not default_project or (e.payload or {}).get("project_id") == default_project)
        ][-30:]

    return {
        "query": q,
        "domain_id": domain,
        "project_id": default_project,
        "title": title,
        "events": [
            {
                "id": e.id,
                "event_type": e.event_type,
                "entity_type": e.entity_type,
                "entity_id": e.entity_id,
                "caused_by": e.caused_by,
                "summary": e.summary,
                "payload": e.payload,
                "timestamp": e.timestamp.isoformat(),
                "actor": e.actor,
            }
            for e in chain
        ],
        "root_cause": chain[0].summary if chain else None,
        "final_impact": chain[-1].summary if chain else None,
    }


@router.get("/memory/patterns")
async def memory_patterns(
    domain_id: str | None = Query(None),
    session: AsyncSession = Depends(get_session),
):
    domain = _resolve_domain(domain_id)
    result = await session.execute(
        select(MemoryPattern).where(MemoryPattern.domain_id == domain)
    )
    patterns = result.scalars().all()
    return [
        {
            "id": p.id,
            "domain_id": p.domain_id,
            "issue_type": p.issue_type,
            "issue_text": p.issue_text,
            "resolution": p.resolution,
            "success_count": p.success_count,
            "failure_count": p.failure_count,
        }
        for p in patterns
    ]


@router.get("/tools")
async def list_tools():
    return {"tools": tool_registry.list_tools()}
