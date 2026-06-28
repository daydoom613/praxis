import pytest
from httpx import ASGITransport, AsyncClient

from backend.main import app


@pytest.mark.asyncio
async def test_health(client):
    r = await client.get("/api/v1/health")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok"
    assert len(data["domains"]) >= 2
    assert "context.parse_intent" in data["tools"]


@pytest.mark.asyncio
async def test_vfx_nba_workflow(client):
    r = await client.post(
        "/api/v1/interactions",
        json={
            "domain_id": "vfx",
            "text": "Cape clipping through armor in shot 105, lighting too flat",
            "subject_id": "105",
            "project_id": "project_film_x",
        },
    )
    assert r.status_code == 200
    data = r.json()
    assert data["nba_id"]

    nba = await client.get(f"/api/v1/nba/{data['nba_id']}")
    assert nba.status_code == 200
    body = nba.json()
    assert len(body["recommendations"]) >= 1
    assert body["confidence"] > 0
    for rec in body["recommendations"]:
        assert len(rec["evidence"]) >= 1


@pytest.mark.asyncio
async def test_saas_nba_workflow(client):
    r = await client.post(
        "/api/v1/interactions",
        json={
            "domain_id": "saas_sales",
            "text": "Acme Corp usage dropped 28% and champion evaluating competitor before renewal",
            "subject_id": "deal_acme_renewal",
            "project_id": "account_acme",
        },
    )
    assert r.status_code == 200
    data = r.json()
    assert data["nba_id"]

    nba = await client.get(f"/api/v1/nba/{data['nba_id']}")
    body = nba.json()
    assert body["domain_id"] == "saas_sales"
    assert len(body["recommendations"]) >= 1
    evidence_types = {e["type"] for rec in body["recommendations"] for e in rec["evidence"]}
    assert "playbook" in evidence_types or "similar_case" in evidence_types


@pytest.mark.asyncio
async def test_domain_config(client):
    r = await client.get("/api/v1/domain/config?domain_id=saas_sales")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == "saas_sales"
    assert data["primary_entity"]["label"] == "Deal"


@pytest.mark.asyncio
async def test_graph_impact(client):
    r = await client.get("/api/v1/graph/impact?domain_id=vfx&subject_id=105")
    assert r.status_code == 200
    data = r.json()
    assert "affected_nodes" in data or "entity" in data


@pytest.mark.asyncio
async def test_time_travel_vfx(client):
    r = await client.get("/api/v1/time-travel/query?domain_id=vfx")
    assert r.status_code == 200
    data = r.json()
    assert len(data["events"]) >= 5


@pytest.mark.asyncio
async def test_time_travel_saas(client):
    r = await client.get("/api/v1/time-travel/query?domain_id=saas_sales")
    assert r.status_code == 200
    data = r.json()
    assert len(data["events"]) >= 5


@pytest.mark.asyncio
async def test_memory_patterns_by_domain(client):
    r = await client.get("/api/v1/memory/patterns?domain_id=saas_sales")
    assert r.status_code == 200
    patterns = r.json()
    assert len(patterns) >= 1
    assert all(p["domain_id"] == "saas_sales" for p in patterns)
