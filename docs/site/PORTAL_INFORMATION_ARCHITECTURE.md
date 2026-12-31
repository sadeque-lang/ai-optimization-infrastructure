# Workflow portal — information architecture and query behavior

## Purpose

The public site is the navigable, evidence-labelled entry point to the repository. GitHub remains the canonical source for code, workflows, source ledgers, execution logs and runbooks.

## Site sections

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
- Each answer links to the source files or official resources.
- Weak matches return related sources instead of fabricating an answer.
- Search ranking is heuristic topic matching; it is not semantic retrieval and must not be represented as an AI chatbot.

## Content governance

- Status statements must distinguish implemented, CI-passed, deployment-ready, runtime-verified and pending.
- Every research item must carry source class and limitations.
- Vendor performance claims must identify publisher and test scope.
- Community resources must be marked as community material and checked for license/security.
- New resources must be deduplicated against the source ledger before adding.
- Documentation links must point to canonical paths on `main`, not stale feature branches.

## Accessibility and performance requirements

- Responsive layout at narrow mobile and desktop widths.
- Semantic headings, landmarks, buttons and labels.
- Keyboard-visible focus and skip link.
- Search result announcements via `aria-live`.
- No essential content hidden behind hover-only interactions.
- No external runtime dependency beyond optional font loading.
- JavaScript syntax validated by repository quality CI.

## Deployment and verification

Use [Deployment Master Plan](../operations/DEPLOYMENT_MASTER_PLAN.md) and [Vercel deployment guide](../operations/VERCEL_DEPLOYMENT.md). PR preview must be checked before merge; production commit and alias must be verified after deployment.
