# OpenAI runner operations and acceptance

## Current runner boundary

`tools/openai_overnight_runner.py` uses the Responses API with four allowlisted tools: `read_file`, `apply_patch`, `run_check`, and `git_diff`. It rejects sensitive reads, traversal, symlinks, deletion, workflow edits, dependency-policy edits and writes outside `src/`, `tests/` and `docs/`. It cannot commit, merge, deploy, publish or perform arbitrary shell/network operations.

Budgets are at most six Responses API requests, twelve tool calls, 30,000 total tokens and one task attempt. The sixth response may not trigger a seventh billable request. Provider-reported input/output/cached tokens are recorded.

## Completion gate

A proposed patch is not marked ready unless a full test-suite check returns an explicit `{"check":"tests","passed":true}` result after the last patch. Tests run from a credential-free copy of the workspace inside bubblewrap with a new PID namespace, network namespace isolation, a restricted read-only system filesystem and a writable temporary workspace. The sandbox is required; if bubblewrap is missing or cannot initialize, the check fails closed. The copy uses the same sensitive-path policy as read_file/apply_patch and excludes all matching credential filenames, directories and suffixes, plus .git, workflow files and virtual environments. Any later patch invalidates the prior test result. The task ends in `awaiting_review`; human approval is required. No commit or merge is performed by the runner.

## Hosted execution

Workflow: [OpenAI bounded repository runner](../../.github/workflows/openai-runner.yml). It is manual-dispatch only and uploads a patch/status artifact even when the runner fails. The previous hosted smoke test proved authentication and one allowlisted read-file call only. A complete hosted coding task has not yet been observed.

## Acceptance checklist for the first real task

1. Use a low-risk documentation or test-only task with a clear acceptance condition.
2. Inspect the run log and patch/status artifact.
3. Confirm tool calls and token counts are within budget.
4. Confirm the final full test-suite result is true and occurs after the final patch.
5. Inspect the diff for write-scope violations and accidental changes.
6. Keep the artifact unmerged until human review; never infer deployment.

## Mocked integration coverage

The unit tests simulate the Responses API loop without making network requests or spending API credits. They prove that a bounded run reaches `awaiting_review` only after a successful full test run, and that a later patch invalidates test success. This is not a substitute for the first hosted API run.
