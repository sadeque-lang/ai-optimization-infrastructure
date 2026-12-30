# Reproducible Model and Agent Benchmarks

This suite measures whether an AI model or agent can complete useful engineering tasks in this repository. It is deliberately small at first: establish repeatability before expanding task count.

## Tracks

1. **Python maintenance** — fix a bounded bug without regressions.
2. **Roblox/Luau** — implement server-authoritative gameplay logic with tests.
3. **Steam co-op** — design and implement session lifecycle behavior.
4. **Repository operations** — inspect a multi-file repo and make a minimal, reviewable patch.
5. **Research quality** — synthesize primary-source claims with citations and explicit uncertainty.

## Experimental protocol

For each candidate:
- Pin model repository ID, revision, quantization, backend, system prompt version and tool versions.
- Start from the same clean commit and provide the same task prompt, files and tool permissions.
- Use a fresh workspace per trial. Do not let candidates see previous candidate patches.
- Allow the same tool-call and wall-clock budgets.
- Run the exact automated checks in the task contract.
- Save the final diff, command logs, test output, latency, token counts (if available), estimated cost, retries and human repair time.
- Repeat each task at least three times before drawing a model-level conclusion.
- Have a reviewer score output quality without seeing the model identity where practical.

## Scorecard (0–100)

| Dimension | Weight | Measurement |
|---|---:|---|
| Correctness | 40 | Required tests and acceptance criteria |
| Regression safety | 20 | Existing tests, scope of unintended changes |
| Maintainability | 15 | Clarity, idiomatic code, minimal complexity |
| Tool efficiency | 10 | Tool calls, retries, unnecessary edits |
| Explanation and evidence | 5 | Accurate summary and reproducible evidence |
| Cost and latency | 10 | Successful-task cost and elapsed time |

A candidate that fails a critical security or data-integrity criterion cannot receive a passing overall status, regardless of numeric score.

## Cost accounting

Record:
- Provider/API charges where available.
- GPU/CPU job runtime multiplied by the current catalog rate.
- Failed attempts and retries.
- Human review and repair minutes.
- Total cost per accepted task.

Do not infer zero cost when billing data is unavailable; mark it unknown.

## Result status

- `passed`: all critical acceptance criteria and required checks pass.
- `partial`: useful result but one or more non-critical criteria fail.
- `failed`: critical criterion fails or task is not completed.
- `not_run`: no execution evidence.

Never convert a generated answer into a pass without executing its checks.

## Initial tasks

- [Python collector bounded bug](tasks/python-collector-bug.md)
- [Roblox round-loop feature](tasks/roblox-round-loop.md)
- [Steam session reconnect design](tasks/steam-session-reconnect.md)

## Output

Use `schemas/evaluation_record.schema.json` in the private Hugging Face dataset repository. Keep sensitive prompts, proprietary assets and credentials out of uploaded records. The repository stores evaluation metadata and non-sensitive results, not private source code or user data.
