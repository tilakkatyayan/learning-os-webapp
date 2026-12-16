# Engineering decision log

Read alongside the [master roadmap](MASTER_ROADMAP.md) and [risk register](RISK_REGISTER.md). Dated entries distinguish owner instructions, observed behavior and decisions still needed. An existing implementation is evidence of how the app works today, never automatic approval for future use.

## Standing rules and existing contracts

| ID | Basis | Decision and reason | Consequence |
| --- | --- | --- | --- |
| D01 | [Owner instructions](../../AGENTS.md) | Use Airtable for student data and GitHub for application code. Use the roadmap for scope and the [tracker](IMPLEMENTATION_TRACKER.md) for progress. | Keep student records outside Git. A roadmap entry alone is no evidence that a feature works. |
| D02 | Owner instructions | Preserve learning history. Make corrections traceable and changes reversible so prior evidence can be reviewed. | Check existing schema and consumers, preserve a recovery point and obtain explicit approval before production changes. Never silently replace evidence. Historical deletion requires explicit approval. |
| D03 | Owner instructions and `ce5c1a6` | Separate activity, confidence, project work and mastery. Only eligible assessed evidence can justify a mastery result. | Exclude synthetic progress. Neither a note nor a delivery milestone earns mastery. Never finalize incomplete evaluations. |
| D04 | `ce5c1a6` and `2078c1b` | Request stable field IDs and join project decisions by stored record ID. Labels and project names can change or collide. | Preserve the unique legacy-name fallback. Keep unresolved recommendations visible. Check ID and type changes against the [dictionary](DATA_DICTIONARY.md). |
| D05 | [Current architecture](ARCHITECTURE.md) and [README](../../README.md) | The server owns the Airtable connection. The UI reads state and reports disconnection when unavailable. | Keep tokens server-side, never fabricate offline progress and preserve existing read behavior during extensions. |
| D06 | Verified Cloud setup | Bind development to loopback on port 3000. Port 8000 is reserved in Cloud and the app has no access controls. | No broad network binding or deployment follows from a successful local smoke test. |

## Owner-confirmed scope

**D07 · 13 December 2026 · Confirmed** — The owner confirmed Family Learning OS and the intended learner. Only Mayank is in scope. AI Engineering Career OS and all other learners are excluded. The lookup returned a unique Student ID at audit time. Keep the actual IDs outside version control. Never treat a profile label, a grade or first-row position as authentication.

**D14 · Engineering safeguard** — Run legacy code without a token. Its mappings have zero ID overlap with the Family schema. Use synthetic offline fixtures until the Family-specific adapter and access checks are in place. Cloud start instructions are operational guidance only. They do not narrow token permissions.

## D15 · Owner review and evidence handling

**16 December 2026 · Resolved for discovery with explicit owner approval.**

The owner approved closing Phase 0 while the historical writer and unseen integrations remain unverified. Saved destinations and relationships were corroborated. Attribution and external execution remain unknown. This records the limit of available evidence and keeps all nine baseline failures open. It grants no implementation, production access, repair, deployment or write authority.

Before a future operation could conflict with a writer, recheck the affected fields, existing integrations and retry behavior. If the design depends on unavailable evidence, stop and report that dependency. Keep an uncertain write pending and reconcile its result before any retry.

- The owner requests notes or quizzes in ChatGPT and explicitly requests Airtable updates. This is the only update workflow known to the owner. No other tool, interface, form or automation was reported in use. See the [dependency review](DEPENDENCY_MAP.md#owner-reported-workflow).
- ChatGPT may suggest grades. The owner verifies genuine work, checks outstanding marking and approves grades and corrections. A suggestion, content-generation request or previous approval cannot finalize a new attempt. Incomplete evaluation stays pending even after a review request.
- Preserve reported results, original versions and the basis of each claim. Separate validation examples from genuine work and exclude them from progress. General confidence in school records cannot settle disputed detail or establish mastery. Any future correction requires traceability and separate D13 authorization for production changes.
- No specific grade, correction or production action was approved by this policy decision. D10 still governs future detailed scoring rules.

## Open decisions

Record the owner's actual decision, date, scope, alternatives, rationale and evidence before proceeding past the listed boundary. No option below has been selected on the owner's behalf.

| ID | Before | Question and material to review |
| --- | --- | --- |
| D08 | WP-02 and WP-03 | Which identities, roles and guardians may read, evaluate, correct or receive work? Approve the isolation, recovery and retention model, including loss of guardian access. |
| D09 | WP-04 | Which academic year, medium, subject choices and authoritative syllabus editions apply? Record a source reference and reconciliation for each subject before publishing coverage figures. |
| D10 | WP-09 through WP-11 | Who can evaluate and finalize work? Approve required rubric items, absences, partial credit, corrections, eligible evidence and mastery calculations. Review worked examples with missing results and zero marks. |
| D11 | Any oral media capture | Is recording necessary? Review consent, access, retention and removal obligations first. Use written observations while recording is undecided. |
| D12 | WP-14 in Phase 4, WP-13 in Phase 5, WP-15 and WP-16 in Phase 6 | Which review intervals, reporting periods, time zone, denominator rules and authorized delivery channels should apply? Review a redacted example tied to the same dashboard period. |
| D13 | Each production operation | What exact data, fields, users, environment and time window may be affected? Record explicit approval, tested backup, rollback plan and verification. A prior approval never covers a different operation by default. |

## Keeping the record

Append a dated outcome with its decision ID and affected package. Reference approval evidence without copying private messages or learner data. If a later decision changes one above, link both entries and mark the earlier decision superseded. Update the affected contracts, tests and tracker.
