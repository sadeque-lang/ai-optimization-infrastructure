# Branch scope: OpenAI bounded runner

Owner: OpenAI API repository-task runner.

Owned paths: `.github/workflows/openai-runner.yml`, `tools/openai_overnight_runner.py`, runner tests, `docs/OPENAI_OVERNIGHT_RUNNER.md`.

Contract: manual dispatch only; API key from GitHub Actions secret; fixed allowlist; bounded read/patch/check tools; artifacts only; no arbitrary shell, credential access, commit, merge, deployment or publishing.

Integration: verify API auth and hosted function-call flow before enabling broader use. API usage costs are separate from CI compute.