# Nova Observatory Dashboard Redesign

**Date:** 2027-01-02  
**Branch:** `site/nova-observatory-dashboard-20270102`  
**Scope:** public homepage visual redesign only

## Design direction

The user supplied a visual reference for a dark, premium space mission-control dashboard. The homepage has been reshaped around that reference:

- A rounded, thin-stroke observatory frame with a compact command navigation.
- A left-aligned, oversized three-line mission statement and two clear calls to action.
- A CSS-rendered illuminated planet, moons, orbital paths, star field and floating target label as the hero focal point.
- A narrow right-side telemetry rail for workstreams, sections and research resources.
- A dashboard row of operational panels: agent fleet, next mission, system scan, mission timeline and research destination.
- Existing eight project destinations remain accessible below the dashboard, followed by the operating principles section.
- Responsive layouts collapse the dashboard and hero for tablet/mobile; reduced-motion preferences are respected.

## Content and ownership boundaries

The redesign changes presentation, not project capability claims. Displayed counts and status labels are existing static project-summary content, not live telemetry. The dashboard panels link to their relevant project pages; they do not imply that an always-on fleet, live scan, or autonomous mission runner is currently operating.

No backend, API, external telemetry, new runtime dependency, or account integration was introduced. The existing detailed searchable portal remains at `/field-guide.html`. The separate It's Giving / GestureVision application remains outside this repository's ownership boundary.

## Validation

Run the repository quality workflow and inspect the production deployment associated with the merged main commit before describing the redesign as live. CSS visual fidelity has been implemented against the supplied reference, but a browser screenshot/interaction test should still be recorded separately if a browser test environment is available.

## Rollback

Revert the homepage and stylesheet changes in this PR, restoring the previous `website/index.html` and `website/home.css`. No data migration or backend rollback is required.
