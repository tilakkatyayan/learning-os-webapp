"""Step 5.3 offline measurements. Run from the repository root as documented."""
import io
import json
import os
from pathlib import Path
import subprocess
import sys
from http.client import HTTPResponse
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

if not __debug__ or "AIRTABLE_TOKEN" in os.environ or os.getenv("AIRTABLE_BASE_ID") != "fixture-only":
    raise SystemExit("Use the isolated command in REGRESSION_TESTS.md with assertions enabled.")

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
import server
from test_server import airtable_record


class MemorySocket:
    def __init__(self, data):
        self.input = io.BytesIO(data)
        self.output = io.BytesIO()

    def makefile(self, *args):
        return self.input

    def sendall(self, data):
        self.output.write(data)


def request(method, upstream, path="/api/state"):
    sock = MemorySocket(f"{method} {path} HTTP/1.0\r\n\r\n".encode())
    with patch.object(server, "urlopen", side_effect=upstream), patch.object(
        server, "os", environ={"AIRTABLE_TOKEN": "dummy"}
    ):
        server.Handler(sock, ("127.0.0.1", 0), None)
    with HTTPResponse(MemorySocket(sock.output.getvalue())) as response:
        response.begin()
        return response.status, response.read()


def record(table, key, **fields):
    return airtable_record(key, table, fields)


def measure(case, condition, observation):
    print(case, "PASS" if condition else "FAIL", observation, flush=True)


def run():
    rows = {
        "learning_state": [record("learning_state", "a", mission="one", subject="Math", confidence=125)],
        "missions": [record("missions", "m", id="one", name="Synthetic fractions")],
        "projects": [record("projects", "p", name="Model", code_complete=True)],
        "project_decisions": [record("project_decisions", "d", mission="one",
                                     project_record_id="p", goal="Explain fractions")],
        "radar": [record("radar", str(i), technology=f"Item {i}", relevance=0) for i in range(13)],
    }
    calls = []
    names = {value: key for key, value in server.TABLES.items()}

    def upstream(req, timeout):
        url = urlsplit(req.full_url)
        assert req.get_method() == "GET" and url.path.startswith("/v0/fixture-only/")
        assert parse_qs(url.query)["returnFieldsByFieldId"] == ["true"]
        table = names[url.path.split("/")[-1]]
        calls.append(table)
        return io.BytesIO(json.dumps({"records": rows[table]}).encode())

    def state():
        status, body = request("GET", upstream)
        assert status == 200
        return json.loads(body)

    sample = state()
    measure("READ-01", calls == list(rows) and sample["mission"]["name"] == "Synthetic fractions"
            and sample["project_decisions"][0]["project_record"]["record_id"] == "p", calls)
    measure("AUTH-01", not sample.get("state"), "Anonymous fixture GET returned learner fields")
    rows["learning_state"].append(record("learning_state", "b", mission="two"))
    first = state()["state"]["record_id"]
    rows["learning_state"].reverse()
    second = state()["state"]["record_id"]
    measure("SEL-01", first == second, [first, second])
    rows["learning_state"] = []
    rows["missions"] = [record("missions", "m", name="Missing key")]
    selected = state()["mission"]
    measure("SEL-02", selected is None, "Mission selected with absent state" if selected else "No mission")

    before = len(calls)
    statuses = [request(method, upstream)[0] for method in ("POST", "PATCH", "DELETE")]
    measure("WRITE-01", statuses == [501] * 3 and len(calls) == before, statuses)

    def eleven_pages(req, timeout):
        page = int(parse_qs(urlsplit(req.full_url).query).get("offset", ["1"])[0])
        payload = {"records": [{"id": f"page-{page}"}]}
        if page < 11:
            payload["offset"] = str(page + 1)
        return io.BytesIO(json.dumps(payload).encode())

    with patch.object(server, "urlopen", side_effect=eleven_pages) as mock:
        result = server.AirtableClient("dummy").list_records("example")
    measure("READ-02", len(result) == 11, f"{mock.call_count} pages, {len(result)} of 11 rows")

    error_status, error_body = request("GET", TimeoutError("fixture timeout"))
    error = json.loads(error_body)
    measure("ERR-01", error_status == 502 and error.get("ok") is False and "state" not in error, error_status)
    try:
        status, _ = request("GET", lambda *args, **kwargs: io.BytesIO(b"invalid JSON"))
        measure("ERR-02", status == 502, status)
    except json.JSONDecodeError:
        measure("ERR-02", False, "JSONDecodeError escaped handler")

    html = (ROOT / "index.html").read_text()
    subprocess.run(["node", str(Path(__file__).with_name("browser.js"))], check=True, text=True,
                   input=json.dumps({"html": html, "sample": sample, "error": error}))


if __name__ == "__main__":
    run()
