# OpenAI bounded repository runner

Status: bounded prototype; the shared task contract and patch-scope enforcement are now integrated on the hardening branch. A full hosted coding-task run remains unverified.

## Hosted workflow

The GitHub Actions workflow is manual-only. It reads `OPENAI_API_KEY` from the repository Actions secret, uses `gpt-6-luna`, and uploads a patch/status artifact for review. It does not commit, push, merge, deploy, or publish changes.

The workflow's one-off API smoke successfully authenticated, invoked the allowlisted `read_file` tool, and uploaded an empty patch artifact. That smoke did not perform a coding task. Run the official workflow only with a bounded task and inspect the artifact before considering any change for a PR.

## Shared task contract and boundaries

The runner now creates and validates an `aiopt.automation.TaskSpec` before making an API request. The contract declares:
- one task identifier derived from the task text;
- the platform topic and explicit objective;
- acceptance criteria for inspection, scope, safety, and verification;
- the four allowed tools;
- a write scope limited to `src/`, `tests/`, and `docs/`;
- one attempt, a 30-minute task timeout declaration, and human review required.

Patch application rejects paths outside that write scope. Workflow files, dependency-policy files, sensitive files, binary patches, deletions, renames, mode changes, absolute/traversal paths, and symlinks are rejected. Reads of common credential files and key/certificate formats are blocked. The tool bridge does not expose arbitrary shell, network, environment access, package installation, deployment, publishing, commit, or merge operations.

The declared TaskSpec budget field is metadata, not an enforced USD spending cap. The runner has token and call ceilings, but actual cost must still be monitored in API usage/billing. Human approval remains a repository governance step: the runner only produces a review artifact.

## Execution limits

- 6 model turns maximum.
- 12 tool calls maximum.
- 1,500 output tokens per model response.
- 30,000 reported total tokens maximum.
- OpenAI client timeout: 60 seconds, one retry.
- Fixed check subprocess timeout: 180 seconds.
- GitHub Actions job timeout: 30 minutes.

These are workload ceilings, not a guaranteed USD budget cap.

## Fixed tool allowlist

- `read_file(path)`: read bounded, non-sensitive UTF-8 repository files.
- `apply_patch(unified_diff)`: validate and apply a text-only patch inside the task write scope.
- `run_check(check_id)`: run only `compile`, `tests`, or `json-config`.
- `git_diff()`: return the bounded current diff.

The runner requires a clean checkout. It will not report a review-ready result unless the full fixed test suite has passed after the most recent applied patch; applying another patch invalidates the previous test result. The task state advances only to `awaiting_review`, never `completed`. Checks execute with a reduced environment that does not include the OpenAI API key.

## Verification status

The original implementation included seven focused safety tests. The hardening work adds tests for sensitive-file read rejection, patch-scope enforcement, sensitive patch rejection, and strict test-result parsing. The verification gate requires a successful `tests` check after the final patch; compile-only or a model's own claim is insufficient. Hosted CI must pass before merge. The first full coding-task execution through the official manual workflow remains pending; do not describe the runner as a proven autonomous coding system until a real patch, test results, and artifact have been independently reviewed.

## References

- https://developers.openai.com/api/docs/guides/migrate-to-responses
- https://developers.openai.com/api/docs/guides/function-calling
- https://developers.openai.com/api/docs/guides/tools
- https://developers.openai.com/api/docs/quickstart


## Context-budget hardening — 2 January 2027

The manual run #53296558271 stopped with `supervisor token budget exceeded`. Source inspection confirms that exact error string is raised by this repository's `UsageLedger.record()` when accumulated provider-reported input + output tokens exceed the runner's 30,000-token ledger. It is therefore not evidence of a separate hosted supervisor quota. The run did not emit per-turn usage telemetry before the exception, so the exact turn and token totals are not recoverable from the artifact. Do not repeat the earlier diagnosis that an external supervisor budget was confirmed.

The configured model `gpt-6-luna` is listed in the current OpenAI API model catalogue. This run is not evidence of model-not-found or API-key authentication failure; GitHub logs show secret injection and runner startup.

This hardening change:
- caps file reads and tool-result text at 5,000 characters (previously 12,000);
- caps task text at 3,000 characters (previously 8,000);
- reduces response output to 900 tokens, model turns to 4 and tool calls to 8;
- sends a compact task contract rather than serializing the full TaskSpec and repository path into the first request;
- prints per-turn provider usage and projected ledger total before enforcing the 30,000-token ceiling.

Local repository tests: 136 passed. This validates deterministic code and safety tests only. The provider-backed run after these changes is still pending. First dispatch a compact read-only smoke that reads one small file and runs the fixed test check; then attempt one narrowly scoped edit and review its artifact. Never auto-merge.


The workflow's default manual-dispatch task is now a read-only smoke: read `README.md`, report its title/first heading, and run the fixed test check without modifying files. Use this as the first post-hardening provider run. Only after it completes and its usage artifact is inspected should a one-file coding task be dispatched.
