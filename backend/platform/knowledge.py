from __future__ import annotations

import re
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.db.models import MemoryPattern
from backend.platform.adapter import DomainAdapter
from backend.platform.tools import ToolContext


class SessionMemory:
    """In-process shared session memory (Redis-compatible interface for demo)."""

    _store: dict[str, dict[str, Any]] = {}

    @classmethod
    def get(cls, domain_id: str, key: str) -> Any:
        return cls._store.get(domain_id, {}).get(key)

    @classmethod
    def set(cls, domain_id: str, key: str, value: Any) -> None:
        cls._store.setdefault(domain_id, {})[key] = value

    @classmethod
    def append(cls, domain_id: str, key: str, value: Any) -> None:
        bucket = cls._store.setdefault(domain_id, {}).setdefault(key, [])
        if isinstance(bucket, list):
            bucket.append(value)


async def query_memory_patterns(
    session: AsyncSession | None,
    domain: DomainAdapter,
    text: str,
    limit: int = 5,
) -> list[dict[str, Any]]:
    patterns: list[dict[str, Any]] = []
    if session:
        result = await session.execute(
            select(MemoryPattern).where(MemoryPattern.domain_id == domain.domain_id)
        )
        for row in result.scalars().all():
            patterns.append({
                "id": row.id,
                "issue_type": row.issue_type,
                "issue_text": row.issue_text,
                "resolution": row.resolution,
                "success_count": row.success_count,
                "failure_count": row.failure_count,
                "success_rate": row.success_count / max(row.success_count + row.failure_count, 1),
            })

    if not patterns:
        for p in domain.seed_data.get("memory_patterns", []):
            sc = p.get("success_count", 1)
            fc = p.get("failure_count", 0)
            patterns.append({
                **p,
                "success_rate": sc / max(sc + fc, 1),
            })

    lower = text.lower()
    scored: list[dict] = []
    for pattern in patterns:
        keywords = pattern.get("issue_text", "").split()
        matches = sum(1 for kw in keywords if len(kw) > 3 and kw.lower() in lower)
        if matches > 0:
            scored.append({**pattern, "match_score": matches / max(len(keywords), 1)})
    if not scored and patterns:
        scored = [{**patterns[0], "match_score": 0.5}]
    return sorted(scored, key=lambda x: x.get("match_score", 0), reverse=True)[:limit]


def query_playbooks(domain: DomainAdapter, text: str) -> list[dict[str, Any]]:
    sources = domain.knowledge_sources.get("playbooks", [])
    lower = text.lower()
    hits = []
    for doc in sources:
        keywords = doc.get("keywords", [])
        score = sum(1 for kw in keywords if kw.lower() in lower) / max(len(keywords), 1)
        if score > 0:
            hits.append({
                "source": "playbook",
                "ref": doc.get("id", "playbook"),
                "title": doc.get("title", ""),
                "excerpt": doc.get("excerpt", ""),
                "match_score": score,
            })
    return sorted(hits, key=lambda x: x["match_score"], reverse=True)


def query_product_docs(domain: DomainAdapter, text: str) -> list[dict[str, Any]]:
    sources = domain.knowledge_sources.get("product_docs", [])
    lower = text.lower()
    hits = []
    for doc in sources:
        keywords = doc.get("keywords", [])
        score = sum(1 for kw in keywords if kw.lower() in lower) / max(len(keywords), 1)
        if score > 0:
            hits.append({
                "source": "product_doc",
                "ref": doc.get("id", "doc"),
                "title": doc.get("title", ""),
                "excerpt": doc.get("excerpt", ""),
                "match_score": score,
            })
    return hits


def query_crm(domain: DomainAdapter, subject_id: str, project_id: str) -> list[dict[str, Any]]:
    crm = domain.seed_data.get("crm", {})
    records = crm.get("records", [])
    hits = []
    entity_key = domain.normalize_entity_id(subject_id)
    for rec in records:
        if rec.get("entity_id") in (entity_key, subject_id, project_id):
            hits.append({
                "source": "crm",
                "ref": rec.get("id", "crm"),
                "title": rec.get("title", "CRM record"),
                "excerpt": rec.get("summary", ""),
                "match_score": 1.0,
                "metadata": rec.get("metadata", {}),
            })
    return hits


def query_customer_history(domain: DomainAdapter, project_id: str, limit: int = 5) -> list[dict[str, Any]]:
    history = domain.seed_data.get("customer_history", [])
    hits = [h for h in history if h.get("project_id") == project_id][:limit]
    return [
        {
            "source": "customer_history",
            "ref": h.get("id", "history"),
            "title": h.get("title", "Past interaction"),
            "excerpt": h.get("summary", ""),
            "match_score": 0.9,
        }
        for h in hits
    ]


def parse_intent(domain: DomainAdapter, text: str) -> str:
    lower = text.lower()
    for intent_def in domain.intents.get("intents", []):
        keywords = intent_def.get("keywords", [])
        if any(kw.lower() in lower for kw in keywords):
            return intent_def["id"]
    return domain.intents.get("default_intent", "general_feedback")


async def gather_knowledge(
    ctx: ToolContext,
    session: AsyncSession | None = None,
) -> tuple[dict[str, list[dict]], list[str]]:
    domain = ctx.domain
    logs = ["[Knowledge] Querying enterprise knowledge sources"]
    knowledge: dict[str, list[dict]] = {}

    patterns = await query_memory_patterns(session, domain, ctx.text)
    knowledge["memory"] = patterns
    logs.append(f"[Knowledge] Memory: {len(patterns)} similar pattern(s)")

    playbooks = query_playbooks(domain, ctx.text)
    knowledge["playbooks"] = playbooks
    logs.append(f"[Knowledge] Playbooks: {len(playbooks)} article(s)")

    docs = query_product_docs(domain, ctx.text)
    knowledge["product_docs"] = docs
    logs.append(f"[Knowledge] Product docs: {len(docs)} match(es)")

    crm = query_crm(domain, ctx.subject_id, ctx.project_id)
    knowledge["crm"] = crm
    logs.append(f"[Knowledge] CRM: {len(crm)} record(s)")

    history = query_customer_history(domain, ctx.project_id)
    knowledge["customer_history"] = history
    logs.append(f"[Knowledge] Customer history: {len(history)} event(s)")

    SessionMemory.set(domain.domain_id, f"last_knowledge_{ctx.subject_id}", knowledge)
    return knowledge, logs


def severity_from_rules(domain: DomainAdapter, text: str, risks: list[dict]) -> str:
    rules = domain.rules
    keywords = rules.get("severity_keywords", {})
    lower = text.lower()
    for kw, severity in keywords.items():
        if kw.lower() in lower:
            return severity
    if any(r.get("severity") == "critical" for r in risks):
        return "critical"
    if any(r.get("severity") == "high" for r in risks):
        return "high"
    return "medium"
