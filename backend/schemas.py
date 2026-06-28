from pydantic import BaseModel, Field


class InteractionCreate(BaseModel):
    text: str
    domain_id: str = "vfx"
    subject_id: str | None = None
    shot_id: str | None = None  # backwards compatible alias
    project_id: str | None = None
    source: str = "interaction_portal"

    def resolved_subject_id(self) -> str:
        return self.subject_id or self.shot_id or "105"

    def resolved_project_id(self, adapter) -> str:
        if self.project_id:
            return self.project_id
        demo = adapter.demo_interaction()
        return demo.get("project_id", "project_default")


class EvidenceItem(BaseModel):
    type: str
    ref: str
    excerpt: str
    similarity: float | None = None


class Recommendation(BaseModel):
    rank: int
    action: str
    owner: str
    action_type: str
    priority: str = "high"
    confidence: float
    estimated_hours: float | None = None
    evidence: list[EvidenceItem] = Field(default_factory=list)


class ConfidenceBreakdown(BaseModel):
    graph_impact_certainty: float
    semantic_match_score: float
    historical_success_rate: float


class NBAResult(BaseModel):
    recommendations: list[Recommendation]
    overall_confidence: float
    confidence_breakdown: ConfidenceBreakdown
    blast_radius: dict
    agent_logs: list[str]
    intent: str


class HITLAction(BaseModel):
    reason: str | None = None
    modified_action: str | None = None


class ProjectOut(BaseModel):
    id: str
    domain_id: str = "vfx"
    name: str
    client_name: str
    status: str
    deadline: str | None
    risk_level: str

    model_config = {"from_attributes": True}


class NBAOut(BaseModel):
    id: str
    interaction_id: str | None
    project_id: str | None
    domain_id: str = "vfx"
    recommendations: list
    evidence: dict
    confidence: float
    hitl_status: str
    blast_radius: dict | None
    agent_logs: list | None
    created_at: str

    model_config = {"from_attributes": True}


class InteractionOut(BaseModel):
    id: str
    domain_id: str = "vfx"
    subject_id: str | None = None
    shot_id: str | None = None
    text: str
    intent: str | None
    nba_id: str | None = None


class DomainConfigOut(BaseModel):
    id: str
    name: str
    primary_entity: dict
    ui: dict
    demo_interaction: dict
    tools: list[str]
    knowledge_sources: list[str]
