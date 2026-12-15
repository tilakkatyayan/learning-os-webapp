# Regression tests

**Scope** — Mayank only, Class 9 Bihar Board, Family Learning OS. Use synthetic examples only. Keep the career base, other learners, live services and student records outside this suite. Do not connect to an existing app instance or supply any token.

Run the baseline after every work package and add cases for the affected [dependencies](DEPENDENCY_MAP.md). Run from the repository root. Record the revision, date, package, test IDs, counts, failures and unrun checks in the [tracker](IMPLEMENTATION_TRACKER.md). Keep credentials, screenshots of student records and raw responses out of logs. A failed or blocked acceptance check stays open.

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
