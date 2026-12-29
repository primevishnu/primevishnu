#!/usr/bin/env python3
"""Draw the profile dashboard and refresh recent public repositories."""

import argparse
from datetime import datetime, timedelta, timezone
from html import escape
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

from mobile import dashboard

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SVG = ROOT / "assets" / "live-telemetry.svg"
START = "<!-- LIVE_ACTIVITY:START -->"
END = "<!-- LIVE_ACTIVITY:END -->"
WEEKS = 12
PROJECTS = {
    "BookForge": "BookForge",
    "RoadThrash": "RoadThrash",
    "Local-Playlist-Length-Calculator-player": "Playlist Analyzer",
    "mirrorcall": "MirrorCall",
    "wayfarer": "Wayfarer",
    "ARRAYSORT": "ArraySort",
}
COLORS = ["#b3a3ff", "#66e3c4", "#83bfff", "#dbb0fa", "#98b2ee", "#a4dfdc"]


def github(path):
    headers = {"User-Agent": "primevishnu-profile", "Accept": "application/vnd.github+json"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request("https://api.github.com/" + path, headers=headers), timeout=20) as response:
        return json.load(response)


def pages(path):
    page = 1
    sep = "&" if "?" in path else "?"
    while True:
        rows = github(f"{path}{sep}per_page=100&page={page}")
        yield from rows
        if len(rows) < 100:
            break
        page += 1


def latest_release(repo):
    try:
        return github(f"repos/{repo['full_name']}/releases/latest")["tag_name"]
    except HTTPError as error:
        if error.code == 404:
            return None
        raise


def fetch_profile_data(username, today):
    user = github(f"users/{username}")
    repos = [r for r in pages(f"users/{username}/repos?type=owner")
             if not r["fork"] and not r["private"] and r["name"].lower() != username.lower()]
    repos.sort(key=lambda r: r["pushed_at"] or "", reverse=True)
    totals = {}
    weeks = [0] * WEEKS
    first = today - timedelta(days=WEEKS * 7 - 1)
    for repo in repos:
        base = "repos/" + repo["full_name"]
        for language, size in github(base + "/languages").items():
            totals[language] = totals.get(language, 0) + size
        if not repo["pushed_at"] or repo["pushed_at"][:10] < first.isoformat():
            continue
        try:
            for entry in pages(f"{base}/commits?since={first}T00:00:00Z"):
                day = datetime.fromisoformat(entry["commit"]["committer"]["date"].replace("Z", "+00:00")).date()
                if first <= day <= today:
                    weeks[(day - first).days // 7] += 1
        except HTTPError as error:
            if error.code != 409:  # Empty repositories have no commit history yet.
                raise
    total = sum(totals.values()) or 1
    languages = [(name, 100 * size / total)
                 for name, size in sorted(totals.items(), key=lambda pair: -pair[1])[:6]]
    releases = {repo["name"]: latest_release(repo) for repo in repos[:10]}
    return dict(user=user, repos=repos, releases=releases, languages=languages, weeks=weeks,
                first=first, today=today)


def render_telemetry_svg(data):
    repos, user, weeks = data["repos"], data["user"], data["weeks"]
    stats = [("On GitHub since", user["created_at"][:4]), ("Public projects", len(repos)),
             ("Followers", user["followers"]), ("Commits in 12 weeks", sum(weeks))]
    lines = []
    for i, (label, value) in enumerate(stats):
        x = 30 + i * 235
        lines.append(f'<text x="{x}" y="40" class="label">{label}</text>')
        lines.append(f'<text x="{x}" y="83" class="value">{value}</text>')
    for i, (name, pct) in enumerate(data["languages"]):
        y = 188 + 31 * i
        color = COLORS[i]
        lines.append(f'<text x="30" y="{y}">{escape(name[:16])}</text>')
        lines.append(f'<rect x="193" y="{y-11}" width="163" height="9" rx="4" fill="#2d3249"/>')
        lines.append(f'<rect class="grow" x="193" y="{y-11}" width="{pct*1.63:.2f}" height="9" rx="4" fill="{color}"/>')
        lines.append(f'<text x="435" y="{y}" text-anchor="end" fill="{color}">{pct:.1f}%</text>')
    if not data["languages"]:
        lines.append('<text x="30" y="200">No language data yet</text>')

    peak = max(weeks) or 1
    points = [(523 + 35*i, 308 - round(count * 105 / peak)) for i, count in enumerate(weeks)]
    path = "M" + " L".join(f"{x} {y}" for x, y in points)
    lines.append(f'<path d="{path} V308 H523 Z" fill="url(#area)"/>')
    lines.append(f'<path d="{path}" stroke="#66e3c4" fill="none" stroke-width="3" stroke-linejoin="round"/>')
    for (x, y), count in zip(points, weeks):
        lines.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#66e3c4"/>')
        if count:
            lines.append(f'<text x="{x}" y="{y-14}" text-anchor="middle" font-size="15">{count}</text>')
    if not sum(weeks):
        lines.append('<text x="520" y="235">No commits in this period</text>')
    body = "\n  ".join(lines)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="376" viewBox="0 0 960 376" role="img" aria-label="GitHub activity through {data['today']}" fill="#e9ebf8" font-size="18" font-family="Segoe UI, sans-serif">
  <defs>
    <linearGradient id="area" x2="0" y2="1"><stop stop-color="#66e3c4" stop-opacity=".35"/><stop offset="1" stop-color="#66e3c4" stop-opacity=".02"/></linearGradient>
  </defs>
  <style>
    .value{{font-size:34px;font-weight:650}}.label{{fill:#b6bed4}}.title{{fill:#b3a3ff;font-weight:600;font-size:20px}}
    @keyframes grow{{from{{transform:scaleX(.4)}}}}
    @media(prefers-reduced-motion:no-preference){{.grow{{transform-origin:193px 0;animation:grow 1s ease-out}}}}
  </style>
  <rect x="1" y="1" width="958" height="374" rx="17" fill="#141724" stroke="#30354a"/>
  <path d="M1 108H959M475 108V376M500 308H930M500 255H930M500 202H930" stroke="#30354a"/>
  <text x="30" y="148" class="title">Top languages by bytes</text>
  <text x="510" y="148" class="title">Weekly commits</text>
  <text x="510" y="345" class="label">{data['first']:%d %b}</text>
  <text x="924" y="345" text-anchor="end" class="label">{data['today']:%d %b}</text>
  {body}
</svg>
"""


def render_activity_block(data):
    rows = ["| Project | Release | Pushed |", "| :-- | :-- | --: |"]
    for repo in data["repos"][:10]:
        name = repo["name"]
        label = PROJECTS.get(name, name if len(name) <= 22 else name[:20]+"…")
        tag = data["releases"][name]
        release = "—"
        if tag:
            text = escape(tag).replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;")
            release = f"[{text}]({repo['html_url']}/releases/tag/{quote(tag, safe='')})"
        elif name == "Local-Playlist-Length-Calculator-player":
            release = "[Web app](https://primevishnu.github.io/Local-Playlist-Length-Calculator-player/)"
        date = (repo.get("pushed_at") or "—")[:10]
        rows.append(f"| [{label}]({repo['html_url']}) | {release} | {date} |")
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--username", default=os.getenv("GITHUB_REPOSITORY_OWNER", "primevishnu"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    page = README.read_text(encoding="utf-8")
    if page.count(START) != 1 or page.count(END) != 1 or page.index(START) >= page.index(END):
        raise ValueError("Check the activity markers in README.md")
    data = fetch_profile_data(args.username, datetime.now(timezone.utc).date())
    chart = render_telemetry_svg(data)
    updated = page.split(START)[0] + START + "\n\n" + render_activity_block(data) + "\n\n" + END + page.split(END)[1]
    if not args.dry_run:
        SVG.write_text(chart, encoding="utf-8", newline="\n")
        dashboard()
        README.write_text(updated, encoding="utf-8", newline="\n")
    print(f"{len(data['repos'])} projects, weekly commits {data['weeks']}")


if __name__ == "__main__":
    main()
