from __future__ import annotations

from backend.platform.adapter import DomainAdapter
from backend.schemas import ConfidenceBreakdown, EvidenceItem, Recommendation


def _match_action_templates(domain: DomainAdapter, intent: str, text: str) -> list[dict]:
    lower = text.lower()
    matched: list[dict] = []
    for tmpl in domain.actions.get("templates", []):
        intents = tmpl.get("intents", [])
        keywords = tmpl.get("keywords", [])
        intent_ok = not intents or intent in intents
        keyword_ok = not keywords or any(kw.lower() in lower for kw in keywords)
        if intent_ok and keyword_ok:
            matched.append(tmpl)
    return matched


def _evidence_from_knowledge(knowledge: dict, text: str, impact: dict, risks: dict) -> list[EvidenceItem]:
    items: list[EvidenceItem] = [
        EvidenceItem(type="interaction", ref="interaction", excerpt=text[:160]),
    ]
    for pattern in knowledge.get("memory", [])[:1]:
        items.append(EvidenceItem(
            type="similar_case",
            ref=pattern.get("issue_type", "pattern"),
            excerpt=pattern.get("resolution", ""),
            similarity=pattern.get("match_score"),
        ))
    for pb in knowledge.get("playbooks", [])[:1]:
        items.append(EvidenceItem(
            type="playbook",
            ref=pb.get("ref", "playbook"),
            excerpt=pb.get("excerpt", pb.get("title", "")),
            similarity=pb.get("match_score"),
        ))
    for doc in knowledge.get("product_docs", [])[:1]:
        items.append(EvidenceItem(
            type="product_doc",
            ref=doc.get("ref", "doc"),
            excerpt=doc.get("excerpt", doc.get("title", "")),
            similarity=doc.get("match_score"),
        ))
    for crm in knowledge.get("crm", [])[:1]:
        items.append(EvidenceItem(
            type="crm",
            ref=crm.get("ref", "crm"),
            excerpt=crm.get("excerpt", ""),
        ))
    blast = impact.get("blast_radius", {})
    if blast.get("nodes"):
        chain = " → ".join(n.get("name", n.get("id", "")) for n in blast["nodes"][:5])
        items.append(EvidenceItem(type="graph_path", ref="impact_chain", excerpt=chain))
    for risk in risks.get("risks", [])[:1]:
        items.append(EvidenceItem(
            type="risk_signal",
            ref=risk.get("type", "risk"),
            excerpt=str(risk),
        ))
    return items


def build_recommendations(
    domain: DomainAdapter,
    text: str,
    context: dict,
    impact: dict,
    risks: dict,
    knowledge: dict,
) -> tuple[list[Recommendation], ConfidenceBreakdown, float]:
    intent = context.get("intent", "general_feedback")
    templates = _match_action_templates(domain, intent, text)
    patterns = knowledge.get("memory", context.get("similar_patterns", []))
    top_pattern = patterns[0] if patterns else {}
    risk_state = risks.get("risk_state", {})
    rules = domain.rules

    recs: list[Recommendation] = []
    for i, tmpl in enumerate(templates, 1):
        owner = tmpl.get("owner", "Owner")
        owner_key = tmpl.get("owner_from_risk")
        if owner_key and owner_key in risk_state:
            owner = risk_state[owner_key].get("name", owner)

        confidence = tmpl.get("base_confidence", 0.8)
        threshold = rules.get("critical_confidence_threshold", 0.85)
        if risks.get("severity") == "critical":
            confidence = min(confidence + 0.05, 0.98)
        if top_pattern.get("success_rate"):
            confidence = (confidence + top_pattern["success_rate"]) / 2

        recs.append(Recommendation(
            rank=i,
            action=tmpl["action"],
            owner=owner,
            action_type=tmpl.get("action_type", "action"),
            priority=tmpl.get("priority", risks.get("severity", "medium")),
            confidence=round(confidence, 2),
            estimated_hours=tmpl.get("estimated_hours"),
            evidence=_evidence_from_knowledge(knowledge, text, impact, risks),
        ))

    if not recs:
        fallback = domain.actions.get("fallback", {})
        recs.append(Recommendation(
            rank=1,
            action=fallback.get("action", "Escalate for manual review"),
            owner=fallback.get("owner", "Supervisor"),
            action_type=fallback.get("action_type", "escalate"),
            priority="medium",
            confidence=0.75,
            evidence=[EvidenceItem(type="interaction", ref="interaction", excerpt=text[:120])],
        ))

    breakdown = ConfidenceBreakdown(
        graph_impact_certainty=0.95 if impact.get("impact") else 0.7,
        semantic_match_score=top_pattern.get("match_score", 0.75),
        historical_success_rate=top_pattern.get("success_rate", 0.85),
    )
    overall = round(
        breakdown.graph_impact_certainty * 0.4
        + breakdown.semantic_match_score * 0.3
        + breakdown.historical_success_rate * 0.3,
        2,
    )
    return recs, breakdown, overall
