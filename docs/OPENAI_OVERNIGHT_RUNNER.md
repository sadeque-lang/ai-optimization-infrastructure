# OpenAI overnight runner: implementation contract

Status: design contract; the OpenAI runner is not yet implemented or live-tested.

## Why this is separate from the Claude runner

`tools/overnight_runner.py` currently invokes Claude Code CLI only. Do not infer OpenAI support from the repository having the OpenAI Python SDK or from an older prototype that only generated text. The OpenAI runner should be a separate adapter using the OpenAI Responses API and host-executed function tools.

## API integration

Use the current OpenAI Python SDK and Responses API. Implement the standard function-call cycle:

1. Send one queue task, repository context and a strict tool schema to the model.
2. Inspect typed response output items and accept only known function names.
3. Parse and validate each argument against the local schema again.
4. Execute the local function with host-enforced constraints.
5. Return each tool result against the original `call_id`.
6. Continue until a final response, refusal, incomplete response or hard limit is reached.

Do not assume that function calling itself executes local code. The runner owns the execution loop and every permission check.

## Initial tool allowlist

- `read_file(path)`: read UTF-8 text beneath the repository root; reject absolute paths, traversal, symlinks escaping the root and oversized files.
- `propose_patch(path, unified_diff)`: validate patch target and size; do not permit binary changes or paths outside the repository.
- `apply_patch(path, unified_diff)`: apply only a previously validated patch, using a clean per-task worktree and recording the pre/post blob hashes.
- `run_check(check_id)`: execute a fixed command selected from a local allowlist (compile, unit tests, lint, typecheck or build); never accept arbitrary shell text.
- `git_diff()`: return a bounded diff for review.

Do not expose arbitrary shell, network access, credential access, package installation, deployment, publishing, force-push or destructive file operations.

## Run controls

- One task per iteration; capture the exact task identity before calling the model.
- Default to a maximum of 12 tasks per session, 30 minutes per task, a small explicit USD ceiling, and a hard cap on model turns and function calls.
- Bound every subprocess with a timeout; bound stdout/stderr and tool output.
- Use an exclusive process lock and an atomic queue update.
- Stop if the queue does not change by exactly one completed/blocked task.
- Permit at most one repair cycle, then block with evidence.
- Never auto-merge, publish, change account permissions or spend on cloud infrastructure.

## Verification and audit log

A task is complete only when the required checks pass and the final diff is recorded. Store task ID, model ID, response/request identifiers where available, timestamps, token usage, cost (or explicitly unknown), tool names and validated arguments, check commands/exit codes, diff hash and outcome. Do not log secrets or full environment dumps.

## Configuration

Read the API key from `OPENAI_API_KEY` in the local process environment. Do not put it in JSON config, task files, prompts, GitHub Actions YAML, logs or committed files. Fail fast before queue mutation if the key is missing.

## Live status

No OpenAI request has been made from the current environment because `OPENAI_API_KEY` is absent. The existing runner remains Claude-only. This document is an implementation contract, not a claim of a running OpenAI agent.

## References

- https://developers.openai.com/api/docs/guides/migrate-to-responses
- https://developers.openai.com/api/docs/guides/function-calling
- https://developers.openai.com/api/docs/guides/tools
- https://developers.openai.com/api/docs/quickstart
