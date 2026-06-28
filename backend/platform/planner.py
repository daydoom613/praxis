from __future__ import annotations

from typing import Any

from backend.platform.adapter import DomainAdapter


def plan_agent_sequence(domain: DomainAdapter, intent: str, has_graph_entity: bool = True) -> list[str]:
    """Dynamic planner — selects agents/tools based on adapter config and parsed intent."""
    planner_cfg = domain.planner
    sequence: list[str] = []
    skip_rules = planner_cfg.get("skip_rules", {})

    for step in planner_cfg.get("pipeline", []):
        agent_id = step if isinstance(step, str) else step.get("id", "")
        if not agent_id:
            continue

        skip_when = skip_rules.get(agent_id, [])
        should_skip = False
        for rule in skip_when:
            if rule == "no_graph_entity" and not has_graph_entity:
                should_skip = True
            elif rule == "escalation_only" and intent == "escalation":
                should_skip = True
            elif rule.startswith("intent_not:"):
                excluded = rule.split(":", 1)[1]
                if intent == excluded:
                    should_skip = True
            elif rule.startswith("intent:"):
                required = rule.split(":", 1)[1]
                if intent == required:
                    should_skip = True

        if not should_skip:
            sequence.append(agent_id)

    if "recommend" not in sequence:
        sequence.append("recommend")
    return sequence


def planner_route_decision(domain: DomainAdapter, intent: str, context: dict[str, Any]) -> str:
    """Return next agent node after planner based on dynamic routing table."""
    routes = domain.planner.get("routes", {})
    if intent in routes:
        return routes[intent]
    return domain.planner.get("default_route", "context")
