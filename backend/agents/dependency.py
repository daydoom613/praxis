from __future__ import annotations

from backend.platform.adapter import DomainAdapter
from backend.platform.tools import ToolContext, tool_registry


async def run_dependency_agent(
    domain: DomainAdapter,
    subject_id: str,
    project_id: str,
) -> tuple[dict, list[str]]:
    ctx = ToolContext(domain=domain, text="", subject_id=subject_id, project_id=project_id)
    data, logs = await tool_registry.run("graph.entity_impact", ctx)
    return data, logs
