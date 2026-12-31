"""Deterministic topic routing; model-based classification is intentionally absent."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class TopicRoute:
    topic: str
    adapter: str


class TopicRouter:
    """Route only explicit, registered topic labels to known adapters."""

    def __init__(self, routes: dict[str, str] | None = None) -> None:
        self._routes = routes if routes is not None else {
            "ai_research": "research",
            "computer_vision": "computer_vision",
            "roblox": "roblox",
            "steam": "steam",
            "platform": "platform",
        }
        if any(not key.strip() or not value.strip() for key, value in self._routes.items()):
            raise ValueError("route names and adapter names must not be empty")

    def route(self, topic: str) -> TopicRoute:
        key = topic.strip().lower()
        try:
            return TopicRoute(topic=key, adapter=self._routes[key])
        except KeyError as exc:
            raise ValueError(f"unsupported topic: {topic!r}") from exc

    @property
    def topics(self) -> tuple[str, ...]:
        return tuple(sorted(self._routes))
