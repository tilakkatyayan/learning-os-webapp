# Mayank Learning OS architecture

**Family Learning OS is the only approved Airtable base. Mayank is the only in-scope learner.** Never access AI Engineering Career OS or any other learner's data. Keep the current application offline. The [master roadmap](MASTER_ROADMAP.md) governs implementation, and the [dependency map](DEPENDENCY_MAP.md) describes the checks each change needs.

## Legacy application and safe local use

[server.py](../../server.py) and [index.html](../../index.html) at `2078c1b` implement a legacy read-only interface. **None of the five table IDs or 56 field IDs in the code match Family Learning OS.** Changing `AIRTABLE_BASE_ID` alone cannot connect the app to the intended schema. The code also picks the first learner-state row without an owner filter. An HTTP success from that implementation would prove neither correct base selection nor Mayank's identity.

Use only this token-free command from the repository root for local development. Start a fresh process and do not reuse a server that may have inherited credentials.

```bash
env -u AIRTABLE_TOKEN HOST=127.0.0.1 PORT=3000 python3 -B server.py
```

Do not use `start.sh` because it requires a token. No asset build, new package, local database or worker is needed. The server has no access controls and can serve files below the checkout root. Keep it on loopback, keep secrets and backups outside that root, and never expose the server publicly.

| Request to the offline server | Expected result |
| --- | --- |
| `GET /` | 200 with the static HTML, inline CSS and JavaScript |
| `GET /api/health` | 200 with `ok` true and `airtable_configured` false. Stop if the token flag is true. |
| `GET /api/state` | 503 before any upstream call. The interface shows a disconnected message without generating progress. |

The existing browser requests health, then state on load. Preserve its Home, Mission, Projects and Radar behavior through isolated fixtures. Teacher, Visualize, Challenge and Interview change the local mission view. **Begin** displays a placeholder. There is no submission, audio capture, checkpoint write or mastery update. See the [regression checks](REGRESSION_TESTS.md) for verification.

## Family Learning OS design for review

The [data dictionary](DATA_DICTIONARY.md) records **20 tables and 323 fields**. Schema metadata establishes structures and links. It cannot verify Mayank's record, the ownership of any row, evaluation completeness or the correctness of any score. The following design is proposed and has no live connection in this app.

```text
Student or authorized parent
  → authenticated local application
  → server checks role, Mayank identity and requested operation
  → Family-only data adapter with scoped queries and validated links
  → permitted fields for the requested page or report
```

1. **Enforce scope before access.** Restrict the server to the approved Family base, an independently verified stable Mayank identifier and the minimum authorized fields. Reject any other base, missing identity, ambiguous identity or unsupported unfiltered request before fetching student data. Never fall back to the legacy configuration, a name search or row order.
2. **Verify every link.** For learner records, require exactly one owner and verify that all paths resolve to Mayank. Reject missing, conflicting, unresolved or shared ownership. Scope access at the source. Never fetch a roster or unrelated rows to filter in the browser. If ownership cannot be established safely, stop.
3. **Preserve distinctions.** Track teaching, self-study, homework, practice, notes and curriculum coverage separately from assessed outcomes. Keep written and oral attempts pending until all required marking and rubric checks are complete. Only authentic, eligible evidence under an approved rule can support mastery. Preserve earlier versions on correction.
4. **Limit disclosure.** Return only the authorized view. Subject dashboards and parent reports must keep coverage, pending work, evaluated results, mistakes, revision dates and mastery distinct. Exclude synthetic work and never expose unrelated records. Limit static serving to approved assets before enabling access.

Verify the design first with isolated synthetic fixtures, including denied requests and conflicting links. The application must remain offline until a scoped adapter and its authorization checks have been reviewed, implemented and verified. No production change, historical deletion or deployment is authorized by this design.
