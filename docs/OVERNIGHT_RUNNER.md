# Overnight runner

The repository includes `tools/overnight_runner.py`, a bounded task-queue runner for Claude Code CLI.

## Important provider distinction

The original two-provider draft was not actually autonomous on the OpenAI path: it called the Responses API without tools and only appended generated text to a report. That cannot edit the repository, run tests, or enforce queue completion. This implementation therefore supports Claude Code CLI only. An OpenAI-compatible agent adapter needs an explicitly configured tool bridge and must be evaluated separately before it can safely modify files.

## Setup

1. Install and authenticate Claude Code CLI on the machine that will remain powered on.
2. Clone this repository and open a terminal in the repository root.
3. Copy `tools/tasks_queue.example.md` to `tools/tasks_queue.md` and edit the queue.
4. Run a dry-run first:

```bash
python tools/overnight_runner.py --dry-run
```

5. Start the bounded run:

```bash
# macOS
caffeinate -i python3 tools/overnight_runner.py

# Linux
python3 tools/overnight_runner.py

# Windows PowerShell
py tools/overnight_runner.py
```

## Limits and safety

- One unchecked queue item per invocation.
- 12 iterations maximum; 30-minute pause between runs.
- 30-minute timeout per model invocation.
- Claude CLI per-run budget cap defaults to USD 2.00. With 12 runs, the theoretical maximum is USD 24.00; lower the cap or run count if that is not acceptable.
- A process lock prevents two runner instances from working the same queue concurrently.
- Tool permissions are restricted to repository file operations and selected read/test commands.
- No force push, destructive shell commands, game publishing, account changes or paid cloud jobs.
- Logs are written to `tools/overnight.log`; runtime queue/status/report files are created beside the runner and should not be committed if they contain private notes.
- The runner does not run in the background after this ChatGPT conversation ends. It must be started on a machine you control and kept running there.

## Current execution prerequisites

At the time this runner was prepared, the execution environment did not have the `claude` executable and had no `OPENAI_API_KEY`. Therefore the model-driven overnight loop could not be started here. The runner's dry-run and local repository checks were performed; no model calls or paid model spend occurred.
