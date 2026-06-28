from __future__ import annotations

from backend.platform.adapter import DomainAdapter
from backend.platform.tools import ToolContext, tool_registry


async def run_risk_agent(
    domain: DomainAdapter,
    text: str,
    subject_id: str,
    project_id: str,
    impact: dict,
) -> tuple[dict, list[str]]:
    ctx = ToolContext(
        domain=domain,
        text=text,
        subject_id=subject_id,
        project_id=project_id,
        impact=impact,
    )
    data, logs = await tool_registry.run("risk.evaluate", ctx)
    return data, logs
