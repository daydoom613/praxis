from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.db.models import MemoryPattern


async def update_memory_on_hitl(
    session: AsyncSession,
    domain_id: str,
    intent: str,
    approved: bool,
) -> MemoryPattern | None:
    """Update institutional memory based on HITL outcome — matched by intent, not hardcoded types."""
    result = await session.execute(
        select(MemoryPattern)
        .where(MemoryPattern.domain_id == domain_id)
        .where(MemoryPattern.issue_type == intent)
        .limit(1)
    )
    pattern = result.scalar_one_or_none()
    if not pattern:
        result = await session.execute(
            select(MemoryPattern)
            .where(MemoryPattern.domain_id == domain_id)
            .limit(1)
        )
        pattern = result.scalar_one_or_none()
    if not pattern:
        return None
    if approved:
        pattern.success_count += 1
    else:
        pattern.failure_count += 1
    pattern.last_used = datetime.now(timezone.utc)
    return pattern
