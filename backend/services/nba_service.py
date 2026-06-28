from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from backend.db.models import Event, Interaction, NBADecision
from backend.platform.adapter import get_adapter
from backend.platform.memory_service import update_memory_on_hitl
from backend.schemas import InteractionCreate
from backend.services.seed_service import seed_database
from backend.workflows.nba_workflow import run_planner

__all__ = ["seed_database", "create_interaction", "approve_nba", "reject_nba"]


async def create_interaction(session: AsyncSession, data: InteractionCreate) -> tuple[Interaction, NBADecision]:
    domain = get_adapter(data.domain_id)
    subject_id = data.resolved_subject_id()
    project_id = data.resolved_project_id(domain)

    interaction = Interaction(
        domain_id=domain.domain_id,
        project_id=project_id,
        subject_id=subject_id,
        shot_id=subject_id if domain.domain_id == "vfx" else None,
        source=data.source or domain.demo_interaction().get("source", "interaction_portal"),
        text=data.text,
    )
    session.add(interaction)
    await session.flush()

    result = await run_planner(domain.domain_id, data.text, subject_id, project_id, session)
    interaction.intent = result.intent

    nba = NBADecision(
        interaction_id=interaction.id,
        project_id=project_id,
        recommendations=[r.model_dump() for r in result.recommendations],
        evidence={
            "breakdown": result.confidence_breakdown.model_dump(),
            "items": [e.model_dump() for r in result.recommendations for e in r.evidence],
            "knowledge_sources": list(
                {e.type for r in result.recommendations for e in r.evidence}
            ),
        },
        confidence=result.overall_confidence,
        hitl_status="pending",
        blast_radius=result.blast_radius,
        agent_logs=result.agent_logs,
    )
    session.add(nba)

    entity_label = domain.primary_entity.get("label", "Entity")
    session.add(Event(
        event_type="interaction_received",
        entity_type="Interaction",
        entity_id=interaction.id,
        summary=f"Customer interaction received for {entity_label} {subject_id}",
        payload={
            "text": data.text[:200],
            "subject_id": subject_id,
            "project_id": project_id,
            "domain_id": domain.domain_id,
        },
        actor="customer",
    ))
    session.add(Event(
        event_type="nba_generated",
        entity_type="NBADecision",
        entity_id=nba.id,
        summary=f"Generated {len(result.recommendations)} next best action(s)",
        payload={"confidence": result.overall_confidence, "project_id": project_id, "domain_id": domain.domain_id},
        actor="planner",
    ))

    await session.commit()
    await session.refresh(interaction)
    await session.refresh(nba)
    return interaction, nba


async def approve_nba(session: AsyncSession, nba_id: str, reason: str | None = None) -> NBADecision | None:
    nba = await session.get(NBADecision, nba_id)
    if not nba:
        return None
    nba.hitl_status = "approved"
    nba.hitl_reason = reason
    nba.resolved_at = datetime.now(timezone.utc)
    nba.outcome = {"status": "approved", "approved_actions": len(nba.recommendations)}

    interaction = await session.get(Interaction, nba.interaction_id) if nba.interaction_id else None
    domain_id = interaction.domain_id if interaction else "vfx"
    intent = interaction.intent if interaction else "general_feedback"
    await update_memory_on_hitl(session, domain_id, intent or "general_feedback", approved=True)

    session.add(Event(
        event_type="nba_approved",
        entity_type="NBADecision",
        entity_id=nba_id,
        summary="Human reviewer approved next best actions",
        payload={"reason": reason, "project_id": nba.project_id},
        actor="reviewer",
    ))
    await session.commit()
    await session.refresh(nba)
    return nba


async def reject_nba(session: AsyncSession, nba_id: str, reason: str | None = None) -> NBADecision | None:
    nba = await session.get(NBADecision, nba_id)
    if not nba:
        return None
    nba.hitl_status = "rejected"
    nba.hitl_reason = reason
    nba.resolved_at = datetime.now(timezone.utc)

    interaction = await session.get(Interaction, nba.interaction_id) if nba.interaction_id else None
    domain_id = interaction.domain_id if interaction else "vfx"
    intent = interaction.intent if interaction else "general_feedback"
    await update_memory_on_hitl(session, domain_id, intent or "general_feedback", approved=False)

    session.add(Event(
        event_type="nba_rejected",
        entity_type="NBADecision",
        entity_id=nba_id,
        summary="Human reviewer rejected recommendations",
        payload={"reason": reason, "project_id": nba.project_id},
        actor="reviewer",
    ))
    await session.commit()
    await session.refresh(nba)
    return nba
