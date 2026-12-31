"""Offline tests for the shared automation control plane."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from aiopt.automation import RiskLevel, TaskSpec, TaskStateStore, TaskStatus, TopicRouter, transition


def task(**overrides) -> TaskSpec:
    values = {
        "task_id": "test-001",
        "topic": "ai_research",
        "objective": "Create a source-linked research digest",
        "acceptance_criteria": ("Every item has a source URL", "Output validates"),
        "allowed_tools": ("read_research_snapshot",),
        "write_scope": ("reports/",),
        "budget_limit_usd": 0.0,
        "timeout_seconds": 120,
        "max_attempts": 2,
        "risk_level": RiskLevel.LOW,
        "approval_required": True,
    }
    values.update(overrides)
    return TaskSpec(**values)


class TaskContractTests(unittest.TestCase):
    def test_valid_task_contract(self):
        task().validate()

    def test_rejects_empty_objective(self):
        with self.assertRaisesRegex(ValueError, "objective"):
            task(objective=" ").validate()

    def test_rejects_missing_acceptance_criteria(self):
        with self.assertRaisesRegex(ValueError, "acceptance"):
            task(acceptance_criteria=()).validate()

    def test_rejects_negative_budget_and_zero_timeout(self):
        with self.assertRaises(ValueError):
            task(budget_limit_usd=-0.01).validate()
        with self.assertRaises(ValueError):
            task(timeout_seconds=0).validate()

    def test_high_risk_requires_approval(self):
        with self.assertRaisesRegex(ValueError, "human approval"):
            task(risk_level=RiskLevel.HIGH, approval_required=False).validate()


class RouterTests(unittest.TestCase):
    def test_routes_registered_topics_deterministically(self):
        router = TopicRouter()
        self.assertEqual(router.route(" AI_RESEARCH ").adapter, "research")
        self.assertEqual(router.route("roblox").adapter, "roblox")
        self.assertEqual(router.topics, ("ai_research", "computer_vision", "platform", "roblox", "steam"))

    def test_unknown_topic_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "unsupported topic"):
            TopicRouter().route("unknown")


class StateTests(unittest.TestCase):
    def test_legal_transitions_and_review_gate(self):
        current = task()
        for status in (TaskStatus.VALIDATED, TaskStatus.PLANNED, TaskStatus.RUNNING,
                       TaskStatus.VERIFYING, TaskStatus.AWAITING_REVIEW, TaskStatus.COMPLETED):
            current = transition(current, status, verification_passed=(status is TaskStatus.AWAITING_REVIEW), approval_granted=(status is TaskStatus.COMPLETED))
        self.assertEqual(current.status, TaskStatus.COMPLETED)

    def test_invalid_transition_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "invalid task transition"):
            transition(task(), TaskStatus.COMPLETED)

    def test_failed_verification_cannot_be_marked_completed(self):
        current = task(approval_required=False)
        current = transition(current, TaskStatus.VALIDATED)
        current = transition(current, TaskStatus.PLANNED)
        current = transition(current, TaskStatus.RUNNING)
        current = transition(current, TaskStatus.VERIFYING)
        with self.assertRaisesRegex(ValueError, "verification must pass"):
            transition(current, TaskStatus.COMPLETED)

    def test_verified_low_risk_task_can_complete_without_review(self):
        current = task(approval_required=False)
        for status in (TaskStatus.VALIDATED, TaskStatus.PLANNED, TaskStatus.RUNNING, TaskStatus.VERIFYING):
            current = transition(current, status)
        current = transition(current, TaskStatus.COMPLETED, verification_passed=True)
        self.assertEqual(current.status, TaskStatus.COMPLETED)

    def test_state_checkpoint_round_trip(self):
        current = transition(task(), TaskStatus.VALIDATED)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state" / "task.json"
            store = TaskStateStore(path)
            store.save(current)
            loaded = store.load()
            self.assertEqual(loaded["task_id"], "test-001")
            self.assertEqual(loaded["status"], "validated")
            self.assertEqual(loaded["allowed_tools"], ["read_research_snapshot"])


if __name__ == "__main__":
    unittest.main()
