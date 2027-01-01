# Creator video research and editing pipeline

**Status:** design and source review only. No Instagram collector, media downloader, editing worker or auto-publisher is deployed.

## Purpose

Turn creator-video references and user-supplied media into reusable, evidence-backed workflows without scraping restricted platforms, copying protected creative work, or allowing agents to publish unchecked outputs.

## Intake sources

- Public creator/profile URLs and post links supplied by the user.
- Public transcript pages that are legally accessible; record that these are secondary text sources.
- Original media files or exports the user is entitled to share.
- Official documentation, repository READMEs/releases, license files and pricing/terms for tool verification.

Instagram remains a manual intake source. Do not automate login, reuse cookies, bypass rate/access controls, or infer the complete account contents from search results.

## Workflow

1. **Register:** canonical creator/profile URL, original post URL if known, transcript URL, post date if verified, acquisition method, rights status and media status.
2. **Preserve:** keep user-provided originals unchanged; calculate SHA-256; restrict access to the source files.
3. **Transcribe:** evaluate WhisperX for word-level timestamps and diarization. Mark uncertainty; retain original transcript and any human corrections separately.
4. **Inspect:** sample keyframes/scene changes, OCR on-screen terminal/editor/UI text, and note timestamps. Do not infer a feature from a title or comments.
5. **Extract claims:** separate creator speech, observed screen behavior, on-screen text, commenter speculation, sponsored claims and independently verified facts.
6. **Verify:** check named tools, versions, commands, pricing, license, API behavior and security against primary sources.
7. **Build a recipe:** translate only reproducible techniques into a bounded task spec, implementation note and regression test.
8. **Edit:** assemble user-owned/licensed footage using FFmpeg/Python. Track music, fonts, footage, generated assets and model outputs with rights/provenance.
9. **Experiment:** create original hook variants while holding the body/CTA constant where useful. Use randomized or time-matched tests; record reach, watch-time, retention, completion, saves, shares, profile visits, link clicks and qualified conversions. Views alone are not a success metric.
10. **Review and publish:** human checks factual accuracy, rights, captions, identity, accessibility and brand fit. Publishing and ad spend require explicit approval.

## Agent roles and controls

Use a supervisor plus at most three bounded specialists:
- research scout: source links, dates and claim provenance (read-only);
- media analyst: transcript/keyframe/OCR observations (read-only on source media);
- implementer: one scoped recipe or script in an isolated worktree;
- reviewer: independently checks correctness, safety, rights and acceptance criteria.

Do not run every role on every clip. One implementer edits; other agents are read-only. Each child receives only the task-relevant files, explicit allowed paths/tools, forbidden actions, budget and output schema. No recursive spawning and at most one retry.

Use a disposable workspace with no production credentials. Hooks/policies should block direct main pushes, PR merges, production database writes, credential reads, account publishing and unapproved spend. Tests and render loops may run locally in the sandbox. Return a concise artifact and a decision list; do not silently publish.

## Candidate stack (not adopted)

| Component | Role | Evidence and gate |
|---|---|---|
| WhisperX | Word-level ASR and diarization | BSD-2-Clause repo; compare transcript accuracy and alignment on a consented, representative clip |
| FFmpeg | Editing/rendering | Verify exact build configuration and LGPL/GPL implications; test render determinism and quality |
| T3 Code | Local agent control plane | MIT repo; test permission boundaries, remote access and Windows compatibility |
| n8n | Scheduled deterministic integrations | Fair-code; review Sustainable Use License and deployment/security model |
| Dare MCP | Reference-led creative generation/ad adaptation | Credit-based product; confirm current command, pricing and usage rights before any spend |
| REA | Authorized app/binary inspection | MIT repo; read-only sandbox and written authorization for every target |

## Acceptance gates

- Original source and acquisition rights are documented.
- Every technical claim links to primary evidence or remains candidate_unverified.
- Transcription and OCR uncertainties are preserved.
- Assets have provenance and reuse rights.
- Generated outputs pass automated checks and human review.
- No secrets, production writes, account access or publication occur without explicit approval.
- Measured latency, accuracy, render time and cost are recorded before claiming optimization.

## Current state

The Aiden Johnston review found six relevant transcript pages plus one metadata-only post, but no original Instagram media. The account's full post list and total video count remain unknown. See [partial creator video analysis](../research/AIDEN_JOHNSTON_VIDEO_ANALYSIS_2027-01-01.md).