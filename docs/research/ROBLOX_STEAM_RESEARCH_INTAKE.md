# Roblox and Steam research intake

## Purpose

This is a separate, weekly public-repository discovery lane for Roblox/Luau development and Steam/co-op game development. It exists because the general collector's AI-relevance filter can reject useful game-development projects that do not describe themselves as AI projects.

## Execution

- Workflow: [Topic research collection](../../.github/workflows/topic-research.yml)
- Schedule: Monday 02:30 Asia/Dhaka (Sunday 20:30 UTC); manual dispatch is also available. GitHub Actions cron is interpreted in UTC.
- Configuration: [config.topic_research.json](../../config.topic_research.json)
- Runner: [topic_research_collector.py](../../tools/topic_research_collector.py)
- Output artifact: `research-snapshot-<run_id>`; the existing review workflow consumes this artifact and creates a separate review-only artifact.
- Permissions: read-only repository access; public GitHub search; no writes to source repositories and no game publishing.

## Search lanes

**Roblox and Luau:** `topic:roblox`, `topic:luau`, `topic:rojo`, and the phrase `Roblox Studio`.

**Steam and co-op:** `topic:steamworks`, `topic:multiplayer`, `topic:coop`, `friendslop`, and `Steam multiplayer`.

The queries are deliberately separate rather than using logical OR between GitHub qualifiers. Each query is capped at eight repositories and paced by two seconds.

## Evidence and safety

The lane disables only the global AI-keyword relevance gate for its own isolated config. It does not change the general collector's filter. Discovery tiers remain lexical heuristics, not verification. Candidate records preserve repository URL, repository name, description, and topic batch. Review output is still unverified and requires human assessment before promotion.

No scraping of logged-in platforms, Steam account access, Roblox account access, game publishing, or code execution from discovered repositories is performed.

## Acceptance checks

- JSON config parses.
- Unit tests prove non-AI-labelled Roblox repositories can pass this lane's filter.
- Dry-run creates no output files.
- The GitHub Actions artifact must be inspected after the first hosted run; workflow configuration and PR CI alone do not prove the collector-to-review handoff.
- If every GitHub search query errors, the collector exits nonzero and does not upload a misleading empty snapshot. A successful query returning zero matches remains a valid empty discovery result.


## Query expansion — 2 January 2027

The Roblox lane now includes the exact phrase `Roblox MCP` to find Studio-agent bridges and automation tools that may not carry broad Roblox topics. The Steam/co-op lane now includes `GodotSteam` and `Steam P2P` to surface concrete Godot/Steam networking implementations. These are discovery-only additions; results remain unverified until source review.
