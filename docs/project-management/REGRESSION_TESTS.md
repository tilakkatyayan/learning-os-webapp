# Regression tests and baseline report

**Step 5.3 · 16 December 2026 IST · Phase 0 · WP-01**
Application source [d949a32](https://github.com/tilakkatyayan/learning-os-webapp/commit/d949a32bbc281c900acec387a42020d0f465cdb7) with local Step 5.1 and 5.2 documentation. Python 3.12.14, Node 24.22.3 and Chromium 156 on Codex Cloud.

**24 executed · 15 passed · 9 failed.** The original eight checks still pass. Fresh startup passed. Fifteen additional measurements returned six passes and nine failures. The nine failures are the known bug list below. Missing capabilities and external checks appear separately and receive no pass credit. No repairs were attempted. The owner subsequently accepted this discovery baseline with all nine failures still open. See the [tracker](IMPLEMENTATION_TRACKER.md#phase-0-completion-gate).

The tested application is a legacy reader. Its five table IDs and 56 field IDs have zero overlap with the verified Family schema. All execution here used either no token or a dummy in an isolated mock. No production reads, writes, logins, deliveries, job triggers or API credentials were used. Step 5.2 observations are historical corroboration only.

**Reading the tables.** Severity estimates impact if the expectation fails. Critical concerns privacy or learner identity, High concerns incorrect or unavailable learning information, Medium concerns a misleading view or blocked interaction, Low concerns presentation. Pass and Fail are measured outcomes. Expected safeguards are test criteria, including where the app currently lacks them. Each row names the file or table and gives the input or interaction for replay. Run the [commands](#replay-instructions) below from the repository root.

## Passing checks

| Case | Expected behavior | Actual behavior | Result | File or table | Severity | Reproduce |
| --- | --- | --- | --- | --- | --- | --- |
| START-01 | Fresh process serves the page without an upstream call | Health 200, flag false, page matched disk, state 503 without learner state | Pass | server.py, index.html | High | Run the loopback block, checking health before state |
| UT-01 | Reader requests ID-keyed fields | Query flag true and value preserved | Pass | test_server.py, server.py | High | Run unittest with the mocked project response |
| UT-02 | Active decision links by ID and confidence stays separate | Other mission excluded, action and milestones normalized, no state mastery | Pass | test_server.py, server.py | High | Run the two-decision fixture |
| UT-03 | Ambiguous names remain unresolved | Joined project was null | Pass | test_server.py, server.py | High | Use two projects with the same name |
| HTTP-01 | JSON writer preserves a synthetic response without caching | 200, no-store and identical fixture | Pass | server.py | Medium | Feed the fixture handler a GET for state |
| HTTP-02 | Absent token prevents reads | Page and health 200, token false, state 503 | Pass | server.py | Critical | Invoke the three handlers with an in-memory socket |
| UI-01 | Dashboard displays state and all tabs open | Artificial topic, 37% confidence and four tabs rendered | Pass | index.html | High | Load the school fixture and select each tab |
| UI-02 | Each mode opens a placeholder without mutation | Teacher, Visualize, Challenge and Interview opened, no submission | Pass | index.html | High | Open each mode and press Begin |
| UI-03 | Offline state offers no invented progress | Disconnected warning and no fabricated state | Pass | index.html | High | Intercept state with the actual offline 503 response |
| READ-01 | Five mocked table reads build one joined response | All five GET paths reached in order, mission and linked project resolved | Pass | server.py, legacy tables | High | Replay the field-ID keyed fixture through Handler and live_state |
| WRITE-01 | Unsupported mutation requests stay local | POST, PATCH and DELETE returned 501, zero additional upstream calls | Pass | server.py | Critical | Send the three methods to the in-memory state handler only |
| ERR-01 | Timeout returns a controlled error | 502, ok false, no learner state | Pass | server.py | High | Raise a synthetic TimeoutError at urlopen |
| PROJ-01 | Portfolio and linked status display | Model card and linked record indicator visible | Pass | server.py, index.html | Medium | Navigate to Projects with a stored project ID |
| RAD-01 | Radar displays the first 12 in input order | Items 0–11 displayed from 13 | Pass | index.html | Low | Open Radar with 13 ordered entries |
| MODE-01 | Home Start falls back to Visualize | Begin Visualize opened with placeholder | Pass | index.html | Medium | Omit state mode, select Start and Begin |

## Known bugs reproduced

| Case | Expected behavior | Actual behavior | Result | File or table | Severity | Reproduce |
| --- | --- | --- | --- | --- | --- | --- |
| AUTH-01 | Withhold protected state from an anonymous caller | HTTP 200 returned fixture learner fields without a session | Fail | server.py Handler | Critical | GET synthetic state without browser identity while mocking the upstream credential |
| SEL-01 | Require verified learner identity or reject ambiguous state | Reversing two rows switched selection from a to b | Fail | server.py live_state | Critical | Load two synthetic state rows, reverse and repeat |
| SEL-02 | Missing identifiers cannot select a mission | An unrelated mission appeared without any state | Fail | server.py live_state | High | Remove state rows and supply one mission without a business ID |
| READ-02 | Return all pages or explicitly indicate incomplete data | Ten of eleven pages returned silently | Fail | server.py list_records | High | Simulate eleven one-row pages using distinct offsets |
| ERR-02 | Invalid upstream JSON yields a controlled error | JSONDecodeError escaped the handler | Fail | server.py list_records | High | Return invalid JSON from mocked urlopen |
| CONF-01 | Confidence label and bar agree or flag invalid input | 125% label beside a 100% bar | Fail | index.html renderHome | Medium | Render confidence 125 and compare label and CSS width |
| GOAL-01 | Show the populated decision goal | API goal omitted because renderer checks learning_goal | Fail | server.py FIELDS, index.html renderProjects | Medium | Supply Explain fractions as decision goal and open Projects |
| RAD-02 | A recorded zero stays distinguishable from missing | Zero relevance rendered blank | Fail | index.html renderRadar | Medium | Set relevance to numeric zero and inspect the first card |
| ERR-03 | A timeout ends loading and identifies a service problem | Greeting still Loading and advice to configure a token | Fail | index.html load | High | Reload with the timeout 502 from ERR-01. Ignore the token advice |

Further inspection risks include broad static file access, quoted mode text and stale project IDs resolving by name. These are tracked in the [risk register](RISK_REGISTER.md) and [dependency map](DEPENDENCY_MAP.md), outside the nine measured failures.

## Workflow coverage and unavailable checks

The replay enumerated Home, Mission, Projects and Radar and found zero forms, inputs, selects or text areas on the populated page. Source inspection confirmed only GET health, GET state and static serving. The following rows describe what could be exercised. **Absent** means no applicable workflow was found in this checkout. **Blocked** means an external prerequisite is missing. These rows do not increase the 24-case total.

| Case | Expected behavior | Actual behavior | Status | File or table | Severity | Reproduce or unblock |
| --- | --- | --- | --- | --- | --- | --- |
| Login | Sign in and enforce role | No sign-in UI or session check. AUTH-01 failed | Absent | index.html, server.py | Critical | Inspect page controls and Handler before anonymous GET |
| Student selection | Open only the authorized student | No selector or verified automatic binding. SEL-01 failed | Absent | server.py, Students | Critical | Inspect controls and reorder fixture rows |
| Subject navigation | Choose subject and browse chapters | Subject is a display label. Navigation only switches tabs | Absent | index.html, Programs, Learning Items | High | Open Home with Math and inspect every tab |
| Notes | Open partial, complete and past versions | No notes route, reader or editor | Absent | index.html, Learning Notes | High | Inspect tabs and compare server mappings with Note ID and Version |
| Teaching | Start, resume and record a session | Teacher → Begin only shows a message | Absent | index.html, Teaching Sessions | High | Repeat UI-02 in Teacher mode and observe requests |
| Assessments | Submit answers, mark and withhold incomplete attempts | Challenge and Interview have no submission or rubric | Absent | index.html, Assessments, Questions | High | Repeat UI-02 in both modes and inspect Handler |
| Learning progress | Trace assessed progress to eligible evidence | Only confidence and descriptive checkpoints are shown | Absent | Evidence, Student Learning States | High | Compare UI-01 with UT-02 and inspect state keys |
| Revision | Display due reviews and record outcomes | No schedule or review route | Absent | Revisions, Student Learning States | High | Inspect all tabs and compare mappings with Due Date |
| Parent views | Restrict reports to authorized recipients | No guardian role, report or delivery screen | Absent | index.html, server.py | Critical | Inspect browser controls, Handler and external interface inventory |
| Family reads | Read exclusively scoped fixture records through a Family adapter | Only legacy mocked reads available. No Family adapter or designated sandbox | Blocked | server.py, DATA_DICTIONARY.md | Critical | Verify isolated test base, adapter and roles before replaying safe fixtures |
| Successful Airtable writes | Write, retry and verify an isolated example | No write implementation or designated disposable base. WRITE-01 tests rejection only | Blocked | server.py | Critical | Require an isolated writer and synthetic base with production integrations disabled |
| Automations | Verify trigger, action, retry and recipients | No local runner. Registry declarations do not establish execution | Blocked | Plugin Registry, Source Processing Jobs | High | Obtain redacted run history, definitions and a disconnected test runner |
| External interfaces | Verify viewer roles, filters and visible data | Airtable interface settings and effective permissions unavailable | Blocked | Family interfaces, views | Critical | Review redacted configuration and authorized test-role sessions in isolation |

## Replay instructions

Use a fresh terminal in the repository root. Never use start.sh, an existing service, the legacy default base or a real credential. No live Student ID belongs in a fixture. The [architecture](ARCHITECTURE.md) and [owner instructions](../../AGENTS.md) apply. Run the documented baseline after every package. Record the revision, date, IDs, failures, blocked checks and changed outcomes in the [tracker](IMPLEMENTATION_TRACKER.md). Keep raw responses and credentials out of evidence.

### Token-free startup

Use only when loopback port 3000 is free. Stop if the health flag is true. The check starts and stops its own process. Do not expose a preview.

```bash
env -u AIRTABLE_TOKEN AIRTABLE_BASE_ID=fixture-only HOST=127.0.0.1 PORT=3000 python3 -B - <<'PY'
import http.client, json, subprocess, sys, time
from pathlib import Path

child = subprocess.Popen([sys.executable, "-B", "server.py"])
try:
    def fetch(path):
        assert child.poll() is None
        conn = http.client.HTTPConnection("127.0.0.1", 3000, timeout=3)
        try:
            conn.request("GET", path)
            response = conn.getresponse()
            assert response.getheader("Cache-Control") == "no-store"
            return response.status, response.read()
        finally:
            conn.close()

    for _ in range(40):
        time.sleep(0.1)
        try:
            code, body = fetch("/api/health")
            break
        except ConnectionRefusedError:
            continue
    else:
        raise RuntimeError("Startup timed out")
    assert code == 200 and json.loads(body) == {"ok": True, "airtable_configured": False}
    assert fetch("/") == (200, Path("index.html").read_bytes())
    code, body = fetch("/api/state")
    assert code == 503 and "state" not in json.loads(body)
    print("START-01 PASS")
finally:
    if child.poll() is None:
        child.terminate()
    child.wait(timeout=5)
PY
```

### Additional diagnostic checks

[checks.py](baseline/checks.py) uses the real request handler with an in-memory socket and a mocked transport. [browser.js](baseline/browser.js) receives its response and intercepts Chromium requests. The script prints one PASS or FAIL per measurement and continues through known failures. Exit zero means the measurement run completed. Review individual results against this baseline. Unexpected exceptions or requests invalidate the run. The 15 measurements exclude the inventory line.

```bash
env -u AIRTABLE_TOKEN AIRTABLE_BASE_ID=fixture-only python3 -B docs/project-management/baseline/checks.py
```

## Existing automated suite

```bash
env -u AIRTABLE_TOKEN AIRTABLE_BASE_ID=fixture-only python3 -B -m unittest -v
```

[test_server.py](../../test_server.py) uses mocked inputs. Project-related assertions protect legacy code only. They establish no Family Learning OS coverage. Require all three baseline tests to run successfully. These tests make no live Airtable requests.

| ID | Test method | Expected behavior |
| --- | --- | --- |
| UT-01 | `test_list_records_requests_field_id_keyed_response` | The request sets `returnFieldsByFieldId=true` and preserves the keyed field value. |
| UT-02 | `test_active_mission_decision_joins_project_by_record_id` | Only the active mission's decision remains. It links by record ID, normalizes the action and preserves milestones. Confidence stays distinct from mastery. |
| UT-03 | `test_legacy_name_join_only_resolves_unique_project` | Two projects share a name. A decision with only that name remains unresolved. The positive unique-name path still needs its own test. |

## Isolated HTTP and browser checks

The earlier live checks are retired. The following IDs refer to **offline and fixture checks only**. Passing them establishes no connectivity, schema compatibility or student progress. The positive response uses an artificial school topic and deliberately reports an offline source. The current UI hardcodes an Airtable label when connected.

| ID | Exercise | Pass condition |
| --- | --- | --- |
| HTTP-01 | Feed a synthetic state response through the JSON writer in [server.py](../../server.py) | HTTP 200, no caching, fixture contents intact. This bypasses the production data reader. |
| HTTP-02 | Invoke the actual HTML, health and state handlers without a token | Home loads, health reports no binding, state returns 503 with no learner state. |
| UI-01 | Render the artificial school topic and navigate existing tabs | The fixture title and confidence label appear. Every selected tab opens. Legacy tabs contain no records. |
| UI-02 | Choose each mode and press Begin | The requested mode opens, a placeholder appears and no mutation request occurs. |
| UI-03 | Render the offline response | Home shows the offline warning without fabricated progress. |

Run this single block from the repository root with Cloud's preinstalled Chromium and Playwright. Everything stays in memory. The HTTP handler uses a simulated socket. The browser intercepts all page requests and rejects unexpected destinations, paths and methods. No server port, Airtable account or additional installation is required.

```bash
env -u AIRTABLE_TOKEN AIRTABLE_BASE_ID=fixture-only python3 -B - <<'PY'
import json, os, subprocess
from http.client import HTTPResponse
from io import BytesIO
from unittest.mock import patch
import server

if "AIRTABLE_TOKEN" in os.environ or not __debug__:
    raise SystemExit("Use the token-free command with assertions enabled")

fixture = dict(source="synthetic", connected=False, state={"confidence": 37},
               mission={"name": "Synthetic algebra example"},
               projects=[], project_decisions=[], radar=[])

class MemorySocket:
    def __init__(self, content):
        self.input = BytesIO(content)
        self.output = BytesIO()

    def makefile(self, *args):
        return self.input

    def sendall(self, data):
        self.output.write(data)

class FixtureHandler(server.Handler):
    def do_GET(self):
        assert self.path == "/api/state"
        server.json_response(self, 200, fixture)

def get(path, expected, handler=server.Handler):
    request = f"GET {path} HTTP/1.0\r\n\r\n".encode()
    sock = MemorySocket(request)
    with patch.object(server, "urlopen", side_effect=AssertionError("Unexpected upstream request")):
        handler(sock, ("127.0.0.1", 0), None)
    with HTTPResponse(MemorySocket(sock.output.getvalue())) as response:
        response.begin()
        assert response.status == expected
        assert response.getheader("Cache-Control") == "no-store"
        return dict(status=expected, body=response.read().decode(),
                    contentType=response.getheader("Content-Type"))

home = get("/", 200)
health = get("/api/health", 200)
offline = get("/api/state", 503)
assert "<title>Learning OS</title>" in home["body"]
assert json.loads(health["body"]) == {"ok": True, "airtable_configured": False}
error = json.loads(offline["body"])
assert error["ok"] is False and "AIRTABLE_TOKEN" in error["error"] and "state" not in error
print("HTTP-02 passed", flush=True)

example = get("/api/state", 200, FixtureHandler)
assert json.loads(example["body"]) == fixture
print("HTTP-01 passed (fixture)", flush=True)

browser_test = r"""
const { chromium } = require("playwright")
const assert = require("node:assert/strict")
const {home, health, offline, example} = JSON.parse(require("node:fs").readFileSync(0, "utf8"))
async function run() {
  const browser = await chromium.launch({ executablePath: "/usr/bin/chromium", headless: true })
  try {
    const page = await browser.newPage({ serviceWorkers: "block" })
    page.setDefaultTimeout(10000)
    const origin = "http://fixture.invalid"
    let failures = 0
    const replies = new Map([["/", home], ["/api/health", health], ["/api/state", offline]])
    page.on("pageerror", () => failures++)
    await page.context().route("**/*", route => {
      const request = route.request()
      const url = new URL(request.url())
      if (url.origin === origin && request.method() === "GET" && replies.has(url.pathname)) {
        return route.fulfill(replies.get(url.pathname))
      }
      failures++
      return route.abort()
    })
    await page.goto(origin)
    await page.locator("#homeState").getByText("Backend not connected").waitFor()
    assert.match(await page.innerText("#health"), /No learning state is being fabricated/)
    assert.equal(failures, 0)
    console.log("UI-03 passed")

    replies.set("/api/state", example)
    await page.reload()
    await page.locator("#homeState", { hasText: "Synthetic algebra example" }).waitFor()
    await page.locator("#health", { hasText: "Confidence" }).waitFor()
    assert.equal(await page.innerText("#health .stat"), "37%")
    const tab = name => page.locator(".nav button", { hasText: name }).click()
    for (const name of ["Mission", "Projects", "Radar", "Home"]) {
      await tab(name)
      await page.locator("#" + name.toLowerCase()).waitFor()
    }
    assert.equal(failures, 0)
    console.log("UI-01 passed (fixture)")
    for (const mode of ["Teacher", "Visualize", "Challenge", "Interview"]) {
      await page.locator("#home button.secondary", { hasText: mode }).click()
      await page.locator("#missionCard button", { hasText: "Begin " + mode }).click()
      const toast = page.locator("#toast", { hasText: "placeholder" })
      await toast.waitFor()
      await toast.waitFor({ state: "hidden" })
      await tab("Home")
    }
    assert.equal(failures, 0)
    console.log("UI-02 passed (fixture)")
  } finally {
    await browser.close()
  }
}
run().catch(error => { console.error("Browser check failed", error.name); process.exitCode = 1 })
"""
payload = dict(home=home, health=health, offline=offline, example=example)
subprocess.run(["node", "-e", browser_test], input=json.dumps(payload), text=True, check=True)
PY
```

## Planned integrity checks

These are acceptance cases for future [roadmap](MASTER_ROADMAP.md) packages. Implement them with isolated fixtures before enabling the corresponding features. Never write a test record into production.

| ID | Scenario | Expected outcome |
| --- | --- | --- |
| INT-01 | Correct evidence, retry the correction and restore the prior view | The original remains accessible with provenance. The retry creates no duplicate. |
| INT-02 | Model both synthetic and evidence-eligible flags using artificial examples in an isolated fixture | Only the eligible flag contributes inside the simulation. No result enters actual progress, mastery, revision schedules or parent reports. |
| INT-03 | Create partial then complete notes, change confidence and finish a project | No action independently awards assessed mastery. |
| INT-04 | Leave an exam question or oral rubric item unevaluated and request finalization | The attempt stays pending with no final result or mastery update. After full evaluation, a retry cannot double count it. |
| INT-05 | Request protected Mayank-only fixture evidence with an unauthorized role | Both the API and report view withhold protected data. A missing scope, incorrect base or multi-owner link also denies access. |
| INT-06 | Compare subject dashboards and parent reports for the same period | Totals agree, trace back to eligible evidence and distinguish pending evaluations from scored attempts. |
| INT-07 | Use an artificial parent-confirmed score with linked validation questions, plus provisional attempts labelled Completed and Reviewed | Preserve the reported aggregate separately. Ignore the test detail for progress, keep provisional evaluations pending and withhold mastery. |
| INT-08 | Create two fixture notes with the same business key and version, two same-label source links and overlapping revision entries | Keep original records, distinguish candidate and verified sources by field ID and flag ambiguous duplicates without awarding coverage or double counting. |

### Synthetic review examples for D15

These examples define expected outcomes for later implementation. They are invented, unexecuted and excluded from the 24-case baseline. Use in-memory fixtures only. No identifiers below refer to a student or an Airtable row.

| Case | Artificial input | Expected result to review |
| --- | --- | --- |
| INT-07 · Mixed origin | A reported result of 7/10 with a confirmed source and two separately labelled validation answers worth 1 mark each | Preserve the attributed 7/10. Do not add the two marks, reconstruct the score, infer a topic weakness or award mastery. Keep both source histories. |
| INT-07 · Provisional result | Two attempts labelled Completed and Reviewed. In each, one required question is marked zero and another has no evaluation. | Preserve zero, distinguish the unevaluated question and keep both attempts pending. Do not publish final percentages. |
| INT-07 · Import | A spreadsheet transfer claims a source and score but supplies no source key or evaluator. | Record the claimed import separately from authenticity. Withhold the result until the source and evaluation are verified. |
| INT-08 · Repeated note | Two distinct rows have note key DEMO-N, version 2 and matching titles. Neither supersedes the other. | Retain both, flag the collision and withhold a completion count until the relationship is verified. Do not choose the first row. |
| INT-08 · Same-label links | A candidate source and a verified source both expose the label Source Processing Jobs. Only the candidate is linked to the job. | Resolve links by field ID. No verified source can be inferred from the candidate link. |
| INT-08 · Overlapping reviews | Two review IDs for one item, type and due date. One contains a validation completion and one is planned. | Retain both, flag the overlap and award zero authentic completions. Do not cancel the planned review automatically. |
