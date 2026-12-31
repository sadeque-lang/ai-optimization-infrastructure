# Data Catalog and Contracts

**Last reconciled:** 2026-12-31  
**Scope:** repository-managed research, verification, benchmark and build artifacts.

## 1. Data lifecycle

```text
Public source discovery
        |
        v
Candidate normalization + deduplication
        |
        v
Heuristic evidence triage
        |
        v
CSV / SQLite / Markdown run artifacts
        |
        v
Human claim-level source review
        |
        v
Verification ledger + benchmark evidence
```

Discovery and verification are different stages. Collector tiers are lexical heuristics and must not be copied into a source-verification status without review.

## 2. Collector outputs

Configured in `config.json`:

| Output | Path | Format | Purpose |
|---|---|---|---|
| Research catalog | `data/research.csv` | UTF-8 CSV | Candidate source records |
| Deduplication store | `data/research.sqlite3` | SQLite | Seen URL hashes and collector metadata |
| Nightly digest | `reports/nightly_digest.md` | Markdown | Human-readable new discoveries |
| Weekly digest | `reports/weekly_digest.md` | Markdown | Rolling seven-day summary |

### Research CSV fields

The collector's header is:
`Date_Collected,Batch,Format,Discovery_Lane,Evidence_Tier,Evidence_Score,Source_Name,Title,URL,Summary_Snippet,Evidence_Signals`

| Field | Meaning | Contract |
|---|---|---|
| `Date_Collected` | UTC collection date | ISO date `YYYY-MM-DD` |
| `Batch` | Topic category | One of configured batch labels, including Computer Vision |
| `Format` | Source format | Article, Paper, Repo or adapter-defined format |
| `Discovery_Lane` | Adapter/search lane | Descriptive origin, not source quality |
| `Evidence_Tier` | Heuristic tier | Tier 1 Strict, Tier 2 Balanced or Tier 3 Broad; discovery triage only |
| `Evidence_Score` | Heuristic score | Integer 0–100; not a calibrated probability |
| `Source_Name` | Publisher/project | Human-readable source identity |
| `Title` | Candidate title | Preserve source title where available |
| `URL` | Canonical URL | Normalize tracking parameters; preserve stable identity |
| `Summary_Snippet` | Source description | Short source-derived summary; verify before relying on it |
| `Evidence_Signals` | Matched patterns | Semicolon-separated lexical signals; not proof |

### SQLite state

The collector creates a URL deduplication table and stores canonical URL hash, URL, first-seen date, batch, format and evidence tier. The state DB is a generated cache/state artifact, not a source-of-truth verification ledger. Keep it with the matching collection snapshot if reproducibility is needed.

## 3. Source verification ledger

Path: `data/research/source_verification_ledger.csv` (canonical current ledger; the former root-level CSV is a superseded historical copy in Git).

Declared target schema:
`id,title,url,source_bundle_claimed_verified,verification_status,last_checked_utc,verification_notes`

- `source_bundle_claimed_verified` records the label from the supplied bundle; it does not endorse the label.
- `verification_status` is a reviewer-assigned status string. Preserve existing exact status values until the governance taxonomy is formally changed.
- `last_checked_utc` records the date/time of the most recent review (current snapshot uses date values).
- `verification_notes` should identify what was checked, what was not checked, and the scope/caveat.

The audit snapshot contains 49 data rows: 39 inherited sources and 10 additional platform, market and CV references. **The seven-column schema is the intended contract.** The current `main` snapshot has a malformed suffix in the first 39 rows; [PR #18](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/18) proposes normalizing all 49 rows to exactly seven columns. Until that repair is merged and rechecked, downstream parsers should treat the main-branch ledger as needing repair rather than assume conformance.

Suggested review states (do not silently rewrite existing statuses): verified source, claim partially supported, secondary claim, not independently reproduced, unsupported, pending, and stale/canonical URL corrected.

## 4. Benchmark records

Benchmark task contracts live under `evaluation/benchmarks/tasks/`. Use `evaluation/benchmarks/RESULTS_TEMPLATE.md` for recorded outcomes.

Each result should identify:
- task ID and version;
- repository commit and working branch;
- model/provider/version and decoding settings;
- prompt/system-instruction revision;
- dataset/fixture version and license where relevant;
- hardware/runtime/software versions;
- trial count, random seed where applicable;
- expected outcome and scoring rubric;
- observed result, error/failure class and artifact references;
- cost and latency if measured;
- reviewer and date.

Never compare runs with materially different task fixtures or environment without marking the difference.

## 5. Domain-specific data

### Computer Vision
Keep dataset manifests separate from raw media. Record license, provenance, consent, split, class map, annotation version, model checkpoint, preprocessing and target hardware. Report task-appropriate quality metrics and end-to-end latency. Raw camera/video files should remain local by default and should not be uploaded to public artifacts.

### Roblox
Keep source code in Git and platform assets/place state in Studio where appropriate. Exported `.rbxl` files are build artifacts, not automatically safe to publish. Do not place Roblox cookies or Open Cloud tokens in source or benchmark records.

### Steam
Separate public market research, private Steamworks data and playtest telemetry. Never put partner credentials or personally identifying playtest data in public artifacts. A lobby event is not the same as a gameplay transport event.

## 6. Artifact retention and provenance

- GitHub Actions artifacts are snapshots associated with a run; check their retention and expiration metadata.
- The collector uploads CSV, SQLite and reports as an artifact. It does not commit generated data to `main`.
- The OpenAI runner uploads a patch/status artifact. Review before applying or merging.
- Roblox CI uploads a built place artifact. It does not publish the place.
- Store run ID, commit SHA, branch, config revision and retrieval date with benchmark reports.
- Do not put secrets, private user data, proprietary assets or unlicensed datasets in artifacts.

## 7. Validation checklist

- [ ] CSV header matches the documented 11-column collector schema.
- [ ] Every row parses to the same number of columns as the header.
- [ ] URLs are canonical and source provenance is retained.
- [ ] Heuristic tier is not described as independent verification.
- [ ] Ledger rows parse to exactly seven columns after PR #18 is merged and revalidated.
- [ ] Dataset licenses and split provenance are documented.
- [ ] Benchmark includes hardware, versions, workload and trial count.
- [ ] Artifacts contain no secrets or private raw media.
