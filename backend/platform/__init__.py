"""Reusable platform core — domain adapters, tools, knowledge, planner."""

from backend.platform.adapter import DomainAdapter, get_adapter, list_domains, reload_adapters

__all__ = ["DomainAdapter", "get_adapter", "list_domains", "reload_adapters"]
