"""Bounded child-task planning, handoffs, and usage accounting.

This module defines enforceable orchestration contracts. It does not itself
launch provider agents; adapters must supply isolated execution and telemetry.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable

from .models import TaskSpec

MAX_CHILDREN = 3
MAX_CHILD_RETRIES = 1


class AgentRole(str, Enum):
    RESEARCH_SCOUT = "research_scout"
    IMPLEMENTER = "implementer"
    VERIFIER = "verifier"
    SECURITY_REVIEWER = "security_reviewer"
    DOCUMENTATION = "documentation"


class HandoffStatus(str, Enum):
    DONE = "done"
    PARTIAL = "partial"
    BLOCKED = "blocked"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class ChildTask:
    task: TaskSpec
    parent_task_id: str
    role: AgentRole
    budget_tokens: int
    input_refs: tuple[str, ...] = ()
    forbidden_actions: tuple[str, ...] = ()
    output_artifact: str = ""
    retry_count: int = 0

    def validate(self, parent: TaskSpec) -> None:
        self.task.validate()
        if self.parent_task_id != parent.task_id:
            raise ValueError("child parent_task_id does not match supervisor task")
        if self.task.task_id == parent.task_id:
            raise ValueError("child task_id must differ from parent")
        if not isinstance(self.role, AgentRole):
            raise ValueError("child role must be registered")
        if self.budget_tokens < 1:
            raise ValueError("child token budget must be positive")
        if self.retry_count < 0 or self.retry_count > MAX_CHILD_RETRIES:
            raise ValueError("child retry limit exceeded")
        if self.task.max_attempts > MAX_CHILD_RETRIES + 1:
            raise ValueError("child task allows too many attempts")
        if not self.output_artifact.strip():
            raise ValueError("child output_artifact is required")
        if self.role is AgentRole.RESEARCH_SCOUT and self.task.write_scope:
            raise ValueError("research scouts must be read-only")
        if self.role is AgentRole.VERIFIER and self.task.write_scope:
            raise ValueError("verifiers must be read-only")
        if self.task.budget_limit_usd > parent.budget_limit_usd:
            raise ValueError("child USD budget exceeds supervisor budget")


@dataclass(frozen=True, slots=True)
class DelegationPlan:
    parent_task_id: str
    children: tuple[ChildTask, ...]
    total_token_budget: int

    @classmethod
    def create(cls, parent: TaskSpec, children: Iterable[ChildTask]) -> "DelegationPlan":
        parent.validate()
        selected = tuple(children)
        if len(selected) > MAX_CHILDREN:
            raise ValueError("maximum concurrent child count exceeded")
        if len({item.task.task_id for item in selected}) != len(selected):
            raise ValueError("child task IDs must be unique")
        for child in selected:
            child.validate(parent)
        total = sum(item.budget_tokens for item in selected)
        if total > parent_token_budget(parent):
            raise ValueError("child token budgets exceed supervisor allocation")
        return cls(parent_task_id=parent.task_id, children=selected, total_token_budget=total)


def parent_token_budget(parent: TaskSpec) -> int:
    """Return a conservative default allocation when no token field is present."""
    # USD budgets are deliberately not converted into tokens: provider pricing
    # and cached-token treatment differ. Adapters should pass explicit budgets.
    return 30_000


@dataclass(slots=True)
class UsageLedger:
    budget_tokens: int
    input_tokens: int = 0
    output_tokens: int = 0
    cached_input_tokens: int = 0
    tool_calls: int = 0
    _child_usage: dict[str, int] = field(default_factory=dict)

    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens

    def record(self, *, child_task_id: str, input_tokens: int, output_tokens: int,
               cached_input_tokens: int = 0, tool_calls: int = 0,
               child_budget_tokens: int | None = None) -> None:
        values = (input_tokens, output_tokens, cached_input_tokens, tool_calls)
        if any(value < 0 for value in values):
            raise ValueError("usage values must be non-negative")
        if cached_input_tokens > input_tokens:
            raise ValueError("cached input tokens cannot exceed input tokens")
        increment = input_tokens + output_tokens
        child_total = self._child_usage.get(child_task_id, 0) + increment
        if child_budget_tokens is not None and child_total > child_budget_tokens:
            raise ValueError("child token budget exceeded")
        if self.total_tokens + increment > self.budget_tokens:
            raise ValueError("supervisor token budget exceeded")
        self.input_tokens += input_tokens
        self.output_tokens += output_tokens
        self.cached_input_tokens += cached_input_tokens
        self.tool_calls += tool_calls
        self._child_usage[child_task_id] = child_total

    def snapshot(self) -> dict[str, int]:
        return {
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "cached_input_tokens": self.cached_input_tokens,
            "total_tokens": self.total_tokens,
            "tool_calls": self.tool_calls,
        }


@dataclass(frozen=True, slots=True)
class AgentHandoff:
    task_id: str
    parent_task_id: str
    role: AgentRole
    status: HandoffStatus
    conclusion: tuple[str, ...]
    evidence_refs: tuple[str, ...]
    changed_files: tuple[str, ...] = ()
    checks_run: tuple[str, ...] = ()
    unrun_checks: tuple[str, ...] = ()
    risks: tuple[str, ...] = ()
    output_artifact: str = ""
    input_tokens: int = 0
    output_tokens: int = 0
    tool_calls: int = 0

    def validate(self, child: ChildTask) -> None:
        if self.task_id != child.task.task_id or self.parent_task_id != child.parent_task_id:
            raise ValueError("handoff task identity mismatch")
        if self.role is not child.role:
            raise ValueError("handoff role mismatch")
        if not isinstance(self.status, HandoffStatus):
            raise ValueError("invalid handoff status")
        if len(self.conclusion) > 5:
            raise ValueError("handoff conclusion exceeds five bullets")
        if any(value < 0 for value in (self.input_tokens, self.output_tokens, self.tool_calls)):
            raise ValueError("handoff usage must be non-negative")
        if not self.output_artifact.strip():
            raise ValueError("handoff output artifact is required")
        if self.status is HandoffStatus.DONE and not self.evidence_refs:
            raise ValueError("completed handoff requires evidence references")
        if self.changed_files and self.role in {AgentRole.RESEARCH_SCOUT, AgentRole.VERIFIER}:
            raise ValueError("read-only role cannot report changed files")
