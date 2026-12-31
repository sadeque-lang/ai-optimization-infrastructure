"""Strict task state transitions and atomic local checkpoint persistence."""
from __future__ import annotations

import json
import os
import tempfile
from dataclasses import replace
from pathlib import Path

from .models import TaskSpec, TaskStatus


_ALLOWED: dict[TaskStatus, set[TaskStatus]] = {
    TaskStatus.QUEUED: {TaskStatus.VALIDATED, TaskStatus.BLOCKED},
    TaskStatus.VALIDATED: {TaskStatus.PLANNED, TaskStatus.BLOCKED},
    TaskStatus.PLANNED: {TaskStatus.RUNNING, TaskStatus.BLOCKED},
    TaskStatus.RUNNING: {TaskStatus.VERIFYING, TaskStatus.RETRYABLE_FAILED, TaskStatus.BLOCKED},
    TaskStatus.VERIFYING: {TaskStatus.AWAITING_REVIEW, TaskStatus.COMPLETED, TaskStatus.RETRYABLE_FAILED, TaskStatus.BLOCKED},
    TaskStatus.AWAITING_REVIEW: {TaskStatus.COMPLETED, TaskStatus.BLOCKED},
    TaskStatus.RETRYABLE_FAILED: {TaskStatus.QUEUED, TaskStatus.BLOCKED},
    TaskStatus.BLOCKED: set(),
    TaskStatus.COMPLETED: set(),
}


def transition(
    task: TaskSpec,
    next_status: TaskStatus,
    *,
    verification_passed: bool = False,
    approval_granted: bool = False,
) -> TaskSpec:
    """Return a legal state transition; completion requires explicit evidence."""
    if next_status not in _ALLOWED[task.status]:
        raise ValueError(f"invalid task transition: {task.status.value} -> {next_status.value}")
    if next_status is TaskStatus.AWAITING_REVIEW and not verification_passed:
        raise ValueError("verification must pass before human review")
    if next_status is TaskStatus.COMPLETED:
        if task.status is TaskStatus.VERIFYING and not verification_passed:
            raise ValueError("verification must pass before completion")
        if task.status is TaskStatus.AWAITING_REVIEW and not approval_granted:
            raise ValueError("human approval is required before completion")
        if task.approval_required and task.status is not TaskStatus.AWAITING_REVIEW:
            raise ValueError("task requires human review before completion")
    return replace(task, status=next_status)


class TaskStateStore:
    """Persist one task checkpoint as JSON using atomic replace semantics."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def save(self, task: TaskSpec) -> None:
        task.validate()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, temp_name = tempfile.mkstemp(prefix=f".{self.path.name}.", suffix=".tmp", dir=self.path.parent)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(task.to_dict(), stream, indent=2, sort_keys=True)
                stream.write("\n")
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temp_name, self.path)
        finally:
            if os.path.exists(temp_name):
                os.unlink(temp_name)

    def load(self) -> dict:
        with self.path.open(encoding="utf-8") as stream:
            return json.load(stream)
