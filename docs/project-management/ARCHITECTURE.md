# Mayank Learning OS architecture

**Step 5.1 · Application audit · 16 December 2026 IST · Roadmap Phase 0**

**Keep the application offline.** Only Family Learning OS and Mayank are in scope. Never access AI Engineering Career OS or another learner. The server defaults to the excluded base, accepts unauthenticated requests and selects the first state row. **Zero of its five table IDs and zero of its 56 field IDs match the Family inventory.** Setting a different base ID cannot repair this integration.

The published Codex Cloud configuration, checkout and GitHub `main` matched [d949a32](https://github.com/tilakkatyayan/learning-os-webapp/commit/d949a32bbc281c900acec387a42020d0f465cdb7) at audit time. Application, launcher, tests and README matched `2078c1b`. This review covers all tracked code, the saved [Family schema](DATA_DICTIONARY.md) and offline checks. No live Airtable call, record change, feature work or application deployment occurred. See the [dependency map](DEPENDENCY_MAP.md) for individual data paths and regression risks.

## What runs today

```text
Browser                           One Python process
GET /                         →   Handler → index.html with inline CSS and JavaScript
load() → GET /api/health      →   process token presence only
       → GET /api/state       →   no token → 503 → offline message
                                  with token → live_state()  [disabled for this project]
                                    → legacy Airtable REST reads in sequence
                                    → normalize fields, select state, join related rows
                                    → one JSON response
APP.data → Home, Mission, Projects, Radar
APP.mode → Mission → Begin → local message only
```

The only application code is [index.html](../../index.html) and [server.py](../../server.py). There is no frontend framework, compilation, package manifest, ORM, local database, cache service or separate worker. Python uses the standard library. Cloud ran Python 3.12.14. Chromium and Playwright are tools for the [offline checks](REGRESSION_TESTS.md), outside the app runtime.

### Frontend and learning workflows

[index.html, lines 1–43](../../index.html#L1-L43) defines a mobile layout up to 520 px wide. Four sections share one document. `show()` switches visibility and active navigation. There is no URL router, browser storage or session restore. Reloading clears the selected mode and fetches again.

On page load, [load()](../../index.html#L65-L66) fetches health, reads JSON and displays a temporary token indicator. It then requests state even when the token flag is false. After a successful state response it sets `APP.data` and renders **all four** sections in order, including hidden ones. Changing tabs does not refetch. There is no polling or automatic retry.

| View | Behavior and calculation | Limit of the result |
| --- | --- | --- |
| [Home](../../index.html#L44-L51) | Title uses mission name, then the state's mission value, then “No active mission”. Goal comes from the mission. Subject, topic, available time, energy, understanding, weakness and checkpoint come from state. The final connection label follows `connected`. | The UI labels any truthy connection “Live Airtable” without checking `source`, freshness, ownership or completeness. A checkpoint is display text. |
| [Confidence](../../index.html#L48-L54) | Bar width converts the value with JavaScript `Number`, falls back to zero and clamps to 0–100%. Home and Mission append % to the original value unless null or absent, when they show a dash. | A fixture of 125 gave 125% text and a 100% bar. Null gave a dash and a 0% bar. No scores are averaged. Confidence cannot establish mastery. |
| [Mission](../../index.html#L52-L55) | Home Start uses state mode or Visualize. Teacher, Visualize, Challenge and Interview select a mode in memory. The card prefers that selection, then state mode, then Visualize. It shows difficulty, name or topic, goal, constraints and confidence. | The mission's own mode does not drive this choice. Begin shows a 2.2-second message. No instruction engine, artifact loader, answer submission, recording, evaluation, checkpoint save or evidence write follows. |
| [Projects](../../index.html#L56-L61) | Lists matching decisions and the entire returned portfolio. Architecture, Code, Tests, Deployed and Observed use truthiness. Interview readiness is separate. The action, reason and mastery mutation are descriptive. | Missing and false flags look alike. A string containing “false” appears complete. The server emits `goal` on decisions while the UI checks `learning_goal`. The portfolio's own goal still renders. There is no progress percentage or mastery mutation. |
| [Radar](../../index.html#L62-L64) | Shows the first 12 entries in response order, with technology, status, category, relevance, learning value and decision. | No ranking or paging. Fallbacks hide zero relevance and false decisions. Empty lists display a message. |

There is no subject dashboard, syllabus denominator, assessment total, revision schedule or parent report computed by this interface. Existing Family structures for those needs are described [separately](DEPENDENCY_MAP.md#family-workflows-and-reuse-review). The presence of a mode, label or stored field alone cannot verify a learning workflow.

### Backend and routes

[Handler and startup](../../server.py#L193-L249) use `ThreadingHTTPServer` and `BaseHTTPRequestHandler`. A request runs synchronously in its handler thread. The app implements only GET. It compares the raw path exactly, so adding a query string to an API route bypasses that branch. Standard unsupported methods return 501. The JSON helper produces UTF-8 with `Content-Length` and `Cache-Control: no-store`. Successful static responses also disable caching.

| Request | Response | Meaning |
| --- | --- | --- |
| `GET /` or `GET /index.html` | 200 HTML | Local page, independent of Airtable. |
| `GET /api/health` | 200 JSON with `ok: true` and `airtable_configured` | Checks for a nonempty token only. No check of base, permissions, learner, data or uptime. |
| `GET /api/state` without a token | 503 JSON with `ok: false` and `error` | Expected safe result. No upstream request or substitute state. |
| `GET /api/state` with a token, inspected in code and mocks only | 200 with `connected`, `source`, `state`, `mission`, `projects`, `project_decisions`, `radar`. Handled upstream failures return 502 with `ok: false` and `error`. | One combined response. A successful response can contain empty or truncated data. |
| Other paths | Existing regular files resolved under the server directory return 200, HTML for `.html` and plain text otherwise. Missing files, directories and paths outside the root return JSON 404. | The resolved-path check leaves the checkout's own files broadly readable. There is no public asset allowlist. |

**Authentication and authorization.** No sign-in, session, learner identity check, role checks or guardian permissions exist in the browser or handler. The server's outgoing bearer token authenticates its Airtable request. Any caller reaching this HTTP server shares the same access to its responses. The token is read on the server and excluded from the intended response fields. There is no in-process TLS or access policy for source files. Keep secrets, private reports and backups outside the served root. See [R01, R02 and R12](RISK_REGISTER.md).

### Airtable client and data model

[Configuration and field mappings](../../server.py#L12-L94) are hardcoded except for the base override. [AirtableClient.list_records()](../../server.py#L106-L131) issues HTTPS GET requests to `api.airtable.com/v0/{base}/{table}` with a bearer header, page size, `returnFieldsByFieldId=true` and subsequent offsets. There is no view, learner filter, explicit sort or requested field subset. [live_state()](../../server.py#L146-L190) reads all five tables sequentially on every configured request.

| Mapping in read order | Mapped fields | Rows per page × maximum pages | Result consumed by the browser |
| --- | ---: | --- | --- |
| `learning_state` | 11 | 10 × 10 | First row only, or an empty object |
| `missions` | 11 | 50 × 10 | First equal business ID, or null |
| `projects` | 14 | 50 × 10 | All fetched projects, also indexed by record ID and normalized name |
| `project_decisions` | 12 | 50 × 10 | All matching decisions with an added `project_record` object or null |
| `radar` | 8 | 50 × 10 | All fetched entries, with a separate browser limit of 12 |

[Normalization](../../server.py#L96-L99) unwraps an object with a `name` key and otherwise keeps its value. [normalized_record()](../../server.py#L134-L143) carries Airtable's envelope ID as `record_id` alongside mapped fields. Business IDs are separate. Absent fields become null. There is no schema or type validation. Arrays and unrecognized objects pass through. More fields reach the browser than appear on screen.

**Limits and errors**

- Each read can follow ten pages, up to 50 HTTP requests per state request. The next offset after page ten is silently discarded. There is no transaction across reads, completeness indicator, persistent cache or protection against concurrent changes. A payload missing `records` defaults to an empty list.
- Each `urlopen` uses a 15-second timeout. An HTTP error including 429, a URL error or a timeout raises `AirtableError`. This aborts the entire state response, even if only Radar failed. The 502 message includes the exception text. There is no retry, backoff or partial result. Bad JSON, unexpected shapes and local file failures have no equivalent structured error handler. Requests are logged to standard output.
- The browser parses JSON before checking state status and does not check health status. One catch handles fetch, parse and render errors. It replaces Home with the error and a generic token suggestion. **Ignore that suggestion.** The greeting can remain “Loading…” and other tabs can be empty or partially rendered. HTML escaping in `esc()` does not cover the inline JavaScript context of the Start button. Quoted mode values require a separate regression check.

## Automation and external dependencies

The only automatic browser action is the initial read, plus a timer that hides the mode message. The checkout contains no scheduled task, webhook receiver, queue, plugin runner, OCR or retrieval client, report sender or Airtable writer. It contains no definitions for externally hosted Airtable views, forms, scripts or automations.

The saved dictionary shows four formulas and two counts. [Student Learning States](DATA_DICTIONARY.md#student-learning-states) derives Days Since Last Review and Forgetting Risk from **Last Tested**, even though Last Revised exists. Child Coverage takes Learning Item as input. Mistake Count and Evidence Count count links. [Assessments](DATA_DICTIONARY.md#assessments) derives Percentage from Score and Total Marks. The app reads none of these Family fields. The [computed fields](DATA_DICTIONARY.md#computed-fields) were subsequently verified in metadata. Date boundaries, missing scores and evidence eligibility still need fixture checks. A link count cannot show how many entries are authentic or fully evaluated.

The [external dependency inventory](DEPENDENCY_MAP.md#external-workflows-and-open-evidence) compares prior registry declarations with the actual source. A registry status cannot establish that a job ran or identify what it wrote.

## Cloud setup and deployment

[server.py](../../server.py#L12-L15) reads `HOST`, integer `PORT` and `AIRTABLE_BASE_ID` on import. Its defaults are all interfaces, port 8000 and the excluded base. The handler reads `AIRTABLE_TOKEN` per request. The [legacy README](../../README.md) suggests LAN use and [start.sh](../../start.sh) requires a token and supplies legacy defaults. The launcher is tracked with mode `100644`, so its documented direct execution also lacks an executable bit. **Do not use the launcher or the README's live instructions.**

Cloud has no project install or build step. Use the [D06 and D14](DECISION_LOG.md) guidance in a fresh process from the repository root. Port 8000 is reserved in Cloud.

```bash
env -u AIRTABLE_TOKEN HOST=127.0.0.1 PORT=3000 python3 -B server.py
```

First check `GET /api/health` on that process. Stop if the token flag is true. Only with the flag false, expect 200 for the page and 503 for state. The page itself requests state on load. Never expose this development server publicly.

The repository has no CI workflow, container definition, hosting manifest, reverse proxy, TLS termination configuration or release script. The published Cloud settings describe a development checkout. Production hosting, deployed revision, any proxy or external access controls, monitoring and backups cannot be inferred from these files.

## Test evidence and limits

At `d949a32` the [documented regression procedures](REGRESSION_TESTS.md) passed all eight checks using artificial examples. No student data entered these checks.

| Evidence | Result | What remains untested by this baseline |
| --- | --- | --- |
| [test_server.py](../../test_server.py) · UT-01–03 | 3/3 passed. Field-ID request, active mission filtering and ID join, confidence distinction, project milestones and ambiguous-name rejection. | UT-03 uses duplicate names only. No permanent positive fallback, scope, cap or network failure test. |
| HTTP-01–02 | 2/2 passed. In-memory JSON writer with fixture, real page and token-free handlers, no-store responses. | The positive fixture bypasses the upstream reader. |
| UI-01–03 | 3/3 passed. Intercepted Chromium requests, artificial topic and confidence, tab switching, four modes, placeholder and offline state. | No live integration, real submission, multi-role session, device matrix or populated portfolio in the baseline. |
| Separate loopback smoke check | Fresh token-free process returned health 200 with flag false, HTML 200 matching the file and state 503 without a state object. Process stopped. | No credential, external route or production check. |

Additional one-time checks used an in-memory reader, mocked HTTP responses and an intercepted browser. They reproduced row-order sensitivity, missing and duplicate ID selection, name fallback, truncation, 502 handling, the goal mismatch and display edge cases detailed in the [dependency map](DEPENDENCY_MAP.md). These observations document limitations. They add no permanent tests. INT-01–08 are future cases and were not run.

## Family Learning OS design for review

The owner closed discovery with the limitations in the [tracker](IMPLEMENTATION_TRACKER.md). The following design has no live connection in this app.

```text
Authorized learner or guardian
  → authenticated application
  → server verifies role, permitted operation and Mayank's identity
  → Family-only adapter restricts reads at source and verifies every linked owner
  → minimum authorized fields for the requested page or report
```

1. Reject another base, unsupported source restriction, missing identity or ambiguous identity before retrieving learner data. Never use a roster scan, display name, legacy fallback or row position.
2. Require exactly one verified owner for personal work. Check every relevant path to Mayank, including indirect links. Reject conflicting, missing, unresolved or shared ownership. Restrict static files to approved assets before enabling access.
3. Keep teaching, self-study, homework, practice, coverage, notes and confidence distinct from assessed outcomes. Preserve originals and link corrections. Never finalize incomplete written or oral evaluations. Exclude synthetic material. Only eligible authentic evidence under approved rules may support mastery.
4. Separate pending work, evaluated results, mistakes, revision, mastery and coverage in any subject dashboard or parent report. Recheck recipient permissions and reconcile periods and totals. Test denial and conflicts in isolation before any integration.

**Outstanding review.** The owner accepted the unresolved historical writer and unseen integrations for discovery under D15. Verify any affected external dependency before relying on it. D08 governs later access design. No design here authorizes implementation, production changes, historical deletion or deployment.
