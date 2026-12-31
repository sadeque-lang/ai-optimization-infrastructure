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
- Added a development timeline linking PRs #31–#36 and their CI runs.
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

## Still required

- Repository quality CI must pass on the PR, including Node syntax and portal-data path validation.
- Inspect the Vercel Preview deployment at desktop and mobile sizes; exercise the Ask panel, filters, expandable workflows and documentation links.
- Merge only after required checks and preview review.
- Verify production Vercel deployment READY state, commit SHA and stable alias after merge.
- Browser-level accessibility and link checks remain pending until the preview is available.


## PR #37 merge and production release

- PR: [#37](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/37), merged as `6a10fb01adeab88743b1d7e078c39dc8402ab153`.
- PR repository quality: [52902741110](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902741110) passed.
- PR Vercel Preview: [52902741122](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902741122) succeeded; preview deployment `dpl_BN8JGkUhrosfr1XuMkoxtdwtqWkj` reported READY.
- Post-merge main quality: [52902879107](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879107) passed.
- Production Vercel workflow: [52902879117](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879117) succeeded.
- Production deployment `dpl_6KJoKgAGa7K5K2AX7n9xh3LvLDpu` reported READY for commit `6a10fb01adeab88743b1d7e078c39dc8402ab153`; stable alias `https://ai-optimization-field-guide.vercel.app` was attached.
- The deployment is verified from Vercel metadata and workflow logs. Public page retrieval through the available web reader failed, and the preview is behind Deployment Protection; visual, keyboard and accessibility browser testing therefore remains outstanding.
