from __future__ import annotations

from backend.graph.neo4j_client import graph_client
from backend.platform.adapter import DomainAdapter
from backend.platform.knowledge import (
    gather_knowledge,
    parse_intent,
    query_memory_patterns,
    severity_from_rules,
)
from backend.platform.tools import ToolContext, tool_registry


async def tool_parse_intent(ctx: ToolContext) -> tuple[dict, list[str]]:
    intent = parse_intent(ctx.domain, ctx.text)
    logs = [f"[Context] Parsed intent: {intent}"]
    return {"intent": intent}, logs


async def tool_gather_knowledge(ctx: ToolContext) -> tuple[dict, list[str]]:
    session = ctx.session_memory.get("db_session")
    knowledge, logs = await gather_knowledge(ctx, session)
    return {"knowledge": knowledge}, logs


async def tool_similar_patterns(ctx: ToolContext) -> tuple[dict, list[str]]:
    session = ctx.session_memory.get("db_session")
    patterns = await query_memory_patterns(session, ctx.domain, ctx.text)
    logs = [
        f"[Context] Found {len(patterns)} similar historical pattern(s)",
    ]
    if patterns:
        logs.append(
            f"[Context] Top match: {patterns[0].get('issue_type')} "
            f"({patterns[0].get('success_rate', 0)*100:.0f}% success rate)"
        )
    return {"similar_patterns": patterns, "intent": ctx.context.get("intent", "general_feedback")}, logs


async def tool_graph_impact(ctx: ToolContext) -> tuple[dict, list[str]]:
    entity_id = ctx.domain.normalize_entity_id(ctx.subject_id)
    impact = await graph_client.get_entity_impact(ctx.domain.domain_id, entity_id)
    blast = await graph_client.get_blast_radius_subgraph(ctx.domain.domain_id, entity_id)
    affected = impact.get("affected_nodes", [])
    logs = [
        f"[Dependency] Analyzed impact for {ctx.domain.primary_entity.get('label')} {ctx.subject_id}",
        f"[Dependency] {len(affected)} downstream node(s) affected",
    ]
    return {"impact": impact, "blast_radius": blast}, logs


async def tool_evaluate_risks(ctx: ToolContext) -> tuple[dict, list[str]]:
    domain = ctx.domain
    rules = domain.rules
    entity_id = domain.normalize_entity_id(ctx.subject_id)
    graph = graph_client.get_domain_graph(domain.domain_id)
    nodes = {n["id"]: n for n in graph.get("nodes", [])}

    risk_entities = rules.get("risk_entities", {})
    risks: list[dict] = []
    risk_state: dict = {}

    for key, cfg in risk_entities.items():
        node_id = cfg.get("node_id", key)
        node = nodes.get(node_id, {})
        status = node.get("status", cfg.get("default_status", "unknown"))
        risk_state[key] = node or cfg
        if cfg.get("risk_when") == status or (cfg.get("risk_when") and status == cfg["risk_when"]):
            risks.append({
                "type": cfg.get("type", key),
                "entity": node.get("name", cfg.get("name", key)),
                "severity": cfg.get("severity", "medium"),
            })

    deadline_hours = rules.get("deadline_warning_hours", 48)
    milestones = [n for n in graph.get("nodes", []) if n.get("label") in ("Milestone", "Renewal")]
    project_milestones = [
        m for m in milestones
        if ctx.project_id in m.get("id", "") or m.get("project_id") == ctx.project_id
    ]
    if not project_milestones and milestones:
        project_milestones = milestones[:1]
    hours = project_milestones[0].get("due_in_hours", deadline_hours) if project_milestones else deadline_hours
    if hours <= deadline_hours:
        risks.append({"type": "deadline_pressure", "hours_remaining": hours, "severity": "high"})

    severity = severity_from_rules(domain, ctx.text, risks)
    logs = [
        f"[Risk] Evaluated {len(risk_entities)} risk factor(s)",
        f"[Risk] Identified {len(risks)} active risk(s)",
        f"[Risk] Overall severity: {severity}",
    ]
    return {"risks": risks, "risk_state": risk_state, "deadline_hours": hours, "severity": severity}, logs


async def tool_generate_recommendations(ctx: ToolContext) -> tuple[dict, list[str]]:
    from backend.agents.recommendation import build_recommendations

    recs, breakdown, overall = build_recommendations(
        ctx.domain,
        ctx.text,
        ctx.context,
        ctx.impact,
        ctx.risks,
        ctx.knowledge,
    )
    logs = [
        f"[Recommend] Generated {len(recs)} ranked action(s)",
        f"[Recommend] Top confidence: {recs[0].confidence:.0%}" if recs else "[Recommend] No actions",
    ]
    return {
        "recommendations": recs,
        "confidence_breakdown": breakdown,
        "overall_confidence": overall,
    }, logs


def register_platform_tools() -> None:
    tool_registry.register("context.parse_intent", tool_parse_intent)
    tool_registry.register("context.gather_knowledge", tool_gather_knowledge)
    tool_registry.register("memory.similar_patterns", tool_similar_patterns)
    tool_registry.register("graph.entity_impact", tool_graph_impact)
    tool_registry.register("graph.blast_radius", tool_graph_impact)
    tool_registry.register("risk.evaluate", tool_evaluate_risks)
    tool_registry.register("recommend.generate", tool_generate_recommendations)


register_platform_tools()
