# Workflow Website Rebuild — Cosmic Command Center

**Status:** Phase 1 audit complete; implementation not started  
**Date:** 2027-01-01  
**Repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure  
**Production:** https://ai-optimization-field-guide.vercel.app  
**Design decision:** Direction A — Cosmic Command Center; references NASA Eyes, Linear, Finding My Way, Eddy Naboulet and Vercel; balanced intensity.

## 1. Objective

Rebuild the current single-page public field guide into a maintainable, multi-page Workflow Systems Observatory. Preserve the evidence-first project identity and existing Vercel domain. The design must combine deep-space navy, violet and cyan accents, restrained arcane details, clear technical typography and highly readable operational dashboards.

This is a website rebuild only. Do not copy, edit, package or integrate the separate It's Giving application code. Keep It's Giving represented only as a separate Computer Vision project/reference where relevant.

## 2. Phase 1 repository baseline

### Repository and release baseline

- Default branch: `main`.
- Audited main SHA: `12fa4a1bdbd616e0f7f1c556a34de1944563dc25`.
- Open pull requests at audit time: 0.
- Protected main: yes (branch API reports protected).
- Latest repository commit inspected: `12fa4a1bdbd616e0f7f1c556a34de1944563dc25`.
- Latest observed Vercel production deployment: READY, deployment `dpl_54bGcLmqSvCZAvuRdfGNkM43mTY3`, built from `2949b456c2d2832e5fc331e9bf2a5caf85b926c0`.
- Therefore production is behind current main by documentation/master-only commits; website source had not changed in those later commits. Recheck deployment after website changes.
- No merge, production deploy, destructive branch cleanup or app-source modification is authorized by this specification.

### Current website files

| File | Approx. size | Observed blob SHA |
|---|---:|---|
| `website/index.html` | 19.6 KB | `f371c287489519497e681810d2a9c419b773a895` |
| `website/styles.css` | 28.9 KB | `1a934f28db3d8ad748edc8023dbb4784e34daf7c` |
| `website/app.js` | 12.8 KB | `a733934240b0e4a76b33a27d5e7b570f0c9c05c8` |
| `website/portal-data.js` | 79.3 KB | `e7cecc3333f4d648253e9abde68241e97abdfb57` |
| `website/vercel.json` | 757 B | `94486e26be9111c22ab65f4955df7dc0b24b2f83` |

Current page has 12 top-level sections: overview/hero, status, quickstart, ask, architecture, workflows, deployments, research, subagents, logs, docs and principles. Data includes six architecture layers, 19 Q&A entries and 58 resource entries. Existing code already has responsive navigation, client-side search/filtering, safe URL handling, and reduced-motion CSS.

### Existing build and deployment

- Website is currently static HTML/CSS/JavaScript with a single `index.html` and large `app.js`.
- Content is maintained separately in `portal-data.js`.
- `quality.yml` checks JS syntax, portal data shape, local document paths, workflow YAML, Python tests and related repository checks.
- `vercel-deploy.yml` deploys website changes on pushes to main, with deployment credentials scoped to trusted main-branch workflow execution.
- Current hosting project and stable domain should be retained.

### Findings

**Strengths**
- Evidence-first and human-release-control principles are explicit.
- Content is separated from rendering.
- Existing CSS has responsive breakpoints and reduced-motion handling.
- No live chat API is falsely implied; the current page labels its knowledge search as local/static.
- Vercel deployment workflow has a main-branch guard and read-only repository permission.

**Risks / improvement opportunities**
1. One long page is difficult to navigate as the knowledge base grows.
2. Rendering and interaction logic are concentrated in one large imperative script.
3. Resource provenance, confidence and adoption status are not consistently prominent in the browsing experience.
4. Operational statuses need a standard schema and timestamps; static snapshots must not masquerade as live telemetry.
5. The existing palette still contains mint/green as a primary accent, whereas the approved direction requires violet/cyan.
6. Current CI does not establish complete browser interaction, accessibility, visual regression or performance behavior.
7. Documentation routes and source links need validation during migration; no content should be silently discarded.
8. Production currently trails the latest documentation-only main commit. This is not a site-code failure but should be reconciled after the rebuild.

## 3. Approved experience and navigation

Build eight principal destinations:

1. **Overview** — system summary, verified status snapshot, active priorities, recent changes and entry points.
2. **Architecture** — six-layer system map, component relationships, data flow and dependency boundaries.
3. **Workflows** — searchable workflow catalogue with triggers, prerequisites, steps, outputs, failure handling and approval gates.
4. **AI Agents** — agent roles, allowed tools, boundaries, delegation policy, budgets and verification status.
5. **Research Lab** — repositories, articles, videos, datasets and tools with topic, source type, evidence grade, license/adoption status, last checked date and provenance.
6. **Operations** — GitHub Actions and Vercel run records, CI evidence, failures and release history. Show snapshot timestamps and link to authoritative runs.
7. **Knowledge Base** — canonical documentation, runbooks, guides and project records.
8. **History & Releases** — chronological decisions, milestones, audits, releases and changelog.

Workstream hubs: AI Infrastructure; Roblox; Steam/co-op/Friendslop; Computer Vision; Experimental Languages (Blood). The It's Giving app is an independently developed Computer Vision project in a separate repository; do not import its source into this repository.

## 4. Design system

### Visual identity
- Base: near-black / deep-space navy.
- Primary accent: violet.
- Secondary accent: cyan.
- Text: high-contrast cool white with readable muted secondary text.
- Arcane/gold accent: sparse use for experimental or special callouts only.
- Space Grotesk for display/headings; Inter/system sans for body; JetBrains Mono/DM Mono for identifiers, timestamps and logs.
- Use subtle starfields, orbital geometry, faint nebula gradients and fine technical grids.
- Avoid noisy backgrounds behind dense text, excessive glass blur, constant motion and decorative effects that reduce contrast.

### Reference mapping
- NASA Eyes: spatial system/architecture exploration.
- Linear: information hierarchy, navigation and operational dashboards.
- Finding My Way: restrained cinematic space storytelling.
- Eddy Naboulet: magical detail and expressive visual identity.
- Vercel: clean technical status, deployment and developer tooling presentation.

### Interaction rules
- Responsive mobile-first navigation and accessible focus states.
- Reduced-motion support for every animation.
- Search/filter controls with clear empty states and keyboard operation.
- Dashboard cards link to evidence or detail pages.
- No fake live indicators, fabricated charts or unverified success claims.

## 5. Technical direction

Recommended default: modular static site using Vite, semantic HTML, modular CSS and JavaScript. Preserve Vercel hosting and stable URL. Do not add a server, database or AI API unless a separately approved requirement demonstrates need.

Use:
- Vite for local development and production bundling.
- Reusable layout, navigation, card, table, filter and status components.
- Structured content modules with a documented schema and runtime/build validation.
- SVG for architecture diagrams and lightweight interactive visualizations.
- CSS/SVG/canvas for restrained cosmic effects; evaluate Three.js only if a measurable user experience benefit justifies bundle and accessibility costs.
- Playwright for key route and interaction tests.
- Accessibility checks and Lighthouse/performance budgets in CI where practical.

Do not introduce dependencies solely for visual novelty. Lock dependencies and audit licenses.

## 6. Proposed directory layout

```text
website/
  index.html
  package.json
  vite.config.js
  public/
    favicon.svg
    assets/
  src/
    app/
    components/
    layouts/
    pages/
      overview/
      architecture/
      workflows/
      agents/
      research/
      operations/
      knowledge/
      history/
    styles/
    data/
    utils/
  tests/
    browser/
    accessibility/
    content/
```

The implementation may adjust this structure to fit Vercel's configured root directory and existing repository constraints. Avoid breaking existing source links and CI path validation.

## 7. Content migration requirements

Migrate the existing six architecture layers, 19 Q&A entries, 58 resources, workflows, deployments, subagent records, logs and documentation links. Before migration:
- Count and inventory all records.
- Deduplicate without deleting unique provenance.
- Validate external URLs and internal paths.
- Label each source as official/primary, secondary, community/anecdotal or unverified.
- Separate implementation status from test evidence and deployment state.
- Record dates and known limitations.
- Preserve full historical data in Git; do not overwrite the master context with an incomplete website summary.

## 8. Delegation plan and acceptance criteria

Repository `AGENTS.md` permits at most three concurrent child tasks, no recursive spawning and one retry per child. Prefer native read-only subagents only where the client actually supports them. Do not claim a subagent review unless an actual result is returned. If unavailable, perform equivalent independent checklist reviews and report that limitation.

Suggested independent audit roles:
- UX/accessibility: information architecture, responsive behavior, contrast, keyboard and reduced-motion.
- Engineering/security: dependency, build, routing, CSP/security headers, XSS/URL handling, caching and performance.
- Content/evidence: record completeness, broken links, provenance, status truthfulness and domain organization.

One implementation owner should own the website file set. A separate reviewer should inspect the final diff and test evidence.

Acceptance:
- All eight destinations load and navigate correctly.
- Existing content inventory is preserved or explicitly dispositioned.
- Mobile/tablet/desktop layouts work.
- Keyboard, screen-reader labels, focus and reduced-motion behavior are tested.
- Search and filters have automated tests and usable empty states.
- No secrets or credentials are introduced.
- Internal paths, external URLs and content schemas validate in CI.
- Build succeeds reproducibly from a clean install.
- Browser tests cover navigation, search, filters and key detail interactions.
- Performance budget and accessibility report are attached to PR.
- Preview deployment is verified before merge.
- Production release requires explicit human approval and exact commit/deployment verification.

## 9. Phased delivery

1. Phase 1 — baseline audit and specification (this document).
2. Phase 2 — design tokens, shell, navigation and reusable components.
3. Phase 3 — overview, architecture, workflows and agents.
4. Phase 4 — research, operations, knowledge and history.
5. Phase 5 — content migration, provenance and deduplication.
6. Phase 6 — browser, accessibility, responsive and performance validation.
7. Phase 7 — preview review, independent review, CI and human-approved production release.

## 10. Non-goals and safeguards

- Do not edit It's Giving app files or duplicate the app into this repository.
- Do not automatically merge to main or deploy production.
- Do not delete historical site files until replacement is validated and a rollback path is recorded.
- Do not claim independent subagents, browser tests, live telemetry or successful deployment without evidence.
- Do not loosen branch protections or Vercel credential scope to make deployment easier.
- Do not remove or overwrite research data without provenance-preserving migration.

## 11. Phase 1 exit

Phase 1 is complete when this specification is committed to a dedicated branch and available for review. Implementation begins only after this baseline is recorded. The current branch is `site/rebuild-cosmic-command-center-20270101`.
