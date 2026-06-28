"""Load domain seed data from adapters into PostgreSQL/SQLite."""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.data.studio_universe import generate_relational_seed
from backend.db.models import Event, Interaction, MemoryPattern, NBADecision, Project
from backend.platform.adapter import get_adapter, reload_adapters


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


async def _seed_vfx(session: AsyncSession) -> dict:
    data = generate_relational_seed()
    for p in data["projects"]:
        session.add(Project(
            id=p["id"],
            domain_id="vfx",
            name=p["name"],
            client_name=p["client_name"],
            status=p["status"],
            deadline=p["deadline"],
            risk_level=p["risk_level"],
            created_at=p["created_at"],
        ))

    for mp in data["memory_patterns"]:
        session.add(MemoryPattern(
            id=mp["id"],
            domain_id="vfx",
            issue_type=mp["issue_type"],
            issue_text=mp["issue_text"],
            resolution=mp["resolution"],
            success_count=mp["success_count"],
            failure_count=mp["failure_count"],
            last_used=mp["last_used"],
        ))

    for i in data["interactions"]:
        session.add(Interaction(
            id=i["id"],
            domain_id="vfx",
            project_id=i["project_id"],
            subject_id=i["shot_id"],
            shot_id=i["shot_id"],
            source=i["source"],
            text=i["text"],
            intent=i["intent"],
            created_at=i["created_at"],
        ))

    for n in data["nbas"]:
        session.add(NBADecision(
            id=n["id"],
            interaction_id=n["interaction_id"],
            project_id=n["project_id"],
            recommendations=n["recommendations"],
            evidence=n["evidence"],
            confidence=n["confidence"],
            hitl_status=n["hitl_status"],
            hitl_reason=n.get("hitl_reason"),
            outcome=n.get("outcome"),
            blast_radius=n.get("blast_radius"),
            agent_logs=n.get("agent_logs"),
            created_at=n["created_at"],
            resolved_at=n.get("resolved_at"),
        ))

    for e in data["events"]:
        session.add(Event(
            id=e["id"],
            event_type=e["event_type"],
            entity_type=e["entity_type"],
            entity_id=e["entity_id"],
            caused_by=e.get("caused_by"),
            actor=e["actor"],
            summary=e["summary"],
            payload=e["payload"],
            timestamp=e["timestamp"],
        ))
    return data["stats"]


async def _seed_saas(session: AsyncSession) -> dict:
    reload_adapters()
    adapter = get_adapter("saas_sales")
    seed = adapter.seed_data
    now = _utcnow()

    for p in seed.get("projects", []):
        session.add(Project(
            id=p["id"],
            domain_id="saas_sales",
            name=p["name"],
            client_name=p.get("client_name", p["name"]),
            status=p.get("status", "active"),
            deadline=p.get("deadline"),
            risk_level=p.get("risk_level", "low"),
            created_at=now,
        ))

    for mp in seed.get("memory_patterns", []):
        session.add(MemoryPattern(
            id=str(uuid.uuid4()),
            domain_id="saas_sales",
            issue_type=mp["issue_type"],
            issue_text=mp["issue_text"],
            resolution=mp["resolution"],
            success_count=mp.get("success_count", 0),
            failure_count=mp.get("failure_count", 0),
            last_used=now,
        ))

    for i, evt in enumerate(seed.get("renewal_slip_chain", [])):
        session.add(Event(
            id=str(uuid.uuid4()),
            event_type=evt["event_type"],
            entity_type="Account",
            entity_id=evt.get("payload", {}).get("project_id", "account_acme"),
            actor=evt.get("actor", "system"),
            summary=evt["summary"],
            payload=evt.get("payload", {}),
            timestamp=now,
        ))

    return seed.get("stats", {"accounts": len(seed.get("projects", []))})


async def seed_database(session: AsyncSession, force: bool = False) -> dict:
    existing = await session.execute(select(Project).limit(1))
    if existing.scalar_one_or_none() and not force:
        return {"skipped": True}

    if force:
        await session.execute(delete(Event))
        await session.execute(delete(NBADecision))
        await session.execute(delete(Interaction))
        await session.execute(delete(MemoryPattern))
        await session.execute(delete(Project))
        await session.flush()

    vfx_stats = await _seed_vfx(session)
    saas_stats = await _seed_saas(session)
    await session.commit()
    return {"skipped": False, "vfx": vfx_stats, "saas": saas_stats}


def export_seed_json(output_path: Path | None = None) -> Path:
    data = generate_relational_seed()

    def serialize(obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        raise TypeError(type(obj))

    out = output_path or Path(__file__).resolve().parents[2] / "adapters" / "vfx" / "seed_data.json"
    out.parent.mkdir(parents=True, exist_ok=True)

    export = {
        "studio_name": data["studio_name"],
        "stats": data["stats"],
        "projects": data["projects"],
        "memory_patterns": [
            {k: v for k, v in mp.items() if k != "id"} for mp in data["memory_patterns"]
        ],
        "graph": data["graph"],
    }

    with open(out, "w", encoding="utf-8") as f:
        json.dump(export, f, indent=2, default=serialize)

    return out
