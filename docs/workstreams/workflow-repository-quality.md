# Branch scope: repository quality gates

Owner: repository-wide Python/config checks.

Owned paths: `.github/workflows/quality.yml`, `pyproject.toml`, Python tests and repository-wide CI documentation.

Contract: compile, unit tests and JSON validation on push/PR. Do not cancel in-progress runs solely because another commit was pushed; report a clear test result.