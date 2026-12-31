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
