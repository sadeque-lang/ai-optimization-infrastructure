# OpenAI overnight runner

Status: merged. The first bounded hosted Responses API smoke succeeded on GPT-6 Luna using the GitHub Actions secret.

## GitHub Actions setup

1. Add a repository Actions secret named `OPENAI_API_KEY`.
2. Merge the implementation branch into the default branch.
3. Open Actions → OpenAI bounded repository runner → Run workflow.
4. Enter one bounded task. The default task reviews collector reliability.
5. Inspect the uploaded `openai-runner-review-*` artifact. Changes are not automatically committed or merged.

The workflow is manual-only, uses `gpt-6-luna`, has read-only GitHub token permissions and does not deploy. It uploads a patch and status file for review.

## Local setup

```bash
python -m pip install -e '.[openai]'
# PowerShell: $env:OPENAI_API_KEY = '...'
# macOS/Linux: export OPENAI_API_KEY='...'
python tools/openai_overnight_runner.py --task 'Review collector retry behavior and add a regression test.'
```

Never put the key in source files, prompts, task text, logs or chat. The runner reads it only from the process environment.

## Tool allowlist

- `read_file(path)`: read bounded UTF-8 text inside the repository.
- `apply_patch(unified_diff)`: validate and apply a small text-only unified diff.
- `run_check(check_id)`: execute only `compile`, `tests` or `json-config` fixed checks.
- `git_diff()`: return a bounded text diff.

The runner rejects absolute/traversal paths, symlinks, binary patches, deletions, renames, credential-like files and changes to CI workflow/dependency policy. It requires a clean working tree. Subprocess commands are fixed and time-bounded. No arbitrary shell, network, package installation, credential reads, deployment, publishing, auto-commit or merge is exposed.

## Execution limits

The workflow caps each response at 1,500 output tokens, six model turns, 12 tool calls, 30,000 reported total tokens and 30 minutes per job. Token ceilings are not a guaranteed USD spend cap; monitor API billing and usage separately. The workflow is manual-only. No automatic schedule is enabled.

## Verification and status

Seven focused safety tests pass for path handling, patch validation and fixed-check allowlisting. One hosted smoke run successfully authenticated with GPT-6 Luna, invoked the allowlisted read_file tool, returned a two-bullet summary and uploaded an artifact with an empty patch. The test made no repository edits. The official manual workflow remains manual-only and has not been directly dispatched; the smoke validates the runner code and key/model/tool-call path, not long-running coding-task quality.

## References

- https://developers.openai.com/api/docs/guides/migrate-to-responses
- https://developers.openai.com/api/docs/guides/function-calling
- https://developers.openai.com/api/docs/guides/tools
- https://developers.openai.com/api/docs/quickstart
