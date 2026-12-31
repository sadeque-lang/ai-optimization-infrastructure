# Isolated Research Scout Runtime

**Status:** deterministic subprocess pilot; not a provider-backed LLM subagent or hardened OS sandbox.

## Execution

`aiopt.automation.scout.run_research_scout` launches one standard-library-only worker using Python isolated mode (`-I`). The child receives a bounded JSON batch on stdin, runs in a fresh temporary working directory, and returns structured JSON on stdout. Its environment is reduced to the executable path and encoding controls; API-key variables are not forwarded. The worker has no network client, model SDK, repository write API, or task-spawning interface.

The parent validates the response schema and trust state, then persists `research_scout_handoff.json` with input/output SHA-256 hashes and measured process telemetry.

## Scope and safety

- Read-only with respect to the collector database and repository source files.
- Maximum 500 candidates, 2 MB serialized input, and 300-second timeout.
- One child process per invocation; no recursive spawn or retry.
- Checks HTTPS URL shape and presence of title, publisher, and collection date.
- All outputs remain `candidate_unverified`; this is metadata triage, not factual verification.
- Temporary child working directory is removed after completion.

**Isolation limitation:** a subprocess and Python isolated mode are not an OS sandbox. They do not provide a robust network/filesystem syscall boundary against malicious code. The worker is deliberately fixed, standard-library-only code, but deployments processing hostile workloads should run it inside a restricted container or OS sandbox.

## Telemetry

Persisted metrics include candidate count, input/output bytes, wall time, process invocations, and tool calls. Provider token counts and USD cost are `null` because this deterministic worker makes no provider call. Do not report these as zero-cost LLM tokens or claim token savings. Compare with a provider-backed scout only after an approved provider adapter exists and records actual provider usage.

## Run

```bash
PYTHONPATH=src python -c "from aiopt.automation.research import load_candidates; from aiopt.automation.scout import run_research_scout; print(run_research_scout(load_candidates('data/research/research.sqlite3'), 'reports/scout'))"
python -m unittest discover -s tests -v
```
