from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

ADAPTERS_ROOT = Path(__file__).resolve().parents[2] / "adapters"


@dataclass
class DomainAdapter:
    domain_id: str
    name: str
    schema: dict[str, Any]
    rules: dict[str, Any]
    planner: dict[str, Any]
    intents: dict[str, Any]
    actions: dict[str, Any]
    knowledge_sources: dict[str, Any]
    ui: dict[str, Any]
    seed_data: dict[str, Any] = field(default_factory=dict)

    @property
    def primary_entity(self) -> dict[str, Any]:
        return self.schema.get("primary_entity", {"type": "entity", "label": "Entity", "id_prefix": ""})

    @property
    def graph_edges(self) -> list[str]:
        return self.schema.get("edges", [])

    @property
    def graph_nodes(self) -> list[str]:
        return self.schema.get("nodes", [])

    def normalize_entity_id(self, raw_id: str) -> str:
        prefix = self.primary_entity.get("id_prefix", "")
        if prefix and not raw_id.startswith(prefix):
            return f"{prefix}{raw_id}"
        return raw_id

    def demo_interaction(self) -> dict[str, str]:
        return self.ui.get("demo_interaction", {})

    def causal_chain_config(self) -> dict[str, Any]:
        return self.ui.get("time_travel", {})


def _load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def _load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_adapter(domain_id: str) -> DomainAdapter:
    folder_map = {"saas_sales": "saas-sales", "vfx": "vfx"}
    folder = folder_map.get(domain_id, domain_id.replace("_", "-"))
    base = ADAPTERS_ROOT / folder
    if not base.exists():
        base = ADAPTERS_ROOT / domain_id

    schema = _load_yaml(base / "schema.yaml")
    return DomainAdapter(
        domain_id=schema.get("domain", domain_id),
        name=schema.get("name", domain_id),
        schema=schema,
        rules=_load_yaml(base / "rules.yaml"),
        planner=_load_yaml(base / "planner.yaml"),
        intents=_load_yaml(base / "intents.yaml"),
        actions=_load_yaml(base / "actions.yaml"),
        knowledge_sources=_load_yaml(base / "knowledge_sources.yaml"),
        ui=_load_yaml(base / "ui.yaml"),
        seed_data=_load_json(base / "seed_data.json"),
    )


_REGISTRY: dict[str, DomainAdapter] = {}


def reload_adapters() -> None:
    _REGISTRY.clear()
    for path in ADAPTERS_ROOT.iterdir():
        if path.is_dir() and (path / "schema.yaml").exists():
            domain_key = path.name.replace("-", "_")
            adapter = load_adapter(domain_key)
            _REGISTRY[adapter.domain_id] = adapter


def get_adapter(domain_id: str | None = None) -> DomainAdapter:
    if not _REGISTRY:
        reload_adapters()
    key = domain_id or "vfx"
    if key not in _REGISTRY:
        reload_adapters()
    if key not in _REGISTRY:
        raise KeyError(f"Unknown domain adapter: {key}")
    return _REGISTRY[key]


def list_domains() -> list[dict[str, str]]:
    if not _REGISTRY:
        reload_adapters()
    seen: set[str] = set()
    out: list[dict[str, str]] = []
    for adapter in _REGISTRY.values():
        if adapter.domain_id in seen:
            continue
        seen.add(adapter.domain_id)
        out.append({"id": adapter.domain_id, "name": adapter.name})
    return sorted(out, key=lambda d: d["id"])
