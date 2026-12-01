#!/usr/bin/env python3
"""
Updates assets/pulse-dark.svg and assets/pulse-light.svg from an explicit
repo allowlist. Only commit counts (30d) and last-active recency are output.
"""

import argparse
import datetime as dt
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

ALLOWLIST: List[Dict[str, str]] = [
    {"repo": "kanishk307/modello", "label": "Modello.fyi", "badge": "LIVE"},
    {"repo": "kanishk307/madebyhumans", "label": "MadeByHumans.diy", "badge": "LIVE"},
    {"repo": "kanishk307/food-ingredients-profit-maxing", "label": "Food ingredients", "badge": "RESEARCH"},
    {"repo": "kanishk307/agentic-trading-research", "label": "AI finance", "badge": "RESEARCH"},
]

DEMO_FALLBACK = [
    {"commits_30d": 50, "days_ago": 0},
    {"commits_30d": 50, "days_ago": 0},
    {"commits_30d": 8, "days_ago": 2},
    {"commits_30d": 18, "days_ago": 13},
]


def github_get(url: str, token: str) -> Any:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "kanishk307-profile-pulse",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_repo_pulse(repo: str, token: str, now: dt.datetime) -> Optional[Dict[str, Any]]:
    since = (now - dt.timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
    commits_30d = 0
    latest_date: Optional[dt.datetime] = None

    for page in range(1, 4):
        qs = urllib.parse.urlencode({"since": since, "per_page": 100, "page": page})
        try:
            items = github_get(f"https://api.github.com/repos/{repo}/commits?{qs}", token)
        except urllib.error.HTTPError:
            return None
        if not isinstance(items, list) or not items:
            break
        commits_30d += len(items)
        if latest_date is None:
            iso = items[0].get("commit", {}).get("committer", {}).get("date")
            if iso:
                latest_date = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if len(items) < 100:
            break

    if latest_date is None:
        try:
            items = github_get(f"https://api.github.com/repos/{repo}/commits?per_page=1", token)
            if isinstance(items, list) and items:
                iso = items[0].get("commit", {}).get("committer", {}).get("date")
                if iso:
                    latest_date = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
        except urllib.error.HTTPError:
            pass

    days_ago = max(0, (now - latest_date).days) if latest_date else None
    return {"commits_30d": commits_30d, "days_ago": days_ago}


def format_recency(days_ago: Optional[int]) -> str:
    if days_ago is None:
        return "active"
    if days_ago == 0:
        return "today"
    if days_ago == 1:
        return "yesterday"
    if days_ago < 30:
        return f"{days_ago}d ago"
    return f"{max(1, days_ago // 30)}mo ago"


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def render_pulse_svg(rows: List[Dict[str, Any]], updated_str: str, theme: str) -> str:
    if theme == "dark":
        bg, panel, border = "#0d1117", "#161b22", "#30363d"
        title, body, muted = "#f0f6fc", "#8b949e", "#6e7681"
        accent, accent_alt, bar_bg = "#2dd4bf", "#38bdf8", "#21262d"
        live_bg, live_fg = "rgba(45, 212, 191, 0.14)", "#2dd4bf"
        res_bg, res_fg = "#1f2937", "#9ca3af"
    else:
        bg, panel, border = "#ffffff", "#f6f8fa", "#d0d7de"
        title, body, muted = "#1f2328", "#57606a", "#6e7781"
        accent, accent_alt, bar_bg = "#0f766e", "#0369a1", "#eaeef2"
        live_bg, live_fg = "rgba(15, 118, 110, 0.10)", "#0f766e"
        res_bg, res_fg = "#eaeef2", "#57606a"

    max_commits = max([r["commits_30d"] for r in rows] + [1])
    total_commits = sum(r["commits_30d"] for r in rows)
    row_h = 36
    header_h = 44
    footer_h = 12
    height = header_h + len(rows) * row_h + footer_h

    row_parts: List[str] = []
    for idx, r in enumerate(rows):
        y = header_h + idx * row_h
        is_live = r["badge"] == "LIVE"
        b_bg, b_fg = (live_bg, live_fg) if is_live else (res_bg, res_fg)
        bar_color = accent if is_live else accent_alt
        bar_w = max(8, int(240 * (r["commits_30d"] / max_commits))) if r["commits_30d"] > 0 else 6
        divider = (
            f'<line x1="24" y1="{y}" x2="856" y2="{y}" stroke="{border}" stroke-width="1" opacity="0.65" />'
            if idx > 0
            else ""
        )
        row_parts.append(
            f"""  <g>
    {divider}
    <text x="24" y="{y + 22}" class="row-title">{esc(r["label"])}</text>
    <rect x="236" y="{y + 8}" width="84" height="20" rx="5" fill="{b_bg}" />
    <text x="278" y="{y + 21.5}" text-anchor="middle" class="badge" fill="{b_fg}">{esc(r["badge"])}</text>
    <rect x="348" y="{y + 14}" width="240" height="8" rx="4" fill="{bar_bg}" />
    <rect x="348" y="{y + 14}" width="{bar_w}" height="8" rx="4" fill="{bar_color}" />
    <text x="742" y="{y + 22}" text-anchor="end" class="metric">{r["commits_30d"]} commits</text>
    <text x="852" y="{y + 22}" text-anchor="end" class="recency">{esc(format_recency(r["days_ago"]))}</text>
  </g>"""
        )

    rows_svg = "\n".join(row_parts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{height}" viewBox="0 0 880 {height}" fill="none">
  <style>
    .kicker {{ font: 600 11px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; letter-spacing: 0.08em; fill: {accent}; }}
    .meta {{ font: 500 11px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {muted}; }}
    .row-title {{ font: 600 13.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {title}; }}
    .badge {{ font: 600 9.5px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; letter-spacing: 0.06em; }}
    .metric {{ font: 600 12px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {title}; }}
    .recency {{ font: 400 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: {body}; }}
  </style>

  <rect x="0.5" y="0.5" width="879" height="{height - 1}" rx="12" fill="{bg}" stroke="{border}" />
  <rect x="1" y="1" width="878" height="{header_h - 4}" rx="11" fill="{panel}" />
  <line x1="1" y1="{header_h - 4}" x2="879" y2="{header_h - 4}" stroke="{border}" stroke-width="1" />

  <text x="24" y="25" class="kicker">PRIVATE REPO PULSE (LAST 30 DAYS)</text>
  <text x="852" y="25" text-anchor="end" class="meta">{total_commits} total · {esc(updated_str)}</text>

{rows_svg}
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--out-dir", default="assets")
    args = parser.parse_args()

    now = dt.datetime.now(dt.timezone.utc)
    updated_str = now.strftime("%b %d")
    token = os.environ.get("PULSE_PAT", "").strip()

    rows: List[Dict[str, Any]] = []
    for idx, entry in enumerate(ALLOWLIST):
        stats = None
        if not args.demo and token:
            stats = fetch_repo_pulse(entry["repo"], token, now)
        if stats is None:
            stats = DEMO_FALLBACK[idx] if args.demo else {"commits_30d": 0, "days_ago": None}
        rows.append({**entry, **stats})

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "pulse-dark.svg").write_text(render_pulse_svg(rows, updated_str, "dark"), encoding="utf-8")
    (out_dir / "pulse-light.svg").write_text(render_pulse_svg(rows, updated_str, "light"), encoding="utf-8")


if __name__ == "__main__":
    main()
