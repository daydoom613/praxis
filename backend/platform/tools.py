from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Awaitable

from backend.platform.adapter import DomainAdapter


@dataclass
class ToolContext:
    domain: DomainAdapter
    text: str
    subject_id: str
    project_id: str
    context: dict[str, Any] = field(default_factory=dict)
    impact: dict[str, Any] = field(default_factory=dict)
    risks: dict[str, Any] = field(default_factory=dict)
    knowledge: dict[str, list[dict]] = field(default_factory=dict)
    session_memory: dict[str, Any] = field(default_factory=dict)


ToolFn = Callable[[ToolContext], Awaitable[tuple[dict[str, Any], list[str]]]]


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, ToolFn] = {}

    def register(self, name: str, fn: ToolFn) -> None:
        self._tools[name] = fn

    def get(self, name: str) -> ToolFn | None:
        return self._tools.get(name)

    def list_tools(self) -> list[str]:
        return sorted(self._tools.keys())

    async def run(self, name: str, ctx: ToolContext) -> tuple[dict[str, Any], list[str]]:
        tool = self._tools.get(name)
        if not tool:
            return {}, [f"[Tool] Unknown tool: {name}"]
        return await tool(ctx)


tool_registry = ToolRegistry()
