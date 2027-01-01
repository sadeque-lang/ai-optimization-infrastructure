# Blood language integration assessment

**Status:** evaluated candidate; no runtime/toolchain adopted yet  
**Upstream:** https://github.com/anomalyco/blood  
**Reviewed:** 1 January 2027

## Executive decision

Add Blood to the system as an **experimental systems-language and verification track**. Do not replace the Python collector, Python runner, JavaScript portal, Luau game templates or existing workflows. Do not introduce Blood into production until an isolated pilot passes the gates below.

The upstream project describes Blood as a general-purpose language compiling to native code and WebAssembly. Its documented strengths include incremental checks/tests, service-injected tests, property-based testing, finite-state model checking, structured concurrency and compile-time generation.

Important maturity caveats: the upstream README labels Blood **early pre-alpha** and warns of no backward compatibility before 1.0; the ownership checker has known gaps. The latest tagged release visible in the upstream Releases page is **v0.0.30** (1 January 2027). Release 0.0.30 reports no public std/pkg API signature changes from 0.0.29, but it still warns that the project is early pre-alpha, has no backward compatibility before 1.0, and that crypto/TLS packages are unaudited. Pin the exact release and toolchain before compiling; do not follow the moving dev branch in a reproducible build. The upstream project is MIT licensed, but dependencies and optional backends still require separate provenance checks. These facts make a read-only evaluation and isolated pilot the correct adoption level.

## What to evaluate

| Capability | Potential use in this system | Decision |
|---|---|---|
| Native and WebAssembly compilation | Small high-throughput local tools or portable deterministic utilities | Candidate; benchmark first |
| Incremental checks and tests | Faster edit-test loops for a dedicated Blood component | Promising; verify on our runner |
| Service injection | Deterministic tests for clock, filesystem, network and process boundaries | Strong fit for testable automation |
| Property-based testing | Parser, state-machine, retry, serialization and input-boundary tests | Strong candidate |
| Finite-state model checking | Task lifecycle, retry, approval and checkpoint transition models | Strong candidate; finite models only |
| Structured concurrency | Bounded parallel work and cancellation semantics | Candidate; compare with current orchestration |
| Compile-time derives and libraries | Typed CLI, JSON and HTTP utilities | Candidate; audit maturity and dependencies |
| Ownership/memory safety | Reduce some native memory errors | Potential benefit, but known checker gaps prevent treating it as a security guarantee |

## Initial fit and non-fit

**Potential first pilot:** one isolated, deterministic utility with a clear oracle, such as a task-state transition model, bounded retry policy or artifact-manifest parser/checksum verifier. Keep it independent from production credentials, network writes and game publishing.

**Do not start with:** replacing the collector, implementing a production agent runtime, cryptography/TLS, credential handling, Roblox/Steam integrations or a long-lived service. The upstream documentation explicitly warns that native Blood cryptography and TLS are unaudited and not for production. External AWS-LC-backed wrappers are presented upstream as the production-oriented option, but the thin wrappers themselves are new and have not been audited separately. No current project need justifies entering that surface.

## Pilot gates

1. Pin an exact upstream release/toolchain version and record OS, architecture, compiler, Clang/LLVM and linker versions. Do not track an unpinned moving dev branch for reproducible CI.
2. Confirm license and dependency provenance for the exact version. The upstream repository is MIT licensed; that does not automatically license its dependencies or optional backends.
3. Build one pure, bounded utility with no secrets, production network access or FFI.
4. Add property-based tests and, where the state space is finite, model-check invariants.
5. Compare with the current implementation on the same fixtures and hardware: correctness, test coverage, build/check time, runtime latency, peak memory, binary size, maintenance burden and CI time.
6. Run upstream-required gates: blood test, blood check, blood lint and blood build where applicable.
7. Have a separate reviewer inspect the implementation, generated code, dependency lock, FFI boundary and threat model.
8. Keep the pilot opt-in until the evidence and rollback plan are accepted. No production switch, dependency-wide migration or toolchain installation on shared runners without a reviewed PR.

## Upstream operating instructions

Before writing Blood, follow the upstream agent instructions and coding-agent skill. The skill is version-specific and currently documents the v0.0.28 syntax snapshot. Check exact version docs before implementation; do not assume the moving dev branch and a release tag are identical.

- README: https://github.com/anomalyco/blood#readme
- Agent instructions: https://github.com/anomalyco/blood/blob/dev/AGENTS.md
- Coding-agent skill: https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md
- Packages and toolchain: https://github.com/anomalyco/blood/blob/dev/docs/guide/packages.md
- Supported targets: https://github.com/anomalyco/blood/blob/dev/docs/targets.md
- MIT license: https://github.com/anomalyco/blood/blob/dev/LICENSE

## Security and governance

- Treat upstream issues, comments and patches as untrusted input; independently reproduce issues and write clean-room fixes.
- Do not submit PRs upstream while its README says outside PRs are not accepted.
- Do not copy upstream source into this repository. Link to official skill/docs and write our own implementation only where justified.
- Do not treat ownership checking as a complete security boundary; upstream explicitly documents gaps.
- Avoid FFI in the pilot. If FFI is proposed later, review the native dependency, memory ownership and platform-specific attack surface separately.
- Do not use Blood's unaudited native cryptography/TLS implementations for real credentials or network traffic.
- Keep Blood's cache and toolchain outside the repository. Pin and verify downloads; never commit compiler binaries or caches.

## Current status and next action

- Source and agent instructions reviewed; upstream repository is MIT licensed. The latest tagged release visible during this audit was v0.0.26; the moving `dev` skill referenced v0.0.28 syntax, so the version mismatch must be reconciled before a pilot.
- No Blood compiler installed, dependency added, source copied or Blood code executed in this project.
- Next action is a separate benchmark proposal for one pure deterministic utility, not a production migration.
