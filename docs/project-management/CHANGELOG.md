# Engineering changelog

This log describes application and documentation changes. Student learning history belongs in Airtable. Dates for historical commits use the Git committer date. See the [tracker](IMPLEMENTATION_TRACKER.md) for verification and pending work.

## 16 December 2026 · Phase 0 closure

- Recorded the owner's [D15 approval](DECISION_LOG.md) with unknown integrations and writer attribution carried forward. Updated the [tracker](IMPLEMENTATION_TRACKER.md#phase-0-completion-gate), architecture and dependency review. All nine known failures remain open.
- Aligned the [roadmap](MASTER_ROADMAP.md) with early assessment validation, specialized activity links and migration rehearsal, the question bank and full curriculum mapping in Phase 4. Verified schema metadata and the offline baseline. No runtime, test code, schema, data or deployment changes.

## 16 December 2026 · Historical update comparison

- Verified the saved note and source job relationships described in the historical account. Recorded the [limits of writer attribution](DEPENDENCY_MAP.md#owner-reported-workflow) and retained the private comparison outside Git. No application or Airtable changes.

## 16 December 2026 · Owner review

- Recorded owner verification and approval of ChatGPT grade suggestions under [D15](DECISION_LOG.md). Mapped the [reported update workflow](DEPENDENCY_MAP.md#owner-reported-workflow) and narrowed the remaining verification to existing execution evidence and reuse review.
- Confirmed the GitHub baseline and reproduced the 24 offline outcomes. No application, production data or Cloud configuration changes.

## 16 December 2026 · Phase 0 dependency review

- Reconciled all 13 registry entries in the [dependency map](DEPENDENCY_MAP.md) and identified the external evidence needed for D15. Added six synthetic review examples in the [regression guide](REGRESSION_TESTS.md). All 24 measured outcomes reproduced. WP-01 remains open.
- No application, schema, learner data, Cloud configuration or deployment changes.

## 16 December 2026 · Step 5.3 baseline

- Expanded the [regression report](REGRESSION_TESTS.md) with reproducible mock and browser checks, severity, missing workflows and nine known failures. Retained the existing test suite and planned integrity cases.
- Added the [recovery plan](BACKUP_AND_RECOVERY.md) and recorded the [Phase 0 gate](IMPLEMENTATION_TRACKER.md#phase-0-completion-gate). WP-01 stays open. Only documentation and isolated test helpers changed.

## 16 December 2026 · Step 5.2 Airtable audit

- Verified the [data dictionary](DATA_DICTIONARY.md) against live Family metadata. Documented the returned views, exact formula expressions, linked counts and calculation limits.
- Recorded scoped read-only checks in the [tracker](IMPLEMENTATION_TRACKER.md). Kept learner-specific findings in a private report outside the checkout. No Airtable, application or environment changes.

## 16 December 2026 · Step 5.1 application audit

- Documented the legacy request path, permissions, learning workflows, display calculations, failure handling and deployment assumptions at `d949a32` in the [architecture](ARCHITECTURE.md).
- Mapped feature dependencies, regression risks, potential Family reuse and unverified external workflows in the [dependency map](DEPENDENCY_MAP.md). Recorded eight passing offline checks and remaining WP-01 work in the [tracker](IMPLEMENTATION_TRACKER.md).
- Documentation only. No changes to application behavior, dependencies, Cloud settings, Airtable or deployment.

## 13 December 2026 · Setup Step 4.2

- Aligned the [master roadmap](MASTER_ROADMAP.md) with implementation Phases 0–6. Added phase-specific dependencies, steps, risk references, acceptance tests, rollback plans and completion conditions.
- Preserved the 17 package IDs and synchronized the tracker and D12 decision timing. Clarified the difference between the audited learner match and future access checks. No application, deployment or student-data changes.
- Phase 0 remains open. This entry verifies documentation scope only. No planned feature is marked implemented.

## 13 December 2026 · WP-01 Family Learning OS correction

- The owner confirmed Family Learning OS and Mayank as the only scope. Superseded the initial local inventory. Only the corrected schema is included in this revision. The current [data dictionary](DATA_DICTIONARY.md) covers the 20 Family tables and 323 fields. No default application table or field IDs match.
- Updated the roadmap, [tracker](IMPLEMENTATION_TRACKER.md), dependencies, decisions and risk register. Documented data integrity issues without changing any records or treating synthetic events as progress.
- Replaced legacy live testing instructions with token-free startup and offline regression checks. Recorded new acceptance cases for mixed evidence and duplicate keys. No changes to application source, dependencies or Airtable. No deployment.

## 13 December 2026 · Phase 4 documentation (historical)

- Added [repository instructions](../../AGENTS.md) using the project owner's exact text and established the [project overview](PROJECT_OVERVIEW.md) as the entry point for ten management documents.
- Defined work packages, acceptance checks, progress evidence, decisions, risks and dependencies for the Class 9 Bihar Board objective.
- Originally inventoried the legacy default base in error. That inventory has been replaced. Documented the project goal display mismatch and the absence of learner-specific filtering. Neither issue was changed in this package.
- Added regression procedures. Live checks were subsequently retired in the [regression guide](REGRESSION_TESTS.md). The existing Python tests remain unchanged.
- No changes to runtime code, dependencies, production records or Airtable schema. No deployment.

## 3 October 2026 · Repository history

| Commit, oldest first | Verified change |
| --- | --- |
| [`c6b95ba`](https://github.com/tilakkatyayan/learning-os-webapp/commit/c6b95ba) | Established the repository README. |
| [`2ab860d`](https://github.com/tilakkatyayan/learning-os-webapp/commit/2ab860d) | Added the persistent HTML interface, Python server, Airtable reads, shell launcher and startup documentation. |
| [`ce5c1a6`](https://github.com/tilakkatyayan/learning-os-webapp/commit/ce5c1a6) | Distinguished confidence from mastery, expanded project milestones and retained active-mission decisions with project links. Updated the UI and data contract. |
| [`2078c1b`](https://github.com/tilakkatyayan/learning-os-webapp/commit/2078c1b) | Requested Airtable responses keyed by field ID and added three mocked unit tests for field mapping and project decisions. |

For each later package, append a dated entry with the package ID, revision, user-visible and contract changes, data impact, verification reference and recovery notes. Record deployments separately only when they actually occur.
