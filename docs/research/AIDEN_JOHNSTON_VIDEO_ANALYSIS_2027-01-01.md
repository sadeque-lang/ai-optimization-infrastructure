# Aiden Johnston — partial creator video analysis

**Review date:** 1 January 2027  
**Account:** [@aidendjohnston](https://www.instagram.com/aidendjohnston/)  
**Review boundary:** transcript-only research from publicly indexed SavedThat pages. No original Instagram media was downloaded or watched. The profile could not be enumerated, so this is not an exhaustive account audit.

## Executive summary

Six relevant transcript pages were found and reviewed at text level: day 72, day 80, day 84, day 88, day 90, and a video about trial Reels and Dare MCP. One additional post, day 147, is metadata-only. The transcript pages are secondary mirrors of creator-attributed speech; automatic transcript errors are possible, and none of the screen demonstrations, visuals, UI labels, code, or audio have been independently inspected.

The strongest reusable ideas are:

1. **Bounded autonomy:** define the task, permissions, forbidden actions, stop conditions and handoff before an overnight run.
2. **Isolated parallel work:** give each worker a separate Git worktree or copy; do not let agents concurrently mutate shared files.
3. **Sandbox without secrets:** use a disposable machine or VM with no production credentials; allow build/test/fail loops there.
4. **Independent verification:** separate implementation from review; return a compact, inspectable deliverable.
5. **Programmatic video editing:** use word-level transcription/alignment, a rough-cut pass, captions, b-roll and FFmpeg/Python rendering.
6. **Measured creative experiments:** compare distinct hooks while holding the body and CTA stable; assess more than views.

These ideas align with existing project policy. They are research inputs, not proof of the creator's claimed performance figures or a reason to relax approval gates.

## Per-video findings

### Day 72 — AI stack for a solo founder

[Transcript mirror](https://savedthat.app/transcript/instagram/DeLhVyuT8G9)

The transcript attributes the following stack to the creator:

- T3 Code as a control plane for coding agents.
- Custom permission hooks, a large memory-file collection, skills and saved playbooks.
- Design agents that inspect other apps and distill design rules before comparing them with the creator's app.
- A dedicated Mac mini sandbox, accessed over Tailscale, with iOS simulator-based end-to-end tests.
- Codex for code review.
- FFmpeg and custom Python scripts for short-form video editing.

The creator reports around 8 billion tokens in a month, roughly 470 memory files, 28 skills, and a night of 84 end-to-end tests finding 38 bugs. These are **self-reported figures** in the transcript, not measured or independently verified here.

**System mapping:** evaluate T3 Code as an optional local agent control plane; keep project memory curated and retrieval-driven rather than copying a raw file count; test on isolated disposable environments; use a separate reviewer and CI. Do not use the anecdotal token or test counts as a target.

### Day 80 — automated editing workflow

[Transcript mirror](https://savedthat.app/transcript/instagram/DegOQG6Tydw)

The transcript describes a seven-stage editing flow:

1. Choose a hook from a maintained library and compare it with previously strong content.
2. Use WhisperX word timestamps to identify pauses, filler words and repeated takes for a rough cut.
3. Generate short, synchronized captions.
4. Select music from a mood-labelled library.
5. Label and sort b-roll assets; capture app footage from a simulator when needed.
6. Add restrained cuts/zooms and pacing changes.
7. Add a clear call to action.

The creator mentions two-to-three-word subtitle chunks and a visual change roughly every three seconds. Treat these as hypotheses to test, not universal editing rules. Downloading music or other third-party media requires rights clearance; a transcript does not grant a license.

**System mapping:** build a user-media-only pipeline with WhisperX candidate transcription, scene/keyframe/OCR evidence, FFmpeg rendering and a human approval stage. Store asset provenance and license status alongside each clip.

### Day 88 — overnight agents

[Transcript mirror](https://savedthat.app/transcript/instagram/De0zboJzAlO)

The transcript recommends clear task scope, separate Git worktrees for parallel agents, hooks that block dangerous commands, independent agent review and clean deliverables or decisions for the operator.

It specifically says the creator's agents are blocked from merging code, posting to GitHub and pushing to a live database. This is consistent with the project's own approval policy.

**System mapping:** retain the existing maximum-three-child policy; give each implementer a separate worktree/branch; keep research/review roles read-only; deny direct main pushes, PR merges, production database access and publishing; have the supervisor reconcile results and present a reviewable patch/report.

### Day 90 — agent authority and sandbox

[Transcript mirror](https://savedthat.app/transcript/instagram/De55X5_TFTK)

The transcript argues that agents need clear authority to complete a task without repeated interruption, while also recommending command hooks and a dedicated sandbox with no personal passwords. It describes parallel coding terminals and iterative build/test loops.

The transcript's $1,500 example is an analogy, not a recommended budget or permission policy. The creator's claim that a store was built in about four hours is not independently verified.

**System mapping:** create an explicit authority matrix per task. Low-risk reversible actions may be pre-approved inside a disposable workspace; spending, secrets, production writes, external publication, merges and destructive actions remain approval-gated. Never convert a story about autonomy into blanket authority.

### Day 84 — reverse-engineering a mobile app

[Transcript mirror](https://savedthat.app/transcript/instagram/DeqeORDzYOb)

The transcript describes examining a shipped client and its observable behavior, while explicitly acknowledging that this does not reveal the server-side matching algorithm. It mentions the public REA / Reverse Engineer Anything project.

**System mapping:** REA is a candidate for authorized inspection of our own applications, test binaries and recorded traffic. Use read-only mode and a disposable environment. Do not inspect private APIs, bypass access controls, collect other users' personal data or infer server-side behavior from client evidence.

### Trial Reels / DARE — hook experiments and ad adaptation

[Transcript mirror](https://savedthat.app/transcript/instagram/Df1BiOECKlC)

The transcript proposes finding six hooks, keeping the main body and CTA constant, publishing variants as trial Reels, and comparing results after 24 hours. It also describes passing a reference ad and a product into a Claude-connected video tool.

Dare's public [MCP page](https://trydare.com/mcp) documents reference-led ad recreation, video/image tools and credit-based usage. The exact /marketing-adapt-video command named in the transcript was not independently confirmed on that public page.

**System mapping:** test original hook variants with a fixed script/body/CTA and record views, watch-time/retention, completion, saves, shares, profile visits, link clicks and qualified conversions. Use references to learn pacing and structure, not to copy another creator's script, footage, identity or protected creative expression. Dare remains an optional paid candidate; no credits were spent.

## Day 147 — metadata only

[Indexed post mirror](https://imginn.com/p/DhMZBU0Trgd/)

The index shows the label “day 147” and the date 21 December 2026. The video itself was not retrieved. Comments ask about package-download thresholds, hardware and token usage; these are commenter remarks, not statements by the creator. No technical conclusion is drawn from this post.

## Other surfaced entries

Search also surfaced transcript pages about admissions, campus interviews, career topics and general entrepreneurship commentary. They were not included in the technical resource set. This is a relevance filter, not a claim that every post from the account was found.

## Similar creators and learning sources

These are additional public learning sources selected by topic fit; they are not endorsements and their tutorials are not treated as production evidence.

| Creator | Best fit | Starting points |
|---|---|---|
| [Nick Saraev](https://www.instagram.com/nick_saraev/) | Practical n8n workflows, business automation and reusable templates | [n8n creator profile/templates](https://n8n.io/creators/nicksaraev/), [full n8n course](https://www.youtube.com/watch?v=2GZ2SNXWK-c) |
| [Nate Herk](https://www.instagram.com/nateherkai/) | AI-agent architecture, n8n, memory, multi-agent patterns and human-in-the-loop | [creator profile](https://www.nateherk.com/about), [8+ hour n8n agents course](https://www.youtube.com/watch?v=Ey18PDiaAYI) |
| [Riley Brown](https://www.instagram.com/realrileybrown/) | AI-assisted app building, iteration and deployment | [mobile app tutorial](https://www.youtube.com/watch?v=SD5E3xdEXuQ), [Codex app-building course](https://www.youtube.com/watch?v=BpOsHF5Oj_I) |
| [Keeran](https://www.instagram.com/keeran.ai/) | Claude skills, end-to-end creator workflows and programmatic video | [creator site](https://keeranai.com/about), [launch-video skill article](https://keeran-ai.beehiiv.com/p/i-made-a-claude-skill-that-makes-launch-videos-free), [skills repository](https://github.com/kjagsadvisors/keeran.ai) |
| [Duke Pan / FryingPan](https://www.instagram.com/fryingpan.ig/) | Software-engineering AI workflows, memory and manager-worker orchestration | [AI workflow channel](https://www.youtube.com/@FryingPan), [agent workflow video mirror](https://zolotube.com/watch?v=g3eDApx1kQQ) |

Additional vendor walkthrough: [n8n AI Assistant building workflows](https://www.youtube.com/watch?v=7ilQMzKZ1cg). It shows planning, workflow creation, testing, credential setup, permission prompts and manual pause/edit steps.

## Repository and tool candidates

| Resource | Potential role | Current decision |
|---|---|---|
| [T3 Code](https://github.com/pingdotgg/t3code) | Optional local control plane for Codex/Claude Code and other coding agents | MIT license checked; evaluate in a disposable Windows/macOS host before adoption |
| [WhisperX](https://github.com/m-bain/whisperX) | Word-level transcription/alignment and diarization for user-provided media | BSD-2-Clause checked; candidate only, not installed or benchmarked |
| [REA](https://github.com/morluto/rea) | Evidence-led inspection of binaries/apps/recorded traffic | MIT checked; only owned/authorized targets, read-only sandbox |
| [n8n](https://github.com/n8n-io/n8n) | Deterministic integrations and scheduled creator/research workflows | Fair-code; inspect its Sustainable Use License and use-case fit, do not call it OSI open source |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Audio/video transforms, captions, cuts, overlays and rendering | License depends on build configuration (LGPL/GPL); verify the exact build and codecs before redistribution |

## Evidence and limitations

- We reviewed six transcript pages, not six original video files.
- The profile itself could not be opened or enumerated; the account's total video count is unknown.
- The transcript mirror may contain transcription errors and does not prove the creator's exact on-screen setup, code, model, or version.
- Creator-reported numbers are not independent benchmarks.
- No repository above was installed, executed, benchmarked or adopted by this project.
- No Instagram scraping, login automation, cookie reuse, access-control bypass, media redistribution or third-party account action was performed.

## Next steps

1. To finish the full-account review, provide the original public Reel links or an account export/media files you are entitled to share. MP4 files are best for audio, frame and OCR review.
2. Verify tool/version/license claims against primary documentation and repository releases.
3. Prototype WhisperX + FFmpeg on one user-owned video and record runtime, WER/manual transcript correction, word alignment quality, caption readability and render time.
4. Prototype agent isolation using disposable worktrees and a credential-free sandbox; verify hooks block merge/push/live DB operations.
5. Keep all new sources at candidate/unverified status until the normal claim-level review passes.
