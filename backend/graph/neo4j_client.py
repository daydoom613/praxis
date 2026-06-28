from __future__ import annotations

import logging
from typing import Any

from neo4j import AsyncGraphDatabase, AsyncDriver

from backend.config import settings
from backend.platform.adapter import get_adapter, reload_adapters

logger = logging.getLogger(__name__)

_DOMAIN_GRAPHS: dict[str, dict[str, Any]] = {}


def _load_domain_graphs() -> None:
    reload_adapters()
    from backend.data.studio_universe import get_studio_graph
    _DOMAIN_GRAPHS["vfx"] = get_studio_graph()
    for domain in ("saas_sales",):
        adapter = get_adapter(domain)
        graph = adapter.seed_data.get("graph")
        if graph:
            _DOMAIN_GRAPHS[domain] = graph


class GraphClient:
    def __init__(self) -> None:
        self._driver: AsyncDriver | None = None
        self._use_fallback = False
        self._active_domain = "vfx"

    def get_domain_graph(self, domain_id: str) -> dict[str, Any]:
        if not _DOMAIN_GRAPHS:
            _load_domain_graphs()
        return _DOMAIN_GRAPHS.get(domain_id, _DOMAIN_GRAPHS.get("vfx", {"nodes": [], "edges": []}))

    def set_active_domain(self, domain_id: str) -> None:
        self._active_domain = domain_id

    async def connect(self) -> None:
        try:
            self._driver = AsyncGraphDatabase.driver(
                settings.neo4j_uri,
                auth=(settings.neo4j_user, settings.neo4j_password),
            )
            await self._driver.verify_connectivity()
            logger.info("Connected to Neo4j")
        except Exception as exc:
            logger.warning("Neo4j unavailable, using in-memory fallback: %s", exc)
            self._use_fallback = True
            self._driver = None

    async def close(self) -> None:
        if self._driver:
            await self._driver.close()

    async def get_entity_impact(self, domain_id: str, entity_id: str) -> dict[str, Any]:
        if self._use_fallback or not self._driver:
            return self._fallback_entity_impact(domain_id, entity_id)
        adapter = get_adapter(domain_id)
        label = adapter.primary_entity.get("graph_label", adapter.graph_nodes[0] if adapter.graph_nodes else "Node")
        edges = "|".join(adapter.graph_edges[:6]) if adapter.graph_edges else "REL"
        query = f"""
        MATCH (s:{label} {{id: $entity_id}})
        OPTIONAL MATCH path = (s)-[:{edges}*1..6]->(downstream)
        RETURN s, collect(DISTINCT downstream) AS nodes
        """
        async with self._driver.session() as session:
            result = await session.run(query, entity_id=entity_id)
            record = await result.single()
            if not record:
                return self._fallback_entity_impact(domain_id, entity_id)
            return {
                "entity": dict(record["s"]),
                "affected_nodes": [dict(n) for n in record["nodes"] if n],
            }

    def _fallback_entity_impact(self, domain_id: str, entity_id: str) -> dict[str, Any]:
        graph = self.get_domain_graph(domain_id)
        adapter = get_adapter(domain_id)
        entity_key = adapter.normalize_entity_id(entity_id)
        nodes = {n["id"]: n for n in graph["nodes"]}
        edges = graph["edges"]
        traverse_types = set(adapter.graph_edges) | {"IMPACTS_DELIVERY", "AT_RISK", "INFLUENCES"}
        visited: set[str] = set()
        queue = [entity_key]
        affected: list[dict] = []

        while queue:
            current = queue.pop(0)
            if current in visited:
                continue
            visited.add(current)
            if current in nodes and current != entity_key:
                affected.append(nodes[current])
            for edge in edges:
                if edge["source"] == current and edge["type"] in traverse_types:
                    queue.append(edge["target"])

        return {
            "entity": nodes.get(entity_key, {"id": entity_key, "name": entity_id}),
            "affected_nodes": affected,
            "frame_count": nodes.get(entity_key, {}).get("frame_count", 0),
        }

    async def get_blast_radius_subgraph(self, domain_id: str, entity_id: str) -> dict[str, Any]:
        if self._use_fallback or not self._driver:
            return self._fallback_blast_radius(domain_id, entity_id)
        adapter = get_adapter(domain_id)
        edges = "|".join(adapter.graph_edges[:8]) if adapter.graph_edges else "REL"
        query = f"""
        MATCH (start {{id: $entity_id}})
        OPTIONAL MATCH path = (start)-[:{edges}*0..4]-(connected)
        WITH collect(DISTINCT start) + collect(DISTINCT connected) AS nodeList
        UNWIND nodeList AS n
        WITH collect(DISTINCT n) AS nodes
        MATCH (a)-[r]->(b) WHERE a IN nodes AND b IN nodes
        RETURN nodes, collect(DISTINCT {{source: a.id, target: b.id, type: type(r)}}) AS edges
        """
        async with self._driver.session() as session:
            result = await session.run(query, entity_id=entity_id)
            record = await result.single()
            if not record:
                return self._fallback_blast_radius(domain_id, entity_id)
            nodes = [{"id": n["id"], "label": list(n.labels)[0] if n.labels else "Node", **dict(n)} for n in record["nodes"]]
            return {"nodes": nodes, "edges": record["edges"]}

    def _fallback_blast_radius(self, domain_id: str, entity_id: str) -> dict[str, Any]:
        graph = self.get_domain_graph(domain_id)
        adapter = get_adapter(domain_id)
        entity_key = adapter.normalize_entity_id(entity_id)
        nodes_map = {n["id"]: n for n in graph["nodes"]}
        if entity_key not in nodes_map:
            entity_key = next(iter(nodes_map), entity_key)
        visited: set[str] = set()
        queue = [entity_key]
        included: set[str] = set()

        while queue:
            current = queue.pop(0)
            if current in visited:
                continue
            visited.add(current)
            included.add(current)
            for edge in graph["edges"]:
                if edge["source"] == current:
                    queue.append(edge["target"])
                if edge["target"] == current:
                    queue.append(edge["source"])

        nodes = [nodes_map[nid] for nid in included if nid in nodes_map]
        edges = [e for e in graph["edges"] if e["source"] in included and e["target"] in included]
        return {"nodes": nodes, "edges": edges}

    async def get_full_graph(self, domain_id: str | None = None) -> dict[str, Any]:
        domain_id = domain_id or self._active_domain
        if self._use_fallback or not self._driver:
            graph = self.get_domain_graph(domain_id)
            return {"nodes": graph["nodes"], "edges": graph["edges"]}
        query = "MATCH (n) OPTIONAL MATCH (n)-[r]->(m) RETURN collect(DISTINCT n) AS nodes, collect(DISTINCT r) AS rels"
        async with self._driver.session() as session:
            result = await session.run(query)
            record = await result.single()
            if not record:
                graph = self.get_domain_graph(domain_id)
                return {"nodes": graph["nodes"], "edges": graph["edges"]}
            nodes = [{"id": n["id"], "label": list(n.labels)[0], **dict(n)} for n in record["nodes"]]
            return {"nodes": nodes, "edges": []}

    async def get_shot_impact(self, shot_id: str) -> dict[str, Any]:
        return await self.get_entity_impact(self._active_domain, shot_id)

    async def seed(self, domain_id: str | None = None) -> None:
        domain_id = domain_id or self._active_domain
        if not _DOMAIN_GRAPHS:
            _load_domain_graphs()
        graph = self.get_domain_graph(domain_id)
        if self._use_fallback or not self._driver:
            logger.info("Using in-memory graph for %s (%d nodes)", domain_id, len(graph["nodes"]))
            return
        async with self._driver.session() as session:
            await session.run("MATCH (n) DETACH DELETE n")
            for node in graph["nodes"]:
                label = node["label"]
                props = {k: v for k, v in node.items() if k != "label"}
                prop_str = ", ".join(f"{k}: ${k}" for k in props)
                await session.run(f"CREATE (n:{label} {{{prop_str}}})", **props)
            for edge in graph["edges"]:
                await session.run(
                    f"MATCH (a {{id: $source}}), (b {{id: $target}}) CREATE (a)-[:{edge['type']}]->(b)",
                    source=edge["source"],
                    target=edge["target"],
                )
        logger.info("Neo4j seeded (%s): %d nodes, %d edges", domain_id, len(graph["nodes"]), len(graph["edges"]))


graph_client = GraphClient()
