# Workflow portal redesign — development log

**Date:** 31 December 2026  
**Branch:** `feat/full-field-guide-portal-redesign`  
**Purpose:** replace the narrow field-guide presentation with a navigable engineering portal covering project Q&A, architecture, workflows, deployment plans, research, development history and canonical documentation.

## Delivered in this change set

### Public site
- Replaced the previous landing/field-guide layout with a responsive portal information architecture.
- Added a curated local Ask panel with 12 reviewed project questions and answers. Queries are matched locally against versioned data; there is no live LLM, external search API or query submission backend.
- Added six interactive architecture layers, each with purpose, execution approach, tool set and verification gate.
- Added six workflow cards with triggers, steps, outputs, acceptance gates and source-file links.
- Added seven deployment plans with ordered stages and rollback/recovery guidance.
- Added searchable and filterable research cards for 19 new videos, articles and repositories.
- Added a development timeline linking PRs #31–#37 and their CI runs.
- Added a searchable documentation library with canonical GitHub main links.
- Added responsive layout, visible keyboard focus, semantic headings/landmarks, skip link and live answer region.

### New research
- Added source-led Roblox videos, official Studio MCP and Open Cloud documentation, and community toolkits.
- Added OpenAI agent-evaluation guidance and Anthropic Claude Code hooks reference.
- Added Langfuse and Google Cloud evaluation videos.
- Added vLLM Mooncake engineering report and LangChain agent architecture comparison.
- Added Ultralytics YOLO26 deployment material and repository.
- Appended ledger records 50–68 (19 resources) and extended the trusted-source registry.
- Repository metadata/license checks confirmed: official Roblox Studio Agent Plugin (MIT), roblox-hub (MIT), BloxForge (MIT), and Ultralytics repository (AGPL-3.0).
- Vendor benchmark claims and community tutorials remain explicitly qualified; source existence is not treated as proof of a technical claim.

### Deployment and documentation
- Added [Deployment Master Plan](DEPLOYMENT_MASTER_PLAN.md) with release/rollback procedures for Vercel, research, OpenAI, Claude, Computer Vision, Roblox and Steam.
- Added [Portal Information Architecture](../site/PORTAL_INFORMATION_ARCHITECTURE.md).
- Added [Research Resource Catalog](../research/RESOURCE_CATALOG_2026-12-31.md).
- Updated README and documentation index to link to the portal and plans.
- Expanded repository quality CI to check both portal JavaScript files and validate required data collections and internal documentation paths.

## Pre-PR checks

- Source ledger: 68 data rows; every row has exactly seven columns.
- Newly added source IDs: 50–68, unique and sequential.
- Required new files exist on the branch.
- Site references its three static assets: `portal-data.js`, `app.js`, `styles.css`.
- Portal data includes six architecture layers, 12 Q&A answers and 19 new resources.
- No direct-to-main writes were made.

## Remaining verification

- Repository quality CI, PR Preview deployment, merge, post-merge quality and production deployment are complete and recorded below.
- Production deployment is READY and the stable alias is attached.
- Browser-level visual, keyboard, accessibility and interactive smoke checks remain outstanding because the preview is protected and the available public web reader could not retrieve the production page.


## PR #37 merge and production release

- PR: [#37](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/37), merged as `6a10fb01adeab88743b1d7e078c39dc8402ab153`.
- PR repository quality: [52902741110](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902741110) passed.
- PR Vercel Preview: [52902741122](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902741122) succeeded; preview deployment `dpl_BN8JGkUhrosfr1XuMkoxtdwtqWkj` reported READY.
- Post-merge main quality: [52902879107](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879107) passed.
- Production Vercel workflow: [52902879117](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879117) succeeded.
- Production deployment `dpl_6KJoKgAGa7K5K2AX7n9xh3LvLDpu` reported READY for commit `6a10fb01adeab88743b1d7e078c39dc8402ab153`; stable alias `https://ai-optimization-field-guide.vercel.app` was attached.
- The deployment is verified from Vercel metadata and workflow logs. Public page retrieval through the available web reader failed, and the preview is behind Deployment Protection; visual, keyboard and accessibility browser testing therefore remains outstanding.


## PR #39 — research refresh and expanded query coverage

- Added 11 deduplicated research resources as ledger records 72–82: four videos, four articles/official documentation pages and three repositories.
- New topics include Roblox Headless Studio MCP early access, the official Roblox coding-harness guide, OpenAI Agents SDK learning/reference material, Google Cloud Agents CLI production walkthrough, edge vision profiling and Raspberry Pi/OpenVINO deployment.
- Added source-class and limitation notes. Roblox Headless Studio is marked experimental (Windows/macOS only; Linux, undo and selected Studio test APIs unavailable). Vendor benchmark and creator monetization claims are not treated as independent evidence.
- Verified repository metadata through GitHub: OpenAI Agents SDK Python (MIT), Roblox Creator Docs (CC BY 4.0 prose / MIT code), and EdgeFirst HAL (Apache-2.0). EdgeFirst Profiler CLI returned NOASSERTION for license metadata and is not recommended for adoption until its license is checked separately.
- Updated the public portal with 16 curated local Q&A responses, four new question shortcuts, 33 searchable research cards, and source links/caveats. The Q&A remains local/static and is not a live AI chatbot.
- Expanded Roblox guidance with Headless Studio EAP prerequisites and limitations; expanded Computer Vision guidance with full-pipeline edge profiling and adoption caveats.
- Updated the trusted source registry, resource catalog and portal information architecture.
- Source ledger now contains 82 records (IDs 1–82); the 11 new rows remain marked source-bundle-claimed-verified = No.
- PR #39 merged as `b29425dd5eb7dc4d9cde87bb0dc0adaaed05b19b`. Required PR quality run [52904108202](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904108202) passed; Vercel Preview run [52904106997](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904106997) succeeded with deployment `dpl_8DcaSfTuUdyG5ycGaMwBAEvvK2pS` READY. Preview HTTP smoke checks returned 200 for the page and all three static assets.
- Post-merge main quality run [52904278729](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278729) passed. Production Vercel run [52904278776](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278776) succeeded; deployment `dpl_iLwjAtHZBfV2zupcDrXZQqWutDsD` is READY for commit `b29425dd5eb7dc4d9cde87bb0dc0adaaed05b19b` and the stable alias `https://ai-optimization-field-guide.vercel.app` is attached.
- Authenticated Vercel fetch verified HTTP 200 for production `index.html`, `portal-data.js`, `app.js` and `styles.css`; served data contains 16 questions and 33 resources, and the new Headless Studio, EdgeFirst and Agents SDK entries. This is an HTTP/content smoke test, not a full visual, keyboard or screen-reader audit.
