# Mayank Learning OS risk register

All entries are open. Priorities and owners are proposed for planning. **Critical** risks threaten student privacy, history or the validity of reported results. Resolve them before enabling the affected workflow. **High** risks can misdirect learning or break existing workflows. Test them in the relevant work package.

## Current application

The baseline is commit `2078c1b`. The observations below come from [server.py](../../server.py), [index.html](../../index.html) and [test_server.py](../../test_server.py). They describe possible failures, not reported incidents.

| ID and priority | Risk and current controls | Proposed owner | Response and verification |
| --- | --- | --- | --- |
| R01 · Critical | Anyone who can reach the server can request learner state and files under the checkout. The cloud startup command binds to loopback, but the application defaults to all interfaces and has no sign-in. | Backend maintainer | Keep development local and sensitive files outside the checkout. Before sharing, restrict served assets and enforce authentication and learner access on the server. Verify anonymous requests cannot retrieve state or repository files. |
| R02 · Critical | The first learner-state row and first matching mission drive the UI. A row reorder, duplicate or missing ID could select the wrong work. Projects are returned without learner filtering. | Data maintainer | Enforce the confirmed Mayank-only scope within Family Learning OS. Disallow personal-base fallback. Define explicit ownership and reject ambiguous matches. Test reordered rows, missing IDs and two isolated learners. Verify each sees only their own work. |
| R03 · High | The server uses stable field IDs, but missing fields can appear as empty values. The project decision API returns `goal` while the UI reads `learning_goal`. A decision goal can disappear despite a successful request. | Integration maintainer | Reconcile the [data dictionary](DATA_DICTIONARY.md) with the authorized schema before adding fields. Check required IDs and types. Use a mocked decision with a goal to verify the API and rendered text agree after a fix. |
| R04 · High | A failure in any of the five Airtable reads can stop the whole page from loading. Health checks only confirm token presence. The client stops after ten pages per table, even if another page exists. | Backend maintainer | Check state as well as health. Simulate timeouts, rate limits and an eleventh page. Preserve the offline warning. Either retrieve the complete set or surface an incomplete result and exclude it from report totals. |
| R05 · High | The UI escapes text, but the suggested mode is interpolated into an inline click handler. Unexpected Airtable text can alter button behavior. | Frontend maintainer | Accept only supported modes and bind events separately from text. Test quoted, blank and unknown values in local fixtures. Confirm all four mode buttons still work. |
| R06 · High | School features could break Home, Mission, Projects or Radar. The three unit tests exercise selected data mappings and joins, leaving browser behavior uncovered. | Engineering coordinator | Trace both directions in the [dependency map](DEPENDENCY_MAP.md). Run [regression checks](REGRESSION_TESTS.md) after every package. Compare navigation, offline behavior and project links with the baseline. Revert the affected code change if necessary. |

## Family audit findings

| ID and priority | Risk and current controls | Proposed owner | Response and verification |
| --- | --- | --- | --- |
| R12 · Critical | The legacy default points at the personal base. The existing credential can see more than the approved base. No application mapping matches Family. | Environment owner | Use token-free local startup. Restrict a dedicated read credential to Family Learning OS and verify server-side learner isolation separately. Test denial of unexpected base IDs and ambiguous student links. |
| R13 · Critical | Synthetic validation detail and an authentic aggregate can coexist in a record. Status and percentage fields cannot establish finality. | Assessment lead | Classify each claim and relationship independently. Preserve confirmed totals while withholding unrelated item-level evidence. Exercise INT-07 before reporting. |
| R14 · High | Repeated note keys, missing coverage links, a learning item without a program and colliding review dates can inflate totals. Two source link fields share the same label. | Data maintainer | Use Airtable record and field IDs. Verify source roles and version ancestry. Flag ambiguous links and repeated dates for review without removing originals. Exercise INT-08. |

## Planned school workflows

These safeguards are design requirements for future work. The current web app reads Airtable and has no assessment submission or evidence-writing path.

| ID and priority | Failure to prevent | Proposed owner | Mitigation and proof required |
| --- | --- | --- | --- |
| R07 · Critical | Imports, corrections or retries erase history, duplicate records or silently replace evidence. | Data maintainer | Inspect the existing schema and automations, check for equivalent fields, and rehearse backup and recovery in isolation. Keep corrections linked to originals. Replay a submission and verify one logical result with history intact. Obtain explicit approval before any production change, including restoration or deletion. |
| R08 · Critical | Synthetic attempts inflate progress or appear in parent reports. | Test lead | Isolate fixtures from live records and retain data provenance. Test a mixed local dataset. Adding synthetic results must leave mastery, revision queues, dashboard totals and reports unchanged. |
| R09 · Critical | A partial evaluation becomes final, or notes, confidence and project completion increase mastery. | Assessment lead | Require complete evaluation of every required item, including oral rubrics. Trace mastery changes to eligible assessed evidence. Test missing marks, pending review, complete and partial notes and confidence changes. None alone may finalize an attempt or grant mastery. |
| R10 · Critical | A parent sees another learner’s report, or oral evidence is retained or distributed unnecessarily. | Project owner | Define authorized recipients, consent and retention before capture or sharing. Minimize stored media. Test denied access for an unrelated account and a revoked recipient using synthetic records. Verify reports omit raw recordings. |
| R11 · High | Missing subjects, duplicated topics or a changed syllabus distort coverage and revision schedules. | Curriculum reviewer | Reconcile the academic year, subjects, language options and chapter lists with the applicable Bihar Board Class 9 syllabus. Test repeated topic names across subjects and confirm earlier evidence remains tied to its original syllabus version. |

## Review and escalation

Before each package, identify affected risk IDs and record the intended checks in the [implementation tracker](IMPLEMENTATION_TRACKER.md). After testing, record the revision, result and remaining exposure without student data or credentials. Close a risk only with verification evidence.

If an unexpected disclosure, production write or invalid result is suspected, stop the affected operation and withhold the report. Preserve redacted diagnostics, notify the project owner and document the decision in the [decision log](DECISION_LOG.md). Do not delete records or restore production data as an automatic rollback.
