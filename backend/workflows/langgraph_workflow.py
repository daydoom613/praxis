"""
LangGraph StateGraph with dynamic conditional routing driven by domain adapter config.
"""

from __future__ import annotations

from typing import Annotated, TypedDict

from langgraph.graph import END, StateGraph

from backend.agents.planner import run_planner as run_dynamic_planner
from backend.platform.adapter import get_adapter
from backend.platform.planner import plan_agent_sequence
from backend.platform.tools import ToolContext, tool_registry
from backend.schemas import NBAResult


class GraphState(TypedDict):
    domain_id: str
    text: str
    subject_id: str
    project_id: str
    intent: str
    agent_sequence: list[str]
    sequence_index: int
    context: dict
    impact: dict
    risks: dict
    knowledge: dict
    agent_logs: Annotated[list[str], lambda a, b: a + b]
    result: NBAResult | None


async def planner_node(state: GraphState) -> dict:
    domain = get_adapter(state["domain_id"])
    ctx = ToolContext(
        domain=domain,
        text=state["text"],
        subject_id=state["subject_id"],
        project_id=state["project_id"],
    )
    intent_data, logs = await tool_registry.run("context.parse_intent", ctx)
    intent = intent_data.get("intent", "general_feedback")
    sequence = plan_agent_sequence(domain, intent, has_graph_entity=bool(state["subject_id"]))
    return {
        "intent": intent,
        "agent_sequence": sequence,
        "sequence_index": 0,
        "agent_logs": [
            f"[Planner] LangGraph workflow — domain: {domain.name}",
            f"[Planner] Intent: {intent}",
            f"[Planner] Dynamic sequence: {' → '.join(sequence)}",
        ] + logs,
    }


async def context_node(state: GraphState) -> dict:
    from backend.agents.context import run_context_agent
    domain = get_adapter(state["domain_id"])
    ctx_data, logs = await run_context_agent(
        domain, state["text"], state["subject_id"], state["project_id"]
    )
    return {"context": ctx_data, "knowledge": ctx_data.get("knowledge", {}), "agent_logs": logs}


async def dependency_node(state: GraphState) -> dict:
    domain = get_adapter(state["domain_id"])
    ctx = ToolContext(
        domain=domain,
        text=state["text"],
        subject_id=state["subject_id"],
        project_id=state["project_id"],
    )
    data, logs = await tool_registry.run("graph.entity_impact", ctx)
    return {"impact": data, "agent_logs": logs}


async def risk_node(state: GraphState) -> dict:
    domain = get_adapter(state["domain_id"])
    ctx = ToolContext(
        domain=domain,
        text=state["text"],
        subject_id=state["subject_id"],
        project_id=state["project_id"],
        impact=state.get("impact", {}),
    )
    data, logs = await tool_registry.run("risk.evaluate", ctx)
    return {"risks": data, "agent_logs": logs}


async def recommend_node(state: GraphState) -> dict:
    domain = get_adapter(state["domain_id"])
    ctx = ToolContext(
        domain=domain,
        text=state["text"],
        subject_id=state["subject_id"],
        project_id=state["project_id"],
        context=state.get("context", {}),
        impact=state.get("impact", {}),
        risks=state.get("risks", {}),
        knowledge=state.get("knowledge", state.get("context", {}).get("knowledge", {})),
    )
    data, logs = await tool_registry.run("recommend.generate", ctx)
    recs = data["recommendations"]
    result = NBAResult(
        recommendations=recs,
        overall_confidence=data["overall_confidence"],
        confidence_breakdown=data["confidence_breakdown"],
        blast_radius=state.get("impact", {}).get("blast_radius", {}),
        agent_logs=state.get("agent_logs", []) + logs,
        intent=state.get("intent", "general_feedback"),
    )
    return {"result": result, "agent_logs": logs}


def _route_after_planner(state: GraphState) -> str:
    seq = state.get("agent_sequence", ["context", "dependency", "risk", "recommend"])
    return seq[0] if seq else "recommend"


def _route_after_context(state: GraphState) -> str:
    seq = state.get("agent_sequence", [])
    if len(seq) > 1 and seq[1] != "context":
        return seq[1]
    return "recommend"


def _route_after_dependency(state: GraphState) -> str:
    seq = state.get("agent_sequence", [])
    remaining = [s for s in seq if s not in ("context", "dependency")]
    return remaining[0] if remaining else "recommend"


def _route_after_risk(state: GraphState) -> str:
    return "recommend"


def build_nba_graph():
    workflow = StateGraph(GraphState)
    workflow.add_node("planner", planner_node)
    workflow.add_node("context", context_node)
    workflow.add_node("dependency", dependency_node)
    workflow.add_node("risk", risk_node)
    workflow.add_node("recommend", recommend_node)

    workflow.set_entry_point("planner")
    workflow.add_conditional_edges("planner", _route_after_planner, {
        "context": "context",
        "dependency": "dependency",
        "risk": "risk",
        "recommend": "recommend",
    })
    workflow.add_conditional_edges("context", _route_after_context, {
        "dependency": "dependency",
        "risk": "risk",
        "recommend": "recommend",
    })
    workflow.add_conditional_edges("dependency", _route_after_dependency, {
        "risk": "risk",
        "recommend": "recommend",
    })
    workflow.add_conditional_edges("risk", _route_after_risk, {"recommend": "recommend"})
    workflow.add_edge("recommend", END)
    return workflow.compile()


_nba_graph = None


def get_nba_graph():
    global _nba_graph
    if _nba_graph is None:
        _nba_graph = build_nba_graph()
    return _nba_graph


async def run_langgraph_planner(
    domain_id: str,
    text: str,
    subject_id: str,
    project_id: str,
    session=None,
) -> NBAResult:
    graph = get_nba_graph()
    final = await graph.ainvoke({
        "domain_id": domain_id,
        "text": text,
        "subject_id": subject_id,
        "project_id": project_id,
        "intent": "",
        "agent_sequence": [],
        "sequence_index": 0,
        "context": {},
        "impact": {},
        "risks": {},
        "knowledge": {},
        "agent_logs": [],
        "result": None,
    })
    result = final.get("result")
    if result is None:
        return await run_dynamic_planner(domain_id, text, subject_id, project_id, session)
    return result
