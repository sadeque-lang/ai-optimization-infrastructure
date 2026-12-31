# Evaluation Run Record

Copy this file for each candidate/trial. Use the JSON Schema in the private Hugging Face evaluation registry for machine-readable records.

## Identity

- Record ID:
- Task ID:
- Commit under test:
- Date/time (UTC):
- Model repository and exact revision:
- Quantization:
- Inference backend/provider:
- System prompt version:
- Tool permissions and tool versions:

## Runtime

- Hardware:
- Start/end time:
- Wall-clock duration:
- Input/output tokens (if available):
- Provider or compute cost (USD):
- Retry count:
- Human review/repair time:

## Checks

| Check | Result (pass/fail/skipped/not run) | Evidence / artifact |
|---|---|---|
| Task acceptance criteria | | |
| Unit tests | | |
| Static analysis | | |
| Build/export | | |
| Security review | | |
| Regression review | | |

## Score

| Dimension | Weight | Score (0–100) | Notes |
|---|---:|---|
| Correctness | 40 | | |
| Regression safety | 20 | | |
| Maintainability | 15 | | |
| Tool efficiency | 10 | | |
| Explanation and evidence | 5 | | |
| Cost and latency | 10 | | |
| **Weighted total** | **100** | | |

## Outcome

- Status: passed / partial / failed / not_run
- Critical acceptance criteria failed:
- Reviewer:
- Human review: approved / rejected / pending / not_required
- Summary:
- Remaining limitations:

Do not mark a task as passed without execution evidence. If cost data is unavailable, write unknown; never silently record zero.
