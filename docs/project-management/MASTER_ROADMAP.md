# Mayank Learning OS master roadmap

Build a reliable learning system for one Class 9 Bihar Board student across **every enrolled subject**. Preserve the existing application and student history. This roadmap governs implementation. The [implementation tracker](IMPLEMENTATION_TRACKER.md) governs progress, Airtable governs student data and GitHub governs application code. The [owner’s instructions](../../AGENTS.md) apply to every phase.

**Discovery was approved on 16 December 2026.** See the [Phase 0 gate](IMPLEMENTATION_TRACKER.md#phase-0-completion-gate) and [D15](DECISION_LOG.md) for the scope of approval. All later designs depend on the discovery findings. Nothing here authorizes live changes, a release or sending a report.

| Implementation phase | Work packages in execution order | Result to demonstrate |
| --- | --- | --- |
| 0 · Discovery | WP-00 → WP-01 | Existing workflows, gaps and evidence quality understood |
| 1 · Safety | WP-02 → WP-03 | Recovery, provenance, assessment validation, relationships and isolated access |
| 2 · Learning activity | WP-04 → WP-05 | Traceable activity timeline, specialized links and migration rehearsal |
| 3 · Content and homework | WP-06 → WP-07 | Versioned partial and complete notes, homework and a reusable question bank |
| 4 · Monitoring and vocabulary | WP-08 → WP-14 | Full curriculum mapping, subject dashboards and vocabulary bank |
| 5 · Assessment and adaptation | WP-09 → WP-10 → WP-11 → WP-12 → WP-13 | A defensible evaluation leads to a traceable next action |
| 6 · Reporting and automation | WP-15 → WP-16 | Authorized reporting with reconciled figures and safe retries |

The owner’s implementation instructions refine the sequence. Phase 1 checks historical evaluation integrity. Phase 5 owns the assessment engine and mastery rules. WP-04 establishes just enough versioned curriculum identity to link activities safely. Full subject reconciliation belongs to WP-14 in Phase 4. Preserve the existing package IDs. WP-14 delivers activity dashboards in Phase 4. WP-13 adds assessed indicators to those dashboards only after the Phase 5 evidence checks pass.

## Rules for every package

Follow **Understand → Audit → Design → Review → Backup → Implement → Test → Verify → Document**, one package at a time.

1. Read the [architecture](ARCHITECTURE.md), [dictionary](DATA_DICTIONARY.md) and [dependency map](DEPENDENCY_MAP.md). Trace upstream writers and downstream consumers. Compare the need against existing fields, tables, workflows and integrations. Reuse working equivalents. Extend only verified gaps. Do not duplicate a structure.
2. Use only **Family Learning OS** and only Mayank’s authorized records. Never access AI Engineering Career OS or another learner. Keep the legacy server token-free and offline. Use isolated artificial examples for tests. Never count synthetic activity as real progress.
3. Review the [risks](RISK_REGISTER.md) and [decisions](DECISION_LOG.md). Stop and explain any unresolved owner decision before the affected action. Preserve a source revision and a tested, private recovery point before changes. Prefer incremental, reversible work.
4. Never modify production data without explicit approval for that operation, including restoration. Historical deletion needs separate explicit approval. Never silently overwrite evidence. Link corrections to originals. Never infer mastery from notes or finalize incomplete evaluation.
5. After **each** package run the [offline baseline](REGRESSION_TESTS.md) covering UT-01–03, HTTP-01–02 and UI-01–03, plus the phase checks below. INT tests are planned acceptance cases. Record actual results and unrun checks separately. Keep evidence redacted.
6. Update the tracker, [changelog](CHANGELOG.md) and affected contracts. A phase closes only after every package passes its acceptance criteria, required tests and recovery checks, with decisions and evidence recorded. An unverified requirement stays open.

## PHASE 0: System discovery and baseline

**Objectives** · Establish what works today, where equivalent functionality already exists and which questions must be answered before design.

**Dependencies** · Owner scope D07, safety constraint D14, current repository revision and authorized Family metadata. Resolve D15 before closing this phase.

**Affected components** · Python server, HTML interface, test fixtures, Cloud startup, Family schema, views, linked records, plugin registry and external readers and writers.

### Work packages and individual steps

1. **WP-00 · Repository context**
   - Record the source revision, startup path, expected offline response and current Home, Mission, Projects and Radar behavior.
   - Compare source table and field IDs against the Family schema. Preserve the existing offline contracts and document mismatches.
2. **WP-01 · Learner and workflow audit**
   - Verify the approved learner boundary and each ownership path. Inspect current forms, views, scripts, jobs, automations, exports and reports through authorized evidence. Distinguish registry declarations from verified execution.
   - Trace existing teaching, note, homework, assessment, English, revision and reporting workflows. Identify duplicates, missing links, provisional results, synthetic material and mixed records without editing them.
   - For each later requirement record the current equivalent, producer, consumers, key, unit, history rule, gaps and disposition. Choose reuse, extension, new work or deferral with a reason. Record unknowns and resolve blockers with the owner.

**Discovery outcome** · WP-00 and WP-01 are verified within the approved scope. External attribution remains unknown. A reported workflow, registry status or saved destination cannot establish execution. Row order remains an open legacy defect. The approved learner identification used a scoped lookup.

**Risks** · R02, R03, R12–R14. An accessible base or an enabled plugin can be mistaken for a working integration.

**Acceptance criteria** · Reconcile the current 20-table, 323-field inventory or explain drift. Account for all 57 reciprocal pairs and verify the legacy mismatch. Establish traceability from each proposed capability to a reviewed finding. No student identity depends on row order.

**Required tests** · Run the baseline. Cross-check field IDs, types, inverse links and duplicate labels. Verify offline health and the expected disconnected state. Compare a declared plugin with evidence of actual execution. Record any missing evidence explicitly.

**Rollback plan** · Revert only inaccurate documentation or local setup instructions to the last verified safe revision. Retain scope restrictions. Discovery makes no production writes.

**Completion conditions** · WP-00 and WP-01 are verified, D15 is resolved, and the dependency inventory and reuse decisions have been reviewed. Revise subsequent packages against these findings before proceeding.

## PHASE 1: Data integrity and safety

**Objectives** · Protect history, separate authentic and test material, and prove access controls before using learner data in the application.

**Dependencies** · Phase 0 findings and D08 for access, recovery and retention. D13 applies to each proposed production operation.

**Affected components** · Students, learner links, Evidence, Assessments, Student Learning States, Learning Notes, server access checks, credential scope and static assets.

### Work packages and individual steps

1. **WP-02 · Safe development and recovery**
   - Rehearse backup and restore in isolation. Compare record counts, identifiers, versions and link sets. Protect backups outside the served checkout.
   - Design claim-level handling for confirmed, provisional, synthetic, mixed and unresolved inputs. Preserve a confirmed total while excluding unrelated validation answers. Keep originals available through corrections.
   - Check assessment completeness, ambiguous links and missing ownership in artificial examples. Withhold finality on incomplete or disputed inputs.
   - Check for existing provenance and retry controls. Rehearse duplicate submission and conflicting versions without altering real rows.
2. **WP-03 · Access and compatibility**
   - Reuse or adapt a verified reader if one exists. Require an approved Family base, stable learner identity and authorized role before requesting data. Reject absent, ambiguous and multi-owner paths. Never fall back to the legacy default.
   - Limit served files to intended assets. Exercise field drift, pagination and unavailable sources. Preserve existing navigation, mode behavior and project links in fixtures. Resolve the project goal key mismatch in isolation.

**Risks** · R01–R08 and R12–R14. Overbroad credentials, retries or a partial response could expose data, duplicate history or distort totals.

**Acceptance criteria** · Recovery reproduces the original fixture and relationships. Repeated requests have one logical effect. Unrelated identities, assets and bases remain inaccessible. Incomplete reads are flagged and excluded from complete reports.

**Required tests** · Baseline plus INT-01, INT-02, INT-05 and INT-07. Inject a wrong base, revoked role, missing owner, duplicate ID, hostile mode text, upstream timeout and eleventh page. Assert no unapproved network request and no silent truncation.

**Rollback plan** · Disable the new reader and mutations. Return to token-free offline behavior. Keep corrected evidence and audit history intact. Rehearse recovery on a copy only.

**Completion conditions** · A recovery rehearsal and denial tests pass. The reviewed evidence policy explains how to handle mixed claims. No unresolved critical access issue can affect Phase 2.

## PHASE 2: Unified Learning Activity system

**Objectives** · Provide one consistent history of teaching and self-study that can also reference practice, homework, notes, assessments and revision. An activity records what happened. Mastery requires a separate evidence decision.

**Dependencies** · Phase 1 isolation, D09 for the syllabus and Phase 0 findings about existing logs. A unified view may be sufficient. A new Airtable table is not assumed.

**Affected components** · Programs, Domains, Learning Items, Learning Skills, Curriculum Coverage, Teaching Sessions, Observations, existing activity sources and the student timeline.

### Work packages and individual steps

1. **WP-04 · Curriculum identity for activities**
   - Establish versioned subject, chapter and topic references for the activity examples under D09. Record unresolved syllabus sources for WP-14. Do not publish completeness figures.
   - Use stable keys and retain syllabus versions. Flag missing units, cycles and unverified source coverage. Preserve old topic links across edition changes.
2. **WP-05 · Unified activity, teaching and self-study**
   - Map each source to learner, curriculum version, topic, activity type, time, duration, state, source ID, provenance and optional evidence reference. Define what counts as one event when several sources describe it.
   - Support plan, start, pause, resume and finish with objective, mode, checkpoint and next action. Distinguish a teacher-led session from self-study.
   - Define an activity schema and specialized source links. Dry-run migration on isolated examples and compare keys, counts, duplicates, durations and unmapped items. Preserve original IDs and retain an undo mapping. Actual migration needs separate approval.
   - Reconstruct a chronological history and follow an entry back to its source. Preserve a correction trail. Do not add time twice when a practice attempt occurs inside a session.

**Risks** · R02, R07–R09 and R11. Repeated topic names, retries and imported sessions can double-count time or connect work to the wrong chapter.

**Acceptance criteria** · Each example links to its versioned curriculum reference or is explicitly unresolved. Replaying migration creates no duplicate or changed total. An activity survives reload with the same identity and checkpoint. Replaying closure produces one completion. Study time, coverage and mastery remain independent.

**Required tests** · Baseline plus INT-01–03. Use two subjects with the same topic name, a new syllabus edition, a session containing practice, a repeated close request and an event with no verified owner. Check time totals and retained links.

**Rollback plan** · Disable the unified view and resume reading original sources through verified paths only. Restore the preceding curriculum mapping and preserve versioned activities and unresolved links.

**Completion conditions** · A teaching session and an independent session can each be traced across restart, correction and aggregation. The activity definition and subject map are documented for later packages.

## PHASE 3: Learning content and homework lifecycle

**Objectives** · Make partial and complete learning materials traceable to sources. Give practice and homework an identifiable assignment, attempt and feedback history.

**Dependencies** · Phase 2 curriculum and activity contracts. Use Phase 0 evidence to determine whether existing notes, practice sets, session homework text or external tools already cover each step.

**Affected components** · Sources, Source Processing Jobs, Learning Notes, Curriculum Coverage, Teaching Sessions, Questions, learning activities and assignment views.

### Work packages and individual steps

1. **WP-06 · Sources and versioned notes**
   - Distinguish candidate from verified sources using field IDs. Check syllabus references, edition, chapter, page coverage, retrieval evidence and missing concepts before claiming completeness.
   - Save a partial note, resume it, mark covered and outstanding sections, and review a complete version. Keep coverage status independent from editorial approval.
   - Link superseding versions, preserve previous text and flag ambiguous Note ID and Version pairs. Keep a source failure visible.
2. **WP-07 · Practice questions and homework**
   - Review the existing Questions table as a question bank. Distinguish reusable prompts and versions from individual answers and attempts. Preserve earlier wording and marks when reusing prompts.
   - Associate questions, instructions and feedback with a topic. Distinguish optional practice from assigned work and capture the due date and permitted attempts.
   - Trace assignment, attempt, submission, return, feedback, correction and resubmission. Retain earlier attempts. Derive overdue status separately from marking status.
   - Link work to the activity history once. Send any graded result to the later assessment process. Until that process is verified, show evaluation as pending.

**Risks** · R07, R09, R11 and R14. Duplicate notes, a missing chapter or a resubmission could inflate coverage or replace earlier work.

**Acceptance criteria** · Every reviewed note can be traced to its source and earlier versions. A partial note identifies missing material. A homework submission can be returned and corrected without losing history. No note or submission alone earns mastery.

**Required tests** · Baseline plus INT-01, INT-03 and the note and source cases of INT-08. Exercise inaccessible pages, duplicate versions, late submission, repeated upload and corrected work. Verify that the original remains readable and the feedback attaches to the correct attempt.

**Rollback plan** · Disable the affected workflow, return to the prior verified content view and suspend pending processing jobs. Preserve submissions, version links, review decisions and retry history for reconciliation.

**Completion conditions** · Demonstrate one complete and one partial note, a practice retry and a corrected homework cycle. Document source gaps and prove that coverage and assessment remain separate.

## PHASE 4: Subject-wise monitoring and vocabulary

**Objectives** · Show daily learning and gaps for each subject. Support English vocabulary, grammar, reading, writing and speaking with a traceable practice history.

**Dependencies** · Phases 2 and 3, approved curriculum D09 and the reporting period, time zone and denominator rules from D12. Assessment-derived indicators depend on Phase 5.

**Affected components** · Learning Skills, Student Skill States, glossary or vocabulary resources, Learning Items, learning activities, homework, Curriculum Coverage and subject dashboards.

### Work packages and individual steps

1. **WP-08 · English skills and vocabulary**
   - Audit existing glossary, skills and language exercises. Link each word to its meaning, usage example, source context and practice history. Distinguish different meanings of the same word.
   - Practise recall in context and record retries. Connect grammar exercises, reading comprehension, written responses and speaking prompts to feedback and mistakes.
   - Support speaking without audio storage. Keep formal oral evaluation for WP-10. Provide practice prompts without asserting assessed proficiency.
2. **WP-14 · Curriculum mapping and subject-wise monitoring**
   - Complete the WP-04 mapping under D09 for every enrolled subject. Reconcile academic year, medium, electives, authoritative syllabus, textbook editions, chapters, topics, prerequisites and skills. Report gaps explicitly before calculating coverage.
   - For every enrolled subject, show chapter and topic coverage, teaching and self-study, partial notes, missing work, overdue homework and pending evaluations. Link each metric to its underlying records.
   - Use the approved subject and period denominator. Show unknown coverage when source completeness is unresolved. Keep synthetic work out of real summaries.
   - Defer assessed scores, mastery, mistake trends and adaptive review priorities until Phase 5 verifies their sources. Show unavailable values explicitly.

**Risks** · R02, R08–R11 and R14. Repeated words, cross-subject names and incomplete syllabus data can distort totals. Oral practice creates privacy risks if captured unnecessarily.

**Acceptance criteria** · Every enrolled subject reconciles against its approved source. Each subject’s counts reconcile with its source activities for a selected period. Unverified coverage stays unknown. All five English skills have a practice and feedback path. Repeated practice never awards assessed mastery.

**Required tests** · Baseline plus INT-02, INT-03 and INT-05. Compare the complete subject map to approved editions and flag missing, duplicated and superseded units. Compare two meanings of one word, a retry, a missing syllabus denominator, an empty subject, a time-zone boundary and a speaking exercise with recording disabled. Validate dashboard totals against a hand-counted fixture.

**Rollback plan** · Restore the prior verified activity view, disable affected metrics or prompts and retain vocabulary attempts and feedback. Withhold incorrect figures until reconciled.

**Completion conditions** · Demonstrate all five English workflows and a source-to-dashboard reconciliation for every enrolled subject. Record the remaining Phase 5 indicators explicitly.

## PHASE 5: Assessment, evidence and adaptive learning

**Objectives** · Finalize only complete evaluations. Trace mastery, mistakes and revision decisions to eligible evidence. Explain why each next learning action was selected.

**Dependencies** · Phases 1–4, D10 for evaluation and mastery, D11 before recording any oral media, and D12 for calendar and review intervals.

**Affected components** · Assessments, Questions, Evidence, Mistakes, Observations, Student Learning States, Student Skill States, Revisions, activity history and subject dashboards.

### Work packages and individual steps

1. **WP-09 · Quizzes and examinations**
   - Define scope, questions, maximum marks, attempt identity, reviewer and rubric version. Distinguish a scored zero, absence, skipped work, provisional marks and an unevaluated response.
   - Require a documented disposition for every item and reconcile totals before finalization. A Completed or Reviewed label alone is insufficient. Preserve original evaluations and linked corrections.
2. **WP-10 · Oral assessments**
   - Capture prompts, observations, independent versus prompted responses, rubric criteria and feedback, including English speaking.
   - Retain written observations by default. Keep missing criteria pending. Verify authorization, consent and retention before any recording.
3. **WP-11 · Learning evidence and mastery**
   - Trace learner, topic, attempt, evaluation, reviewer, evidence source and calculation version. Separate confirmed aggregate claims from synthetic answer details.
   - Apply approved eligibility and conflict rules. Reproduce each result. Show unknown when evidence is absent. Preserve confidence as a separate signal.
4. **WP-12 · Mistake tracking and remediation**
   - Link a mistake to the response, topic, cause and corrective exercise. Keep an unsuccessful recheck open.
   - Require a successful recorded recheck for resolution. Reopen recurring mistakes without discarding previous outcomes.
5. **WP-13 · Adaptive learning and revision**
   - Compare existing adaptation decisions, prerequisite logic and revision schedules. Reconcile Next Revision with Due Date and document how conflicting signals are handled.
   - Select a next action such as reteach, practise, review or advance. Record evidence, rule, reason and any reviewer override. Withhold automatic advancement where evidence conflicts or is incomplete.
   - Preserve earlier schedules when rescheduling. Add verified assessment, mastery, mistake and review indicators to WP-14 dashboards. Reconcile activity-only and assessed views.

**Risks** · R07–R10, R13 and R14. Missing marks, interpretation of synthetic material and duplicate revision dates can misdirect teaching or disclose oral evidence.

**Acceptance criteria** · No incomplete assessment is final. Corrections reproduce their calculated effect exactly once. A confirmed aggregate can survive without endorsing unrelated item-level evidence. Each resolved mistake has a recheck. Every recommendation and assessed dashboard figure has a traceable basis.

**Required tests** · Baseline plus INT-01–05, INT-07 and the revision case of INT-08. Test a partially marked quiz, an exam correction, missing oral criterion, conflicting evidence, replay, failed recall, prerequisite gap, overdue reschedule and repeated mistake. Compare expected decisions and dates with approved examples.

**Rollback plan** · Pause promotion and scheduling, hide affected indicators and return to the last verified rules and manual review. Retain attempts, calculation versions, corrections and prior schedules. Rehearse recomputation only in isolation.

**Completion conditions** · Verify a written and an oral attempt through evidence, remediation, recheck and revised recommendations. Sign off the worked examples, explain any withheld values and reconcile the completed dashboard before reporting.

## PHASE 6: Parent reporting, automation and analytics

**Objectives** · Give the authorized guardian actionable subject summaries, reliable trends and safe reminders. Demonstrate recovery before considering any release.

**Dependencies** · Phase 5 verified indicators, WP-14 dashboards, D08 recipient permissions, D12 reporting and delivery rules, and D13 for each production operation. Confirm actual plugin behavior from the Phase 0 inventory.

**Affected components** · Parent views, subject summaries, analytics calculations, access checks, report history, scheduled jobs, Plugin Registry, audit records and recovery procedures.

### Work packages and individual steps

1. **WP-15 · Parent reports and analytics**
   - Summarize the reporting period by subject, including coverage, pending work, evaluated results, revision due, recurring mistakes, strengths and suggested support. Separate reported totals from independently verified evidence.
   - Compare trends only across compatible denominators, syllabus versions and evaluation rules. Show gaps explicitly. Reconcile every figure against the same dashboard period.
   - Check the recipient at generation and delivery. Exclude raw evidence, recordings, private notes and unrelated records. Label corrected reports and retain the earlier version securely.
2. **WP-16 · Automation and operational readiness**
   - Audit existing schedulers before adding jobs. Design dry runs for reminders and reports using learner, recipient, period and event identity. Handle retries, missed runs, late changes and time zones without duplicate delivery.
   - Recheck access before dispatch. Suppress incomplete summaries, log failures without sensitive payloads and provide a manual fallback and stop control. Test with a local delivery substitute only.
   - Rehearse the entire journey from a topic session through corrected assessment, revision and parent summary on phone and desktop. Verify recovery and document a go/no-go recommendation.

**Risks** · R01, R04, R07, R08, R10, R11 and R13. Revoked access, duplicated jobs or incomparable periods can expose private information or misrepresent progress.

**Acceptance criteria** · Reports agree with dashboards and distinguish incomplete evaluation from zero. No unauthorized recipient sees a report. Retries produce one intended output. Missing or incompatible source data suppresses misleading trends. A failed job can be stopped and resumed safely.

**Required tests** · Baseline plus INT-02, INT-05, INT-06 and INT-07. Simulate access revocation after scheduling, provider outage, duplicate delivery, changed marks, an empty period and a syllabus change. Demonstrate backup recovery and compare regenerated totals. No real messages are sent.

**Rollback plan** · Stop jobs and dispatch first. Withhold affected reports, preserve delivery history, return to approved manual review and restore the previous verified reporting rules. Reconcile pending jobs before restarting. No automatic production restore or resend.

**Completion conditions** · Complete a redacted end-to-end rehearsal, verify every subject, document recovery and review R01–R14. Record evidence of critical risk closure and outstanding issues. Approval to publish, deploy, change production data or communicate externally remains a separate decision.
