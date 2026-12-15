# Mayank Learning OS dependency map

**Use only Family Learning OS and only Mayank's learning data. Never access AI Engineering Career OS or any other learner's records.** The [architecture](ARCHITECTURE.md) explains why the existing application must run offline without a token. The [data dictionary](DATA_DICTIONARY.md) inventories the Family schema. The [master roadmap](MASTER_ROADMAP.md) governs implementation order.

## Family schema and proposed consumers

The 20 table names and relationships below come from metadata. The suggested uses and checks describe future work. They do not establish live ownership, authorize reads or demonstrate that a workflow is implemented.

| Upstream source | Dependency | Downstream check |
| --- | --- | --- |
| Students | Identity root with Student ID, Name, Grade, Board and reciprocal links | Confirm Mayank's unique, stable identity through an authorized source. Check Class 9 and Bihar Board context separately. Never choose by display name, row order or a roster scan. |
| Goals, Programs | Each has a direct Student link | Scope planned outcomes and program selection to Mayank before resolving any dependent content. |
| Learning Items | Reachable through Programs. Hierarchy and prerequisite links connect items. Domains, Sources and Learning Skills provide context. | Recheck subject, chapter, topic, English skills and prerequisite paths. Reject cycles, ambiguous links and paths that cannot be safely scoped. |
| Teaching Sessions, Curriculum Coverage, Learning Notes | Each has a direct Student link | Keep teaching and self-study distinct. Reconcile Coverage Status separately from note completion. Verify Version and Supersedes Note ID before following a note correction. Preserve the earlier version. |
| Assessments | Direct Student link and Status field | Review required marking and rubric coverage for quizzes, examinations and oral assessments before accepting any final status. |
| Questions | Assessment link to Assessments, with ownership inherited through that assessment | Validate the linked assessment first. Check Student Result and Marks Obtained together. Missing evaluation differs from a scored zero. Reject an absent or ambiguous parent. |
| Evidence, Mistakes, Observations | Each has a direct Student link | Trace source, assessment and correction history before using evidence for progress or remediation. Exclude synthetic activity and preserve historical observations. |
| Student Learning States, Student Skill States | Both have a direct Student link. Student Learning States includes Mastery, Confidence, Mastery Gate and Next Revision. | Separate confidence from mastery. Review evidence and gate interpretation before publishing subject or skill summaries. Note creation alone cannot advance mastery. |
| Revisions | Direct Student link and Due Date | Reconcile Due Date with Next Revision before deriving reminders or overdue work. Document which schedule governs conflicts. |
| Source Processing Jobs | Direct Student link | Verify ownership before processing input or using output. Reject an unscoped source or destination. |
| Plugin Registry | Configuration only | Never use configuration as learner identity, authorization or learning evidence. |

### Ownership checks before integration

Thirteen tables above link directly to Students through a `Student` field of type `multipleRecordLinks`. A link field can contain multiple record IDs. A match on one ID alone is insufficient.

1. Verify the approved Family base and the authorized Mayank record before any student read. Plan a source-restricted query. If it could retrieve other learners, stop.
2. Require the complete direct owner set to contain exactly Mayank. For indirect records validate the full path, including Questions → Assessments → Students and Learning Items → Programs → Students. Verify every relevant reciprocal, hierarchy, prerequisite, source and correction path before using it. Reject shared, conflicting, empty or unverified ownership.
3. Keep unrelated data out of reads, joins, caches, exports, logs and reports. Recheck recipient authorization before any parent report. Prove denial with isolated synthetic cases only.
4. Audit authorized schema metadata and owner-provided inventories of formulas, views, integrations and automations before changing a field. A missing entry in this repository does not establish that a consumer is absent.

## Legacy code dependencies for offline regression only

At `2078c1b`, [server.py](../../server.py) contains five legacy table mappings and 56 field mappings. **Zero IDs overlap the approved Family schema.** Preserve behavior using mocks without connecting this code to any base. The contracts below describe source code, not Family data.

| Dependency | Legacy downstream behavior and fixture check |
| --- | --- |
| Field IDs → `normalized_record()` | Field-ID responses map to local keys plus `record_id`. Missing fields become null. Named choices yield their names. Check nulls and false values separately. |
| Five sequential reads → `/api/state` | The client caps each table at ten pages. A handled upstream failure produces 502. Simulate errors and truncation without upstream calls. |
| First learner-state row → Mission and Home | The first equal mission ID wins. Missing IDs can compare equal. Test absent and duplicate IDs. Never reuse this selection logic to identify Mayank. |
| Active mission ID → project decisions | A nonempty ID retains all matching decisions. No newest decision is inferred. The server emits `goal`, while [index.html](../../index.html) checks `learning_goal`. Track the display mismatch separately. |
| Decision → project | Prefer the stored record ID. If unresolved, use only one unique trimmed, case-folded name match. Reject ambiguous legacy matches. Never use name fallback for learner identity. |
| Radar → display | The UI displays at most 12 entries. Verify empty and long fixture lists. |

## Safe order for a change

Start with the [tracker](IMPLEMENTATION_TRACKER.md) and roadmap acceptance criteria. Trace upstream inputs and downstream consumers, review the smallest reversible design and resolve required approvals. Preserve a recoverable private baseline. Implement and test in isolation. Run [regression tests](REGRESSION_TESTS.md) after every package and verify affected outputs. Record evidence, limitations, [changes](CHANGELOG.md), [decisions](DECISION_LOG.md) and [risks](RISK_REGISTER.md). Production changes and historical deletion require explicit approval.
