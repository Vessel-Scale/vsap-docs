# Documentation changelog — staff help

This file is a maintenance reference for developers and agents updating help. It is outside `docs/` and must not be added to the published help navigation.

## Updating this reference

- Read this file before editing help, then record the documentation changes and affected guides in the newest entry first.
- Documentation revisions can ship independently of product releases. Aim for at least one documentation update per minor product release; identify the product release covered and label any additional documentation-only revisions within that entry.
- Write for the person doing the task: explain what to do and what happens next. Keep editing instructions, numbering decisions, release comparisons, and verification notes in this maintenance file, not published help. Avoid repeated caveats; state a restriction where it affects the task.
- Keep product release numbers out of published help text, headings, and link labels. Describe the current behavior directly. Internal screenshot paths and capture manifests may retain release identifiers.
- Check Home, Get Started, navigation, screenshots, and linked guides together for consistent phases and workflow numbering. Build the site and check links before handing off changes.
- This reference covers documentation work only. The internal user `changelog.md` in `dev-envs`, published to Confluence, remains separate and unchanged.

The entries below cover only the v2.78 and v2.79 documentation changes delivered together in VSAP-1245, plus the consistency corrections to that update. They are grouped by the product behavior documented, not separate documentation publication dates.

## v2.79

### Documentation revision — 2026-12-14

- Reviewed the current help against the past month’s changes, especially the v2.78/v2.79 update. Removed editorial commentary about phase numbering, refreshed layouts, and documentation verification; rewrote workflow, preview, report, scoring, and client guidance around user tasks. Kept saving requirements, access restrictions, and report behavior.
- Cropped Home’s image directly from `docs/assets/screenshots/v279/getting-started.png` to `get-started-hero.png` (1312 × 255 pixels, offset 104, 183), showing only the Prepare / Deliver / Analyze hero banner.
- Renamed the staff page/tab and related help labels to **Get Started**, retaining existing URLs. Moved FAQ to the third tab, after Home and Get Started.
- Removed client Get Started links from staff Home and placed a compact hero-banner crop of the staff Get Started screenshot directly below Home’s primary guide link. The full screenshot remains in the Get Started guide.

### Release coverage

- Ordered Home’s workspace table and the header navigation to follow Prepare → Deliver → Analyze: Accounts, Library, Assessments/Reports, then Dashboard, Client Portal, Ecosystem, Action Tracker, and Industries; Settings follows; FAQ is the third tab after Home and Get Started. Added phase labels to the workspace table.
- Refreshed Get Started and contextual help: unnumbered Prepare → Deliver → Analyze phases, workflow steps 1–6, card actions, Show me how, tutorial videos, quick links, and role-specific guidance. Updated Home to match the guide and use the refreshed screenshot. See [Home](docs/index.md), [Get Started](docs/getting-started/index.md), its linked workflow guides, and `mkdocs.yml`.
- Documented public questionnaire preview sharing and the distinction between preview links and links that collect responses in [Preview and Sharing](docs/library/preview.md).
- Added selected-account intake routing, separate assessments for each selected account, contact-based naming, and optional email collection in [Intake Forms](docs/settings/intake-forms.md).
- Refreshed role-specific [Client Get Started](docs/client-portal/getting-started.md), [staff preview guidance](docs/client-portal/ae-notes.md), and related client Library, assessment, and results guides; captured current screenshots and workflow illustrations under `docs/assets/` with capture tooling in `scripts/`.
- Removed product release numbers from published help headings and updated the report-controls link anchor. Keep release history in this maintenance reference.

## v2.78

- Reworked [Assessment Details](docs/assessments/details.md) and [Report Builder](docs/assessments/report-builder.md) for the report-first editing and preview workspace, explicit Save Changes behavior, saved report sharing, evidence review, and Smart Solutions review/apply workflow.
- Added the four assessor scoring modes, category overrides, missing-score behavior, industry comparison periods, and the separate client comparison switch in [Scoring](docs/assessments/scoring.md) and [staff preview guidance](docs/client-portal/ae-notes.md).
- Expanded [web report settings](docs/settings/web-reports.md) for optional notes, written and unscored responses, industry comparisons, content subsections, and reader controls.
- Clarified browser Print versus AI PDF generation, saved PDF snapshots, authored notes, layout controls, and generation recovery in [PDF Reports](docs/assessments/pdf-reports.md) and [PDF Settings](docs/settings/pdf-reports.md).
- Documented questionnaire layout/preview choices, optional response targets, client results and privacy behavior, and Action Tracker handoff in the related [Library](docs/library/edit.md), [assignment](docs/assessments/create.md), [client portal](docs/client-portal/index.md), [Action Tracker](docs/impact-tracker/index.md), and [FAQ](docs/faq.md) guides.
