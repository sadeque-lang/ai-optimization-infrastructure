"""Tests for bounded delegation contracts and token accounting."""
import unittest

from aiopt.automation import AgentHandoff, AgentRole, ChildTask, DelegationPlan, HandoffStatus, UsageLedger
from aiopt.automation.models import TaskSpec


def parent(**overrides):
    values = dict(task_id="parent-1", topic="ai_research", objective="Research candidate sources",
                  acceptance_criteria=("Record provenance",), budget_limit_usd=1.0,
                  allowed_tools=("read",), approval_required=True)
    values.update(overrides)
    return TaskSpec(**values)


def child(task_id="child-1", role=AgentRole.RESEARCH_SCOUT, **overrides):
    values = dict(task=TaskSpec(task_id=task_id, topic="ai_research", objective="Inspect source metadata",
                               acceptance_criteria=("Capture URL and date",), allowed_tools=("read",),
                               write_scope=(), budget_limit_usd=0.5, max_attempts=2),
                  parent_task_id="parent-1", role=role, budget_tokens=4000,
                  output_artifact="artifacts/scout.json")
    values.update(overrides)
    return ChildTask(**values)


class DelegationTests(unittest.TestCase):
    def test_valid_read_only_scout_plan(self):
        plan = DelegationPlan.create(parent(), [child()])
        self.assertEqual(plan.total_token_budget, 4000)

    def test_rejects_recursive_or_wrong_parent_identity(self):
        with self.assertRaisesRegex(ValueError, "parent_task_id"):
            DelegationPlan.create(parent(), [child(parent_task_id="other")])

    def test_supervisor_token_budget_is_explicit_and_enforced(self):
        with self.assertRaisesRegex(ValueError, "supervisor allocation"):
            DelegationPlan.create(parent(), [child()], supervisor_budget_tokens=3999)

    def test_rejects_more_than_three_children(self):
        with self.assertRaisesRegex(ValueError, "maximum concurrent"):
            DelegationPlan.create(parent(), [child("a"), child("b"), child("c"), child("d")])

    def test_research_scout_must_be_read_only(self):
        item = child(task=TaskSpec(task_id="child-1", topic="ai_research", objective="inspect",
                                  acceptance_criteria=("url",), write_scope=("docs/",)))
        with self.assertRaisesRegex(ValueError, "read-only"):
            DelegationPlan.create(parent(), [item])

    def test_rejects_retry_or_attempt_escalation(self):
        item = child(retry_count=2)
        with self.assertRaisesRegex(ValueError, "retry limit"):
            DelegationPlan.create(parent(), [item])

    def test_rejects_child_budget_over_parent(self):
        item = child(task=TaskSpec(task_id="child-1", topic="ai_research", objective="inspect",
                                  acceptance_criteria=("url",), budget_limit_usd=2.0))
        with self.assertRaisesRegex(ValueError, "USD budget"):
            DelegationPlan.create(parent(), [item])

    def test_usage_ledger_enforces_child_and_supervisor_limits(self):
        ledger = UsageLedger(budget_tokens=100)
        ledger.record(child_task_id="child-1", input_tokens=40, output_tokens=20,
                      cached_input_tokens=10, child_budget_tokens=70)
        self.assertEqual(ledger.snapshot()["total_tokens"], 60)
        with self.assertRaisesRegex(ValueError, "child token budget"):
            ledger.record(child_task_id="child-1", input_tokens=10, output_tokens=5,
                          child_budget_tokens=70)
        with self.assertRaisesRegex(ValueError, "supervisor token budget"):
            ledger.record(child_task_id="child-2", input_tokens=40, output_tokens=10)

    def test_handoff_requires_evidence_and_matching_identity(self):
        item = child()
        handoff = AgentHandoff(task_id="child-1", parent_task_id="parent-1", role=AgentRole.RESEARCH_SCOUT,
                               status=HandoffStatus.DONE, conclusion=("Found one candidate",),
                               evidence_refs=("https://example.org",), output_artifact="artifacts/scout.json")
        handoff.validate(item)
        missing = AgentHandoff(task_id="child-1", parent_task_id="parent-1", role=AgentRole.RESEARCH_SCOUT,
                               status=HandoffStatus.DONE, conclusion=("Found one candidate",),
                               evidence_refs=(), output_artifact="artifacts/scout.json")
        with self.assertRaisesRegex(ValueError, "evidence"):
            missing.validate(item)


if __name__ == "__main__":
    unittest.main()
