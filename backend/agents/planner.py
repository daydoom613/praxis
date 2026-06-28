from __future__ import annotations

from backend.platform.adapter import get_adapter
from backend.platform.planner import plan_agent_sequence
from backend.platform.tools import ToolContext, tool_registry
from backend.schemas import NBAResult


async def run_planner(
    domain_id: str,
    text: str,
    subject_id: str,
    project_id: str,
    session=None,
) -> NBAResult:
    """Dynamic planner — orchestrates agents/tools based on domain adapter config."""
    domain = get_adapter(domain_id)
    all_logs: list[str] = [
        f"[Planner] Domain: {domain.name}",
        f"[Planner] Target: {domain.primary_entity.get('label')} {subject_id}, Project {project_id}",
    ]

    ctx = ToolContext(
        domain=domain,
        text=text,
        subject_id=subject_id,
        project_id=project_id,
        session_memory={"db_session": session},
    )

    intent_data, logs = await tool_registry.run("context.parse_intent", ctx)
    all_logs.extend(logs)
    ctx.context.update(intent_data)
    intent = ctx.context.get("intent", "general_feedback")

    sequence = plan_agent_sequence(domain, intent, has_graph_entity=bool(subject_id))
    all_logs.append(f"[Planner] Dynamic agent sequence: {' → '.join(sequence)}")

    for step in sequence:
        if step == "context":
            from backend.agents.context import run_context_agent
            ctx_data, logs = await run_context_agent(domain, text, subject_id, project_id, session)
            all_logs.extend(logs)
            ctx.context.update(ctx_data)
            ctx.knowledge = ctx_data.get("knowledge", {})
        elif step == "dependency":
            data, logs = await tool_registry.run("graph.entity_impact", ctx)
            all_logs.extend(logs)
            ctx.impact.update(data)
        elif step == "risk":
            data, logs = await tool_registry.run("risk.evaluate", ctx)
            all_logs.extend(logs)
            ctx.risks.update(data)
        elif step == "recommend":
            data, logs = await tool_registry.run("recommend.generate", ctx)
            all_logs.extend(logs)
            recs = data["recommendations"]
            return NBAResult(
                recommendations=recs,
                overall_confidence=data["overall_confidence"],
                confidence_breakdown=data["confidence_breakdown"],
                blast_radius=ctx.impact.get("blast_radius", {}),
                agent_logs=all_logs + logs,
                intent=intent,
            )

    data, logs = await tool_registry.run("recommend.generate", ctx)
    all_logs.extend(logs)
    return NBAResult(
        recommendations=data["recommendations"],
        overall_confidence=data["overall_confidence"],
        confidence_breakdown=data["confidence_breakdown"],
        blast_radius=ctx.impact.get("blast_radius", {}),
        agent_logs=all_logs,
        intent=intent,
    )
