# Research Collector Adapter Status

Last reviewed: 2027-01-01

| Adapter | Status | Notes |
|---|---|---|
| RSS / Atom | Implemented | Per-feed batch labels and item caps; SQLite deduplication, atomic CSV export and Markdown digests. |
| arXiv API | Implemented | Public Atom API queries from config; failures are logged without stopping other sources. |
| GitHub repository search | Implemented; Batch 1 query corrected in PR | Public repository search API; optional GITHUB_TOKEN improves authenticated rate limits. Historical 422 cause confirmed: old workflow commit `3887525bd54485c77ff5b449b0c6517d5514b0c6` used qualifier-only OR expressions in batches 2–5; replaying all four exact queries returned HTTP 422. Current main already splits those four batches. The exact Batch 1 outcome in the historical run is not verifiable from retained request logs; replay of the configured mixed OR form returns HTTP 422. This PR splits it into three independent queries and tests that no configured query uses qualifier-only OR syntax. |
| Roblox / Steam topic discovery | Filtered hosted run passed | Main run 53027876263 discovered 72 raw candidates, excluded 15 obvious noise records (7 exploit/executor/cheating, 6 employment listings, 2 Steam account/achievement automation), and inserted 54 records. Artifact 18354334191 uploaded; remaining rows are unverified candidates (23 Roblox, 31 Steam). |
| YouTube | Not implemented | Explicitly disabled in config; do not assume channel collection occurs. |
| Instagram | Manual source intake only; no collector adapter | The Aiden Johnston profile remains non-enumerable. Six relevant public transcript pages were reviewed at text level; one additional day-147 post is metadata-only. No original video media was watched, and this is not a complete account audit. No scraping, login automation or cookie use. See [partial analysis](AIDEN_JOHNSTON_VIDEO_ANALYSIS_2027-01-01.md). |
| Google News RSS | Not implemented | Candidate future adapter; aggregator results require canonical-source resolution. |

### Scheduled run verification — 1 January 2027

- Nightly research collection run [53034133568](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53034133568) completed successfully with `event=schedule` on main.
- Automatic review bundle run [53034302982](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53034302982) completed successfully and uploaded `research-review-53034302982` (83,901 bytes). This verifies the scheduled AI research collector-to-review handoff.
- The separate Roblox/Steam topic collection and review handoff also passed: runs [53027876263](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027876263) and [53027986777](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027986777). The review manifest contains 54 `candidate_unverified` records (23 Roblox, 31 Steam); proposed tasks have no allowed tools and require human approval.

## Research intelligence adapter

- Implemented in `src/aiopt/automation/research.py`.
- Reads collector SQLite snapshots in read-only mode.
- Routes candidates deterministically to AI research, Computer Vision, Roblox, Steam/co-op, or platform topics.
- Preserves source URL, publisher, collection date, discovery signals, and candidate status.
- Writes a Markdown review queue, JSON candidate snapshot, and JSONL proposed review tasks to a separate output directory.
- Proposed tasks have no allowed tools and require human approval.
- A real collector snapshot validation loaded 140 rows from artifact `18292808191` (workflow run `52877449348`). Topic counts: 106 AI research, 28 Computer Vision, 4 platform, 2 Steam/co-op, 0 Roblox. The SQLite row count and SHA-256 were unchanged. All candidates remain `candidate_unverified`.
- Four adapter unit-test scenarios passed in the local snapshot validation.

## Collector-to-review automation

- Manual workflow: `.github/workflows/research-review.yml`.
- CLI: `tools/research_review_adapter.py`.
- A successful main-branch collector run automatically triggers the workflow; a manual dispatch can replay any successful run with an unexpired snapshot artifact. The workflow downloads `research-snapshot-<run_id>`, runs the adapter, and uploads a separate `research-review-<review_run_id>` artifact.
- Permissions are limited to `contents: read` and `actions: read`; no repository writes or model/API calls.
- Output includes Markdown review queue, JSON candidates, JSONL proposed review tasks, a summary JSON, and a provenance manifest with source/output SHA-256 checksums.
- Unit coverage is in `tests/test_research_review_cli.py`.
- First hosted handoff attempt 53026996834 exposed the missing output-directory issue. After PR #73 added mkdir -p reports/research-review, run 53027986777 completed successfully and uploaded review artifact 18355577145 (15,305 bytes; SHA-256 86a661b6185f5eae6e2de16e07236e27ad303e15cc2c50937cbda305fa10f343). The manifest records 54 candidate_unverified rows: 23 Roblox and 31 Steam; the SQLite source is read-only. All 54 proposed review tasks have no allowed tools and require approval.

See [RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md](RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md) and [RESEARCH_REVIEW_PIPELINE.md](RESEARCH_REVIEW_PIPELINE.md).

## Evidence and safety

Evidence tiers and scores are lexical discovery heuristics, not source verification. They do not establish peer review, reproducibility, rights, or factual accuracy. They do not promote trust. Preserve source metadata and inspect claims before promoting them into the verified-source catalogue.

Do not bypass paywalls, logins, robots restrictions, platform controls, or terms. Prefer official APIs and public RSS/Atom endpoints. Never commit cookies or tokens. Use GitHub Actions secrets for optional GITHUB_TOKEN.

## Next

1. Keep the weekly Roblox/Steam topic collection and review handoff healthy; the first filtered hosted run and review bundle have passed.
2. Add a run manifest with artifact/run/adapter commit identifiers and output checksums.
3. Apply GitHub star/activity lanes and rate-limit-aware pacing.
4. Add a claim verification ledger with URL, retrieval date, evidence excerpt, reviewer and status.
5. Add canonical-source resolution for syndication.
6. Evaluate YouTube only through an appropriate official/public API strategy.
7. Review creator-supplied/publicly accessible video files through the documented manual intake process; do not add an Instagram scraper or login automation.


### GitHub query syntax regression

The query `topic:ai-agents OR topic:langgraph OR "context engineering"` was rejected by GitHub with HTTP 422 because logical operators apply to text terms, not topic qualifiers. Batch 1 now runs `topic:ai-agents`, `topic:langgraph`, and `"context engineering"` independently. The change is guarded by `test_github_config_splits_qualifier_or_query`; rerun the collector to verify the whole adapter, since prior logs did not preserve all four 422 request bodies.


### Confirmed historical GitHub 422 root cause

The scheduled run's four warnings were Batch 2 (Inference & Local Serving), Batch 3 (Training, Kernels & RL), Batch 4 (AI Coding & MCP), and Batch 5 (RAG, Evals & LLMOps). The exact config at the run's older commit used OR between topic qualifiers in each batch. Replaying all four exact queries returns HTTP 422 with GitHub's validation message that logical operators apply to text, not qualifiers. Current main already separates those queries. The retained historical logs do not establish Batch 1's actual response. A replay of the configured mixed OR form returns HTTP 422, so this PR splits it into three individual queries. A new collector run remains necessary to validate the full current workflow.


## Initial Roblox / Steam source verification — 1 January 2027

Ten discovery candidates received a metadata/README/license/release check. The [shortlist report](ROBLOX_STEAM_VERIFIED_CANDIDATES_2027-01-01.md) records the evidence and adoption gates. Priority evaluation leads are RoDev Architect (MIT Codex skill), Friendslop Template (MIT/Godot ENet), How to Zombie (MIT/GodotSteam) and steamship (MIT OR Apache-2.0/SteamCMD deployment). Renium is technically relevant but AGPL-3.0 requires a licensing gate. StudioForge and ZeroDev are proprietary products; Alien: Isolation Co-op has no detected license and is early alpha. MERIDIAN and Roblox Project Foundation also have no license detected. No candidate was installed, cloned, executed, benchmarked or adopted.


## Fresh verification — 2 January 2027

- Latest observed scheduled AI collection: [53195616730](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195616730), scheduled event on main, completed successfully. Snapshot artifact `research-snapshot-53195616730` is 108,095 bytes.
- Automatic collector-to-review handoff: [53195783455](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195783455), completed successfully. Review artifact `research-review-53195783455` is 89,305 bytes and remains review-only.
- The separate Roblox/Steam topic workflow's latest specifically verified snapshot remains the 54-candidate run [53027876263](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027876263), with review [53027986777](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027986777). The recent Actions window inspected on 2 January did not contain a newer topic-research run. Do not describe those 54 records as a fresh 2 January collection or verified projects.
- YouTube and Instagram remain disabled/not implemented as collectors. Steam sales/partner analytics and Roblox analytics are not implemented.
- The latest AI snapshot and review artifacts are execution evidence, not claim-level verification. Candidate status is unchanged until human/source review.


### Follow-up Roblox / Steam source verification — 2 January 2027

Four additional candidates received a GitHub repository metadata, default-branch README, license-field and latest-release check. New leads: [BloxForge](https://github.com/princeofscale/bloxforge) (MIT, local Studio MCP bridge; inspect security/freshness), [Godot Multiplayer Starter](https://github.com/CodingQuests/godot-multiplayer-starter) (MIT, server-authoritative ENet plus bot/lag tests), [Roblox official Studio Agent Plugin](https://github.com/Roblox/roblox-studio-agent-plugin) (MIT, preferred first Roblox integration path), and [game-ci/steam-deploy](https://github.com/game-ci/steam-deploy) (MIT, SteamPipe deployment reference requiring partner access and dedicated build account). See [updated candidate review](ROBLOX_STEAM_VERIFIED_CANDIDATES_2027-01-01.md). These remain source-level candidates only; none was cloned, installed, executed, benchmarked or adopted. This manual review does not replace the pending fresh topic-collector run.


### Topic query expansion — 2 January 2027

Added focused GitHub search phrases `Roblox MCP`, `GodotSteam` and `Steam P2P` to improve recall for AI Studio bridges and co-op networking integrations. The config remains discovery-only and candidates remain unverified. A merge-triggered hosted run is required to validate the new lanes and produce a fresh artifact.


### Fresh topic collection and precision review — 2 January 2027

- Expanded-query collector run [53293528649](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293528649) completed successfully from main commit `4e1e63d55bd1e5353552b27dfbb4226b45bfb1da`. Snapshot artifact `research-snapshot-53293528649` (26,246 bytes; SHA-256 `15204360c970bea796ba2edf749715409c85c494aef1c49e39fb2f536a242428`).
- Automatic review handoff [53293618477](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293618477) completed and uploaded `research-review-53293618477` (22,067 bytes; SHA-256 `f23448a538014901eaf140bfa343407037974d4f1d20b33de9da3c07a44bd4d4`). The manifest records 81 unverified candidates: 31 Roblox, 48 Steam, and 2 AI research. The AI-research misclassification is due to `GodotSteam` not matching a word-boundary `steam` rule; this is being corrected.
- Snapshot review identified clear noise missed by the prior filter: executor/cheat scripts, an aim-trainer script, browser userscripts, GTA VI mods and unrelated script-free repositories. A precision-filter patch adds regression cases; it does not promote remaining candidates to verified status.
- The new run is a fresh hosted snapshot, unlike the older 54-candidate artifact. All 81 rows are still unverified and the proposed tasks have no allowed tools and require human approval.


### Second-wave source review — 2 January 2027

Five current candidates received source-level checks and were added as ledger IDs 123–126 plus a cross-reference to the previously reviewed Godot Multiplayer Starter. New findings: studstax is MIT but Claude-specific and explicitly early/unproven with Studio; Roblue has no detected license and remains external-product-only; Godot Online & WebRTC Voice Chat is MIT but bundles native GodotSteam/TwoVoIP binaries requiring separate license/security review; Edgegap's GodotSteam server sample is MIT and documents Steam ticket-auth tests, still publisher-reported. No repository was installed or adopted. See the second-wave section of the [candidate report](ROBLOX_STEAM_VERIFIED_CANDIDATES_2027-01-01.md).


### Filtered follow-up run — 2 January 2027

- After adding focused Roblox MCP/GodotSteam/Steam P2P queries and correcting the precision filter, collector run [53293874067](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293874067) passed on main commit `d7612f2797b51455b7eb3c07e65bb0ec6b394b90`. Snapshot artifact `research-snapshot-53293874067` (24,530 bytes; SHA-256 `02bba8a5f937baa97e66fbc5eaa68d2d2dd07dc46e5bc3be0ed52161a8952a50`).
- Automatic review [53293975886](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293975886) passed and uploaded `research-review-53293975886` (20,578 bytes; SHA-256 `01bcfd8afc0c4ff13c023decf2275fa46a54c5f0902b5241c86a6721f18406d7`). The manifest records 76 candidates: 25 Roblox, 51 Steam, all `candidate_unverified`; source database read-only. The 5 obvious exploit/unrelated noise items were removed and the two GodotSteam repositories now route to Steam.
- This improves topic classification and reduces noise but does not validate all 76 leads. Manual source review has now added four candidates from the snapshot to the source register; the rest require triage. No candidate has been installed/adopted.
