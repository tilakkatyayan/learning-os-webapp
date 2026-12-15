# Mayank Learning OS implementation tracker

**16 December 2026 (IST)** · Steps 5.1–5.3 recorded against `d949a32`. **Phase 1 is on hold.** Roadmap Phase 0, WP-01 remains in progress. The base and learner are confirmed. The unchanged legacy app cannot safely read the Family schema. The published Cloud configuration matches the audited source.

This file records engineering progress only. See the [roadmap](MASTER_ROADMAP.md) for scope and acceptance. Do not infer student progress, curriculum completeness or release approval from a passing check.

## Next action

Verify one existing [ChatGPT update](DEPENDENCY_MAP.md#owner-reported-workflow) using redacted action and destination evidence. Review proposed reuse decisions against that workflow. The owner confirmed grading authority under [D15](DECISION_LOG.md). No further decision on who approves marks is needed. Use only Family Learning OS, Mayank only. Do not modify or migrate production data. Run the legacy application offline only.

**Setup Step 4.1 · ChatGPT Project settings** · The owner reported creating the ChatGPT Project and uploading the Step 4.2 ZIP. The [project instructions](../../AGENTS.md) are available to Codex. Verify separately that the instructions were saved in ChatGPT Project settings.

## Setup Step 4.2 and implementation status

The [seven-phase roadmap](MASTER_ROADMAP.md) is written. **Implementation Phase 0 remains in progress.** The initial Family audit verifies the base, learner and schema. External execution and reuse review remain open under D15. Phases 1–6 are planned. The baseline package changes documentation and isolated test helpers only.

The table follows execution order and retains the existing package IDs. WP-14 starts with activity monitoring in Phase 4. WP-13 extends that view with evaluated outcomes in Phase 5. The implementation phase numbers are separate from the project setup checklist.

## Work packages

Use **Planned** for unstarted work, **In progress** for active work, **Blocked** for a missing prerequisite after work has begun, **In review** for work awaiting verification and **Verified** for met criteria with recorded evidence. The scope of verification is the named package.

| ID | Phase | Package | State | Evidence or next check | Risks to review |
| --- | --- | --- | --- | --- | --- |
| WP-00 | 0 | Repository context | Verified | Repository baseline and documentation checks below | R03, R06 |
| WP-01 | 0 | Learner and workflow audit | In progress | D07 confirmed. Steps 5.1–5.3 recorded below. D15 authority confirmed. External execution and reuse review remain open. | R01–R07, R12–R14 |
| WP-02 | 1 | Safe development and recovery | Planned | Rehearse isolated restore, correction and retry. INT-01, INT-02, INT-07 | R07, R08, R13 |
| WP-03 | 1 | Access and compatibility | Planned | Verify D08 and Family-only adapter. Deny unrelated reads. Test capped results and offline goal fixture. INT-05 | R01–R06, R12 |
| WP-04 | 2 | Syllabus and coverage | Planned | Confirm D09 and reconcile subjects, chapters and topics | R11 |
| WP-05 | 2 | Unified activity, teaching and self-study | Planned | Trace source IDs, curriculum, resumption and deduplicated session time | R02, R07, R09 |
| WP-06 | 3 | Notes | Planned | Verify partial, complete and corrected versions. INT-03, INT-08 | R07, R09, R14 |
| WP-07 | 3 | Practice and homework | Planned | Preserve attempts and distinguish returned, overdue and submitted work | R07, R09 |
| WP-08 | 4 | English skills and vocabulary | Planned | Verify recall and context, grammar, reading, writing and speaking | R09–R11 |
| WP-14 | 4 | Subject dashboards | Planned | Confirm D12 period and denominator rules. Verify activity and coverage. Defer assessed indicators to WP-13. | R02, R04, R08, R11 |
| WP-09 | 5 | Quizzes and examinations | Planned | Confirm D10 and test incomplete marking. INT-04 | R07–R09 |
| WP-10 | 5 | Oral assessments | Planned | Check rubric completion and D11 before any recording | R09, R10 |
| WP-11 | 5 | Evidence and mastery | Planned | Recompute approved examples and prove exclusion rules. INT-01 through INT-04 | R07–R09 |
| WP-12 | 5 | Mistakes and remediation | Planned | Recheck, resolve and reopen without losing prior evidence | R07, R09 |
| WP-13 | 5 | Adaptive learning and revision | Planned | Confirm D12, verify next actions, review dates, missed reviews and assessed dashboard figures | R04, R08 |
| WP-15 | 6 | Parent reports and analytics | Planned | Reconcile trends, dashboard totals and denied recipients. INT-05, INT-06 | R08–R10 |
| WP-16 | 6 | Automation and readiness | Planned | Test dispatch retries in isolation, rehearse recovery and review all risks. D13 applies to each production operation. | R01–R14 |

## Phase 0 completion gate

**Hold at Phase 0.** The current checkout is understood. Outside systems, data provenance and decisions about reuse remain unresolved. No implementation, migration or deployment has started.

| Required evidence | Status at Step 5.3 |
| --- | --- |
| [Application inventory](ARCHITECTURE.md) | All checked-in runtime components mapped. External hosting and access controls remain unverified. |
| [Airtable dictionary](DATA_DICTIONARY.md) | Complete for visible schema metadata, 20 tables and 323 fields. Interface and automation configurations remain inaccessible. |
| [Dependency map](DEPENDENCY_MAP.md) | Local paths mapped. External readers, writers, jobs and consumers need configuration and run evidence. |
| [Baseline report](REGRESSION_TESTS.md) | 24 executable results and 13 missing or blocked workflow checks documented. |
| [Known bug list](REGRESSION_TESTS.md#known-bugs-reproduced) | Nine reproduced failures, including two critical access and selection issues. No repairs. |
| [Backup and recovery plan](BACKUP_AND_RECOVERY.md) | Plan documented and pre-step files verified by isolated extraction. Airtable recovery remains untested. |
| Implementation tracker | WP-00 verified. WP-01 open under D15. |

Before Phase 1, verify the reported ChatGPT workflow, review reuse decisions and reassess the gate. A successful Airtable write test has no isolated target or writer here. Do not point the legacy reader at production.

## Verification record · WP-01 owner review

16 December 2026 IST · Owner confirmed ChatGPT as the only known update workflow and retained verification and approval of suggested grades and corrections. [D15](DECISION_LOG.md) records this decision. Actual transport, prior write outcomes and plugin execution remain unverified. The decision does not finalize past assessments or permit production changes.

Codex verified the published GitHub baseline `72a55cd` and reproduced all 24 outcomes, 15 passes and nine known failures. This revision is the recovery point for the owner review documentation. The Cloud checkout was previously pinned to `d949a32`. Cloud configuration and runtime code were unchanged.

## Verification record · WP-01 external dependency review

16 December 2026 IST · Codex reviewed the six non-secret registry fields listed in the [dependency map](DEPENDENCY_MAP.md#external-workflows-and-open-evidence). All 13 declarations were reconciled with schema and code evidence. Teacher Home and the reporting interface remain unverified. No learner records were queried for this follow-up. The later owner review above records the reported workflow and decision authority under [D15](DECISION_LOG.md). No decision or connection is inferred from an enabled flag.

All 24 offline results matched the Step 5.3 baseline on `d949a32`, including the nine known failures. INT-07 and INT-08 now have concrete review examples, still unexecuted. No application change or production operation. The Step 5.3 documentation package is the recovery point for this follow-up.

## Verification record · Step 5.3 baseline

16 December 2026 IST · Codex · WP-01. The owner requested testing only. Starting and tested application revision `d949a32` with Steps 5.1 and 5.2 documentation retained. The [changelog](CHANGELOG.md) records the package. The pre-step archive restored 16/16 tracked files byte for byte in a temporary directory.

The original eight checks and fresh token-free startup passed. Six additional probes passed and nine failed. The full replay matched all 24 individual report outcomes. Nine workflows were absent and four external checks blocked. INT-01–08 remain planned. Synthetic in-memory requests only for upstream data and unsupported mutations. No application edits, production access, repair or deployment.

## Verification record · Step 5.2 read-only Airtable audit

16 December 2026 IST · WP-01 · Codex reviewed the owner-specified Family base and learner under D07. Starting and tested application revision `d949a32` with local Step 5.1 documentation preserved. The [dictionary](DATA_DICTIONARY.md) and [changelog](CHANGELOG.md) record the schema verification. The private report stays outside Git.

- Confirmed 20 tables, 323 fields, 57 reciprocal pairs, 20 visible grid views, four formulas, two counts and no rollups. All 13 direct ownership queries matched the student backlinks. Checked scoped identifiers, missing parents, provisional evaluations, evidence and workflow links.
- Eight offline checks passed with zero failures or skips across UT-01–03, HTTP-01–02 and UI-01–03. INT-01–08 remain planned. The legacy app stayed isolated. No Airtable writes or deployment. Documentation recovery uses the pre-audit dictionary and prior Step 5.1 files.
- D15 remains open. Verify automation runs, interface permissions, import lineage, external readers and writers, ambiguous ownership and who can confirm marking and provenance. Do not infer whole-base completeness or progress from the scoped review. R07–R09 and R12–R14 remain relevant.

## Verification record · Step 5.1 application audit

16 December 2026 IST · WP-00 baseline rechecked and WP-01 application review by Codex at the owner's request. Starting and tested source was `d949a32`, matching GitHub main and the published Cloud checkout. The [architecture](ARCHITECTURE.md), [dependency map](DEPENDENCY_MAP.md) and [changelog](CHANGELOG.md) record findings. Recovery is limited to restoring the affected documentation from that revision.

- The [offline baseline](REGRESSION_TESTS.md) passed 8/8 with zero failures or skips. UT-01–03, HTTP-01–02 and UI-01–03 all matched expectations. A fresh loopback process returned health 200 with the token flag false, page 200 and state 503 as expected.
- The saved 20-table, 323-field dictionary reconciled internally, including 57 inverse pairs and the duplicate source-link label. Zero legacy IDs matched. Separate synthetic checks reproduced first-row and missing-ID selection, truncation, goal omission and misleading display or error states. These limitations remain open.
- No Airtable calls, deployment, application changes or permanent test additions. INT-01–08 remain planned. Current live schema, external execution, provenance and outstanding evaluation decisions remain unverified. Resolve D15 and review reuse decisions before closing Phase 0.

## Verification record · Setup Step 4.2

13 December 2026 · Starting point was the corrected local Family inventory. The roadmap includes all ten requested planning elements for each of seven phases. All 17 package IDs match the tracker in execution order. All 236 internal documentation links resolved. The three mocked unit tests, two isolated HTTP checks and three browser checks passed. INT-01–08 remain future cases. No live integration, production write or feature implementation occurred. Restore only the prior planning documents if revisions are needed.

## Verification record · WP-01

On 13 December 2026 the owner confirmed Family Learning OS and the active Class 9 BSEB identity. A server-filtered lookup yielded one target with a unique Student ID. The audit checked its reciprocal links, selected linked curriculum metadata, assessments and plugin declarations. No other learner's records were used. No external files were opened. Keep individual details and raw IDs outside the repository.

| Check | Evidence and next action |
| --- | --- |
| Scope and schema | All 20 tables, 323 fields and 57 reciprocal link pairs inventoried. Zero legacy ID matches. The [dictionary](DATA_DICTIONARY.md) supersedes the original inventory. |
| Integrity | Mixed synthetic and authentic references, provisional scoring under completion statuses, missing coverage links, repeated note keys and overlapping reviews require reconciliation. See R12–R14 and INT-07/08. |
| Readiness | Plugin metadata is declarative. Confirm external jobs, authorization, data provenance and consumers independently. Do not infer readiness from an enabled flag. |
| Current regression baseline | Three mocked unit tests, HTTP-01/02 and UI-01/02/03 passed with no live request. Token-free startup returned the expected 503 state. No live Family web integration was tested. |
| Recovery | Application code and Airtable were unchanged. Preserve the corrected scope safeguards during any documentation rollback. No production restore is required. |

## Historical verification record · WP-00

Source baseline and rollback point for the documentation package is `2078c1ba358bb17a7890f203be81768370b3a7b2`, matched to GitHub main. No application files, records or schema were changed. The original base attribution and live test procedure are superseded. No data restoration is involved.

| Evidence, 13 December 2026 | Result | Limit of the result |
| --- | --- | --- |
| Repository inspection and [changelog](CHANGELOG.md) | Four commits reviewed, Python 3.12.14, standard library and static HTML. No project build command. | Does not enumerate external systems. |
| Original inventory | Superseded. It described the legacy application default. | Do not reuse those mappings or run that live check. |
| [Regression guide](REGRESSION_TESTS.md) UT-01 to UT-03 | Three unittest cases passed, zero failed or skipped. | Mocked field and join contracts only. |
| Original HTTP checks | The old connectivity check used the wrong base. Offline state returned 503. | Retired. This provided no verification of the Family system. |
| UI-01 to UI-03 | All three passed in headless Chromium. Navigation, confidence, four mode placeholders and offline handling verified. | No assessment submission or writes exercised. |
| Repository documentation | Ten linked management files and the supplied engineering prompt in `AGENTS.md`. | External ChatGPT settings are a separate action. |

INT-01 through INT-08 are specified future checks and have not run. The project-goal mismatch and first-row learner selection remain open in the [risk register](RISK_REGISTER.md). All owner choices are tracked in the [decision log](DECISION_LOG.md).

## Updating progress

Append a dated verification record for each change. Include package ID, starting and tested revisions, responsible reviewer, approval reference where required, dependencies, backup or recovery point, expected versus actual results, test counts, skipped or blocked checks, remaining risk and next action. Link the changelog and update the state only after reviewing the evidence. Keep names of students, raw work, recordings, credentials and private backups out of this file.
