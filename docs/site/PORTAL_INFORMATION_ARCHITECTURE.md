# Workflow portal — information architecture and query behavior

## Purpose

The public site is the navigable, evidence-labelled entry point to the repository. GitHub remains the canonical source for code, workflows, source ledgers, execution logs and runbooks.

## Site sections

**Guided start:** four entry paths for architecture, workflows, research and documentation.

1. **Status:** implementation and verification labels, with limitations.
2. **Ask the field guide:** local, curated question/answer search linking to canonical documents.
3. **Architecture:** six-layer blueprint with interactive layer detail and verification gates.
4. **Automation workflows:** trigger, steps, outputs, gate and source files.
5. **Deployment plans:** target environment, release sequence and rollback.
6. **Research library:** videos, articles and repositories with source class, publication/update date and caveat.
7. **Development log:** PR, commit and CI links.
8. **Documentation index:** searchable canonical repository documents.
9. **Engineering principles:** evidence, least privilege, deterministic workflows, independent verification and human release control.

## Query implementation

- `website/portal-data.js` stores the curated Q&A, resource metadata, workflow summaries and documentation index.
- `website/app.js` performs client-side token matching and renders the best matching reviewed answer.
- The search is static and local. It does not call an LLM, external search API or backend and does not submit user queries to a server.
- The 16 curated answers cover the six-layer architecture, deployment, collector, OpenAI/Claude runners, Roblox Studio MCP and Headless Studio EAP, Computer Vision profiling, Steam, resource provenance and query behavior. Each answer links to canonical source files or official resources.
- Weak matches return related sources instead of fabricating an answer.
- Search ranking is heuristic topic matching; it is not semantic retrieval and must not be represented as an AI chatbot.

## Content governance

- Status statements must distinguish implemented, CI-passed, deployment-ready, runtime-verified and pending.
- Every research item must carry source class and limitations.
- Creator-video entries must distinguish original media, captions/transcripts, frame/OCR observations, comments and independently verified claims. Public visibility does not grant reuse rights. Instagram has no automated adapter; manual review requires an accessible public URL or user-provided media. The library is searchable by type (video/article/repository), topic and text; 34 resources are currently curated, including the Aiden Johnston Instagram source entry. That entry is explicitly metadata-only; no video content was retrieved or reviewed.
- Vendor performance claims must identify publisher and test scope.
- Community resources must be marked as community material and checked for license/security.
- New resources must be deduplicated against the source ledger before adding.
- Documentation links must point to canonical paths on `main`, not stale feature branches.

## Accessibility and performance requirements

- Responsive layout at narrow mobile and desktop widths.
- Guided start cards expose the main paths without requiring users to scan the full page.
- Mobile navigation closes on Escape and active sections are indicated in navigation.
- Semantic headings, landmarks, buttons and labels.
- Keyboard-visible focus and skip link.
- Search result announcements via `aria-live`.
- No essential content hidden behind hover-only interactions.
- No external runtime dependency beyond optional font loading.
- JavaScript syntax validated by repository quality CI.

## Deployment and verification

Use [Deployment Master Plan](../operations/DEPLOYMENT_MASTER_PLAN.md) and [Vercel deployment guide](../operations/VERCEL_DEPLOYMENT.md). PR preview must be checked before merge; production commit and alias must be verified after deployment.


## December 2026 research refresh

The 31 December refresh adds 11 unique resources (four videos, four articles/documentation pages and three repositories) as source-led records 72–82. The site exposes them in the research library and adds Q&A shortcuts for Headless Roblox Studio, Roblox coding-harness setup, edge Computer Vision profiling and OpenAI Agents SDK references. The answer set remains static and locally matched; it is not a live chatbot or semantic retrieval service.


## Visual system and workstream ownership update — 1 January 2027

The portal uses a restrained cosmic systems visual language: midnight navy, starfield texture, violet/cyan aurora accents, subtle orbital geometry and glass-like technical panels. Contrast, focus visibility, responsive layouts and reduced-motion preferences take priority over decorative effects. All existing research, Q&A, architecture, workflow, deployment, changelog and documentation interactions remain intact.

It's Giving is classified under Computer Vision and maintained in a separate application repository. The infrastructure portal links to the shared CV workflow and does not imply that application source is hosted or tested here.

## Dynamic link safety

All dynamic text is HTML-escaped. Data-driven external links are restricted to HTTP(S); other protocols resolve to a non-navigating fallback. The local Q&A remains client-side and does not transmit queries to an external model service.


## Portal audit follow-up — 1 January 2027

The cosmic visual system now includes a subtle technical grid, accessible selected filter states and global reduced-motion handling. Research filters are required to cover every topic present in the resource catalog; repository quality CI validates this. The It's Giving application is owned by its separate Computer Vision repository; this portal only describes shared CV research and evaluation, with no app source or integration code hosted here. Vercel production credentials are scoped to trusted main-branch deployment steps and are not exposed to pull-request builds or command-line arguments.
