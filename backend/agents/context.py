from __future__ import annotations

from backend.platform.adapter import DomainAdapter
from backend.platform.tools import ToolContext, tool_registry


async def run_context_agent(
    domain: DomainAdapter,
    text: str,
    subject_id: str,
    project_id: str,
    session=None,
) -> tuple[dict, list[str]]:
    ctx = ToolContext(
        domain=domain,
        text=text,
        subject_id=subject_id,
        project_id=project_id,
        session_memory={"db_session": session},
    )
    all_logs: list[str] = []
    intent_data, logs = await tool_registry.run("context.parse_intent", ctx)
    all_logs.extend(logs)
    ctx.context.update(intent_data)

    pattern_data, logs = await tool_registry.run("memory.similar_patterns", ctx)
    all_logs.extend(logs)
    ctx.context.update(pattern_data)

    knowledge_data, logs = await tool_registry.run("context.gather_knowledge", ctx)
    all_logs.extend(logs)
    ctx.knowledge = knowledge_data.get("knowledge", {})

    return {
        "intent": ctx.context.get("intent"),
        "similar_patterns": ctx.context.get("similar_patterns", []),
        "knowledge": ctx.knowledge,
        "subject_id": subject_id,
    }, all_logs
