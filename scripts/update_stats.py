#!/usr/bin/env python3
"""Sync live GitHub profile telemetry into assets/live-telemetry.svg and README.md."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "assets" / "live-telemetry.svg"
README_PATH = ROOT / "README.md"

LANG_COLORS = {
    "JavaScript": "#fbbf24",
    "Java": "#fb7185",
    "Python": "#38bdf8",
    "HTML": "#f97316",
    "CSS": "#a78bfa",
    "C++": "#34d399",
    "TypeScript": "#60a5fa",
    "Go": "#22d3ee",
    "Rust": "#fb923c",
    "Shell": "#6ee7b7",
    "Dockerfile": "#38bdf8",
}

LANG_LABELS = {
    "Java": "Java (Android / Backend)",
    "Python": "Python (Automation / SQLite)",
    "C++": "C++ (Native WebRTC)",
}

ACTIVITY_START = "<!-- LIVE_ACTIVITY:START -->"
ACTIVITY_END = "<!-- LIVE_ACTIVITY:END -->"


def gh_get(url: str, token: str | None) -> dict | list:
    headers = {
        "User-Agent": "primevishnu-profile-updater",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_profile_data(username: str, token: str | None) -> dict:
    user = gh_get(f"https://api.github.com/users/{username}", token)
    repos = gh_get(
        f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated",
        token,
    )
    pr_search = gh_get(
        f"https://api.github.com/search/issues?q=author:{username}+type:pr&per_page=5",
        token,
    )

    original_repos = [
        r for r in repos if not r.get("fork") and r.get("name") != username
    ]
    lang_bytes: dict[str, int] = {}
    for repo in original_repos:
        langs = gh_get(repo["languages_url"], token)
        for lang, count in langs.items():
            lang_bytes[lang] = lang_bytes.get(lang, 0) + int(count)

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:6]
    languages = [
        {
            "name": lang,
            "label": LANG_LABELS.get(lang, lang),
            "pct": round(count * 100.0 / total_bytes, 1),
            "color": LANG_COLORS.get(lang, "#94a3b8"),
        }
        for lang, count in sorted_langs
    ]

    created_str = user.get("created_at", "2020-09-11T00:00:00Z")
    created_dt = datetime.fromisoformat(created_str.replace("Z", "+00:00"))
    years = max(1, int((datetime.now(timezone.utc) - created_dt).days // 365))

    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    oss_prs = int(pr_search.get("total_count", 0))

    return {
        "username": username,
        "public_repos": int(user.get("public_repos", len(repos))),
        "original_repos": len(original_repos),
        "followers": int(user.get("followers", 0)),
        "total_stars": total_stars,
        "years": years,
        "oss_prs": oss_prs,
        "languages": languages,
        "repos": repos,
        "synced_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def render_telemetry_svg(data: dict) -> str:
    lang_blocks = []
    for idx, item in enumerate(data["languages"]):
        y_offset = idx * 35
        delay = round(0.1 * (idx + 1), 1)
        bar_w = max(8, min(284, round(284.0 * item["pct"] / 100.0)))
        label = html.escape(item["label"])
        color = item["color"]
        pct = item["pct"]
        lang_blocks.append(
            f"""        <g transform="translate(0, {y_offset})">
          <text x="0" y="12" fill="#e2e8f0">{label}</text>
          <text x="284" y="12" text-anchor="end" fill="{color}">{pct:.1f}%</text>
          <rect x="0" y="18" width="284" height="7" rx="3.5" fill="#1e293b"/>
          <rect x="0" y="18" width="0" height="7" rx="3.5" fill="{color}">
            <animate attributeName="width" from="0" to="{bar_w}" dur="1.1s" begin="{delay}s" fill="freeze"/>
          </rect>
        </g>"""
        )

    languages_svg = "\n".join(lang_blocks)
    username = html.escape(data["username"])
    repos_label = f"{data['public_repos']} ({data['original_repos']} Original)"
    stars_followers = f"{data['total_stars']} stars · {data['followers']}"
    oss_label = f"{data['oss_prs']} PRs" if data["oss_prs"] else "Active"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="Grafana-inspired Live GitHub Telemetry Dashboard for {username}">
  <defs>
    <linearGradient id="telBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070b14"/>
      <stop offset="100%" stop-color="#0d1526"/>
    </linearGradient>

    <linearGradient id="areaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.0"/>
    </linearGradient>

    <clipPath id="telFrame">
      <rect x="0" y="0" width="1200" height="340" rx="14"/>
    </clipPath>

    <style>
      .mono {{ font-family: 'JetBrains Mono', 'Fira Code', 'SFMono-Regular', Consolas, Menlo, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif; }}

      @keyframes ringSweep {{
        0% {{ stroke-dashoffset: 251; }}
        100% {{ stroke-dashoffset: 48; }}
      }}
      .ring-anim {{
        stroke-dasharray: 251;
        animation: ringSweep 1.8s ease-out forwards;
      }}

      @keyframes pulseLive {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.3; }}
      }}
      .live-dot {{ animation: pulseLive 1.8s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#telFrame)">
    <rect width="1200" height="340" fill="url(#telBg)"/>

    <!-- Dashboard Header -->
    <rect width="1200" height="40" fill="#0f172a"/>
    <line x1="0" y1="40" x2="1200" y2="40" stroke="#1e293b" stroke-width="1"/>
    <circle cx="24" cy="20" r="4.5" fill="#34d399" class="live-dot"/>
    <text x="38" y="24" class="mono" font-size="12" font-weight="700" fill="#f8fafc">PROMETHEUS // GITHUB TELEMETRY PANEL</text>
    <text x="1174" y="24" text-anchor="end" class="mono" font-size="11" fill="#64748b">AUTO-SYNCED VIA GITHUB ACTIONS · @{username}</text>

    <!-- Panel 1: GitHub Profile Gauge -->
    <g transform="translate(20, 56)">
      <rect width="270" height="264" rx="12" fill="#0f172a" stroke="#1e293b"/>
      <text x="18" y="26" class="mono" font-size="11" font-weight="700" fill="#94a3b8">GITHUB PULSE</text>
      <text x="252" y="26" text-anchor="end" class="mono" font-size="10.5" fill="#34d399">ACTIVE</text>

      <g transform="translate(135, 92)">
        <circle cx="0" cy="0" r="40" fill="none" stroke="#1e293b" stroke-width="8"/>
        <circle class="ring-anim" cx="0" cy="0" r="40" fill="none" stroke="#38bdf8" stroke-width="8" stroke-linecap="round" transform="rotate(-90)"/>
        <text x="0" y="2" text-anchor="middle" class="sans" font-size="22" font-weight="800" fill="#f8fafc">{data['years']}+</text>
        <text x="0" y="17" text-anchor="middle" class="mono" font-size="9.5" fill="#38bdf8">YRS ON GH</text>
      </g>

      <g transform="translate(18, 158)" class="mono" font-size="11.5">
        <rect x="0" y="0" width="234" height="24" rx="5" fill="#090f1d"/>
        <text x="10" y="16" fill="#94a3b8">Public Repos</text>
        <text x="224" y="16" text-anchor="end" font-weight="700" fill="#f8fafc">{html.escape(repos_label)}</text>

        <rect x="0" y="30" width="234" height="24" rx="5" fill="#090f1d"/>
        <text x="10" y="46" fill="#94a3b8">OSS PRs Authored</text>
        <text x="224" y="46" text-anchor="end" font-weight="700" fill="#34d399">{html.escape(oss_label)}</text>

        <rect x="0" y="60" width="234" height="24" rx="5" fill="#090f1d"/>
        <text x="10" y="76" fill="#94a3b8">Stars / Followers</text>
        <text x="224" y="76" text-anchor="end" font-weight="700" fill="#fbbf24">{html.escape(stars_followers)}</text>
      </g>
    </g>

    <!-- Panel 2: Language Distribution -->
    <g transform="translate(306, 56)">
      <rect width="320" height="264" rx="12" fill="#0f172a" stroke="#1e293b"/>
      <text x="18" y="26" class="mono" font-size="11" font-weight="700" fill="#94a3b8">LANGUAGE MIX (ORIGINAL REPOS)</text>

      <g transform="translate(18, 48)" class="mono" font-size="11">
{languages_svg}
      </g>
    </g>

    <!-- Panel 3: Infra KPI Grid + Live Sparkline -->
    <g transform="translate(642, 56)">
      <rect width="538" height="264" rx="12" fill="#0f172a" stroke="#1e293b"/>
      <text x="18" y="26" class="mono" font-size="11" font-weight="700" fill="#94a3b8">PRODUCTION INFRA &amp; EFFICIENCY METRICS</text>
      <text x="520" y="26" text-anchor="end" class="mono" font-size="10.5" fill="#38bdf8">promql · verified</text>

      <g transform="translate(18, 42)">
        <rect x="0" y="0" width="120" height="68" rx="8" fill="#090f1d" stroke="#1e3a5f"/>
        <text x="12" y="28" class="sans" font-size="22" font-weight="800" fill="#38bdf8">25+</text>
        <text x="12" y="46" class="mono" font-size="10" fill="#cbd5e1">Always-On</text>
        <text x="12" y="59" class="mono" font-size="9.5" fill="#64748b">Hosted Services</text>

        <rect x="128" y="0" width="120" height="68" rx="8" fill="#090f1d" stroke="#065f46"/>
        <text x="140" y="28" class="sans" font-size="22" font-weight="800" fill="#34d399">~90%</text>
        <text x="140" y="46" class="mono" font-size="10" fill="#cbd5e1">Faster Sizing</text>
        <text x="140" y="59" class="mono" font-size="9.5" fill="#64748b">Couchbase 8.0</text>

        <rect x="256" y="0" width="120" height="68" rx="8" fill="#090f1d" stroke="#312e81"/>
        <text x="268" y="28" class="sans" font-size="22" font-weight="800" fill="#a78bfa">~60%</text>
        <text x="268" y="46" class="mono" font-size="10" fill="#cbd5e1">Deploy Speed</text>
        <text x="268" y="59" class="mono" font-size="9.5" fill="#64748b">GH Actions CI</text>

        <rect x="384" y="0" width="118" height="68" rx="8" fill="#090f1d" stroke="#78350f"/>
        <text x="396" y="28" class="sans" font-size="22" font-weight="800" fill="#fbbf24">$0</text>
        <text x="396" y="46" class="mono" font-size="10" fill="#cbd5e1">CI/CD Spend</text>
        <text x="396" y="59" class="mono" font-size="9.5" fill="#64748b">Self-Hosted Pool</text>
      </g>

      <g transform="translate(18, 124)">
        <rect width="502" height="124" rx="8" fill="#080d17" stroke="#1e293b"/>
        <text x="14" y="20" class="mono" font-size="10" fill="#64748b">rate(http_requests_healthy[5m]) · 10 RHEL/Ubuntu · ~25% faster response</text>

        <line x1="14" y1="44" x2="488" y2="44" stroke="#1e293b" stroke-dasharray="3 4"/>
        <line x1="14" y1="74" x2="488" y2="74" stroke="#1e293b" stroke-dasharray="3 4"/>
        <line x1="14" y1="104" x2="488" y2="104" stroke="#1e293b"/>

        <path d="M 14 94 C 52 88, 72 62, 108 66 C 144 70, 162 48, 198 52 C 234 56, 252 78, 288 64 C 324 50, 344 38, 380 46 C 416 54, 444 40, 488 36 L 488 104 L 14 104 Z" fill="url(#areaGrad)"/>
        <path d="M 14 94 C 52 88, 72 62, 108 66 C 144 70, 162 48, 198 52 C 234 56, 252 78, 288 64 C 324 50, 344 38, 380 46 C 416 54, 444 40, 488 36" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linecap="round"/>
        <path d="M 14 98 C 68 95, 118 88, 178 86 C 238 84, 298 79, 358 74 C 418 69, 452 62, 488 60" fill="none" stroke="#34d399" stroke-width="1.6" stroke-dasharray="4 4"/>

        <line x1="14" y1="30" x2="14" y2="108" stroke="#38bdf8" stroke-opacity="0.35" stroke-width="1">
          <animate attributeName="x1" values="14;488;14" dur="6s" repeatCount="indefinite"/>
          <animate attributeName="x2" values="14;488;14" dur="6s" repeatCount="indefinite"/>
        </line>

        <circle r="4.5" fill="#f8fafc" stroke="#38bdf8" stroke-width="2">
          <animateMotion dur="4.2s" repeatCount="indefinite" path="M 14 94 C 52 88, 72 62, 108 66 C 144 70, 162 48, 198 52 C 234 56, 252 78, 288 64 C 324 50, 344 38, 380 46 C 416 54, 444 40, 488 36"/>
        </circle>
      </g>
    </g>

    <rect x="0.5" y="0.5" width="1199" height="339" rx="14" fill="none" stroke="#1e293b" stroke-width="1"/>
  </g>
</svg>
"""


def render_activity_block(data: dict) -> str:
    username = data["username"]
    visible_repos = [
        r for r in data["repos"] if r.get("name") != username
    ][:5]

    rows = [
        "| Repository | Primary Stack | Summary | Stars | Updated |",
        "| :--- | :--- | :--- | :---: | :---: |",
    ]
    for repo in visible_repos:
        name = repo["name"]
        url = repo["html_url"]
        lang = repo.get("language") or "Multi / Docs"
        if repo.get("fork"):
            lang = f"{lang} (Fork)"
        desc = (repo.get("description") or "Experimental utility repository.").replace("|", "\\|")
        stars = repo.get("stargazers_count", 0)
        updated = (repo.get("pushed_at") or repo.get("updated_at") or "")[:10]
        rows.append(f"| [**{name}**]({url}) | `{lang}` | {desc} | {stars} | `{updated}` |")

    rows.append("")
    rows.append(f"<sub>Last live telemetry sync: <code>{data['synced_at']}</code> · Auto-updated by GitHub Actions</sub>")
    return "\n".join(rows)


def update_readme(data: dict) -> bool:
    if not README_PATH.exists():
        return False
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(ACTIVITY_START)}.*?{re.escape(ACTIVITY_END)}",
        re.DOTALL,
    )
    if not pattern.search(content):
        return False
    replacement = f"{ACTIVITY_START}\n{render_activity_block(data)}\n{ACTIVITY_END}"
    updated = pattern.sub(replacement, content, count=1)
    if updated != content:
        README_PATH.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Update GitHub profile telemetry.")
    parser.add_argument(
        "--username",
        default=os.environ.get("GITHUB_REPOSITORY_OWNER", "primevishnu"),
        help="GitHub username to query",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Fetch and render without writing files",
    )
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or None
    try:
        data = fetch_profile_data(args.username, token)
    except urllib.error.URLError as exc:
        print(f"GitHub API request failed: {exc}", file=sys.stderr)
        return 1

    svg_text = render_telemetry_svg(data)
    if args.dry_run:
        print(f"[dry-run] fetched {data['public_repos']} repos, {len(data['languages'])} languages")
        return 0

    SVG_PATH.write_text(svg_text, encoding="utf-8")
    readme_changed = update_readme(data)
    print(f"Updated {SVG_PATH.name} (readme_changed={readme_changed})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
