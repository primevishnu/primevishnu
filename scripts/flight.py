"""Process only explicit flight requests. No visitor text is published."""
import json
import os
import sys
from pathlib import Path
from urllib.request import Request, urlopen

from workshop import ROOT, STOPS, valley

TITLES = {f"Flight to the {stop}": stop for stop in STOPS}
BODY = "Move the clockwork moth and close this issue."
NOTES = {
    "cabin": "The kettle’s on.",
    "lighthouse": "The keeper saw a tiny pair of wings in the beam.",
    "observatory": "Someone left a little wing dust on the lens.",
}
STATE = ROOT / "flight.json"
README = ROOT / "README.md"


def github(endpoint, data=None):
    url = f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/issues{endpoint}"
    request = Request(url, method="GET" if data is None else "PATCH",
                      data=None if data is None else json.dumps(data).encode(),
                      headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                               "Accept": "application/vnd.github+json",
                               "Content-Type": "application/json"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def destination(issue):
    if ("pull_request" not in issue and issue["state"] == "open"
            and (issue.get("body") or "").strip() == BODY):
        return TITLES.get(issue["title"])


def open_requests():
    # Drain outstanding requests in order even when GitHub coalesces pending runs.
    page = 1
    while True:
        rows = github(f"?state=open&sort=created&direction=asc&per_page=100&page={page}")
        for row in rows:
            if destination(row):
                yield row
        if len(rows) < 100:
            break
        page += 1


def advance(state, issues):
    for issue in sorted(issues, key=lambda i: i["number"]):
        stop = destination(issue)
        if stop and issue["number"] > state["last_issue"]:
            state = dict(stop=stop, flights=state["flights"] + 1, last_issue=issue["number"])
    return state


def caption(text, state):
    start, end = "<!-- FLIGHT:START -->", "<!-- FLIGHT:END -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("Missing flight markers")
    stop, n = state["stop"], state["flights"]
    count = "1 flight" if n == 1 else f"{n} flights"
    line = f"**At the {stop}** · {NOTES[stop]} · {count} so far."
    return text.split(start)[0]+start+"\n"+line+"\n"+end+text.split(end)[1]


def run(queue, close):
    if close:
        # Only close after the push succeeded. Leave edited requests alone.
        for number in json.loads(queue.read_text()):
            if destination(github(f"/{number}")):
                github(f"/{number}", {"state": "closed"})
        return
    issues = list(open_requests())
    state = json.loads(STATE.read_text())
    updated = advance(state, issues)
    queue.write_text(json.dumps([issue["number"] for issue in issues]))
    if updated != state:
        valley(updated["stop"], updated["flights"])
        README.write_text(caption(README.read_text(encoding="utf-8"), updated),
                          encoding="utf-8", newline="\n")
        STATE.write_text(json.dumps(updated)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    run(Path(os.environ["RUNNER_TEMP"]) / "flights.json", "--close" in sys.argv)
