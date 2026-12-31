"""Validated task contracts for bounded automation workflows."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
from typing import Any


class TaskStatus(str, Enum):
    QUEUED = "queued"
    VALIDATED = "validated"
    PLANNED = "planned"
    RUNNING = "running"
    VERIFYING = "verifying"
    AWAITING_REVIEW = "awaiting_review"
    COMPLETED = "completed"
    RETRYABLE_FAILED = "retryable_failed"
    BLOCKED = "blocked"


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True, slots=True)
class TaskSpec:
    task_id: str
    topic: str
    objective: str
    acceptance_criteria: tuple[str, ...]
    allowed_tools: tuple[str, ...] = ()
    write_scope: tuple[str, ...] = ()
    budget_limit_usd: float = 0.0
    timeout_seconds: int = 300
    max_attempts: int = 1
    risk_level: RiskLevel = RiskLevel.LOW
    approval_required: bool = True
    status: TaskStatus = TaskStatus.QUEUED

    def validate(self) -> None:
        """Reject incomplete or unsafe task contracts before execution."""
        for name in ("task_id", "topic", "objective"):
            if not getattr(self, name).strip():
                raise ValueError(f"{name} must not be empty")
        if not self.acceptance_criteria or any(not item.strip() for item in self.acceptance_criteria):
            raise ValueError("at least one non-empty acceptance criterion is required")
        if any(not tool.strip() for tool in self.allowed_tools):
            raise ValueError("allowed tool names must not be empty")
        if any(not path.strip() for path in self.write_scope):
            raise ValueError("write scope entries must not be empty")
        if self.budget_limit_usd < 0:
            raise ValueError("budget_limit_usd must be non-negative")
        if self.timeout_seconds < 1:
            raise ValueError("timeout_seconds must be positive")
        if self.max_attempts < 1:
            raise ValueError("max_attempts must be positive")
        if not isinstance(self.risk_level, RiskLevel):
            raise ValueError("risk_level must be a RiskLevel")
        if not isinstance(self.status, TaskStatus):
            raise ValueError("status must be a TaskStatus")
        if self.risk_level is RiskLevel.HIGH and not self.approval_required:
            raise ValueError("high-risk tasks must require human approval")

    def to_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value["risk_level"] = self.risk_level.value
        value["status"] = self.status.value
        value["acceptance_criteria"] = list(self.acceptance_criteria)
        value["allowed_tools"] = list(self.allowed_tools)
        value["write_scope"] = list(self.write_scope)
        return value
