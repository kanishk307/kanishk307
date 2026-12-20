#!/usr/bin/env python3
"""
Generates subtle cumulative commit line-chart SVGs (light + dark) for each
project card in README.md from an explicit private repo allowlist.
Only aggregate daily commit counts are used; no code or commit messages leak.
"""

import argparse
import datetime as dt
import json
import os
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ALLOWLIST: List[Dict[str, Any]] = [
    {
        "slug": "madebyhumans",
        "repo": "kanishk307/madebyhumans",
        "local_dir": "madebyhumans",
        "width": 380,
        "kind": "build",
    },
    {
        "slug": "veyga",
        "repo": "kanishk307/smart-form-filler",
        "local_dir": "smart-form-filler",
        "width": 380,
        "kind": "build",
    },
    {
        "slug": "modello",
        "repo": "kanishk307/modello",
        "local_dir": "modello",
        "width": 780,
        "kind": "build",
    },
    {
        "slug": "food-ingredients",
        "repo": "kanishk307/food-ingredients-profit-maxing",
        "local_dir": "food-ingredients-profit-maxing",
        "width": 380,
        "kind": "research",
    },
    {
        "slug": "agentic-trading",
        "repo": "kanishk307/agentic-trading-research",
        "local_dir": "agentic-trading-research",
        "width": 380,
        "kind": "research",
    },
]


def github_get(url: str, token: str) -> Any:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "kanishk307-profile-commits",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_commit_counts_github(repo: str, token: str) -> Optional[Dict[str, int]]:
    """Fetch full commit date history for a repo via GitHub REST API."""
    counts: Counter[str] = Counter()
    for page in range(1, 30):
        qs = urllib.parse.urlencode({"per_page": 100, "page": page})
        try:
            items = github_get(f"https://api.github.com/repos/{repo}/commits?{qs}", token)
        except urllib.error.HTTPError:
            return None
        if not isinstance(items, list) or not items:
            break
        for item in items:
            commit_obj = item.get("commit", {})
            iso = (
                commit_obj.get("author", {}).get("date")
                or commit_obj.get("committer", {}).get("date")
            )
            if iso and len(iso) >= 10:
                counts[iso[:10]] += 1
        if len(items) < 100:
            break
    return dict(sorted(counts.items())) if counts else None


def fetch_commit_counts_local(repo_path: Path) -> Optional[Dict[str, int]]:
    """Read full commit date history from a local git clone."""
    if not (repo_path / ".git").exists():
        return None
    res = subprocess.run(
        ["git", "-C", str(repo_path), "log", "--format=%ad", "--date=short"],
        capture_output=True,
        text=True,
        check=True,
    )
    dates = [line.strip() for line in res.stdout.splitlines() if line.strip()]
    if not dates:
        return None
    return dict(sorted(Counter(dates).items()))


def fmt_date(d: dt.date) -> str:
    return f"{d.strftime('%b')} {d.day}"


def monotone_cubic_path(pts: List[Tuple[float, float]]) -> str:
    """Fritsch-Carlson monotone cubic spline SVG path (never overshoots)."""
    n = len(pts)
    if n == 0:
        return ""
    if n == 1:
        return f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"
    if n == 2:
        return f"M {pts[0][0]:.2f} {pts[0][1]:.2f} L {pts[1][0]:.2f} {pts[1][1]:.2f}"

    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    dx = [xs[i + 1] - xs[i] for i in range(n - 1)]
    dy = [ys[i + 1] - ys[i] for i in range(n - 1)]
    m = [dy[i] / dx[i] if dx[i] != 0 else 0.0 for i in range(n - 1)]

    t = [0.0] * n
    t[0] = m[0]
    t[-1] = m[-1]
    for i in range(1, n - 1):
        if m[i - 1] * m[i] <= 0:
            t[i] = 0.0
        else:
            t[i] = (m[i - 1] + m[i]) / 2.0

    for i in range(n - 1):
        if m[i] == 0:
            t[i] = 0.0
            t[i + 1] = 0.0
        else:
            a = t[i] / m[i]
            b = t[i + 1] / m[i]
            s = a * a + b * b
            if s > 9.0:
                tau = 3.0 / (s ** 0.5)
                t[i] = tau * a * m[i]
                t[i + 1] = tau * b * m[i]

    cmds = [f"M {xs[0]:.2f} {ys[0]:.2f}"]
    for i in range(n - 1):
        h = dx[i]
        c1x = xs[i] + h / 3.0
        c1y = ys[i] + t[i] * h / 3.0
        c2x = xs[i + 1] - h / 3.0
        c2y = ys[i + 1] - t[i + 1] * h / 3.0
        cmds.append(
            f"C {c1x:.2f} {c1y:.2f}, {c2x:.2f} {c2y:.2f}, {xs[i + 1]:.2f} {ys[i + 1]:.2f}"
        )
    return " ".join(cmds)


def render_cumulative_chart(
    slug: str,
    counts: Dict[str, int],
    width: int,
    theme: str,
    kind: str,
    end_d: dt.date,
) -> str:
    height = 84
    if theme == "dark":
        bg = "#10151c"
        border = "#262c36"
        title_fg = "#e6edf3"
        muted_fg = "#8b949e"
        grid_fg = "#30363d"
        if kind == "build":
            accent, fill_col = "#2dd4bf", "#2dd4bf"
        else:
            accent, fill_col = "#38bdf8", "#38bdf8"
        top_op, bot_op = "0.22", "0.01"
        halo_op = "0.22"
    else:
        bg = "#fafbfc"
        border = "#e6edf3"
        title_fg = "#1f2328"
        muted_fg = "#656d76"
        grid_fg = "#d8dee4"
        if kind == "build":
            accent, fill_col = "#0f766e", "#14b8a6"
        else:
            accent, fill_col = "#0369a1", "#0ea5e9"
        top_op, bot_op = "0.18", "0.01"
        halo_op = "0.18"

    first_d = dt.date.fromisoformat(min(counts.keys()))
    last_commit_d = dt.date.fromisoformat(max(counts.keys()))
    if last_commit_d > end_d:
        end_d = last_commit_d

    n_days = (end_d - first_d).days + 1
    days = [first_d + dt.timedelta(days=i) for i in range(n_days)]
    running = 0
    cum_vals: List[int] = []
    for d in days:
        running += counts.get(d.isoformat(), 0)
        cum_vals.append(running)

    total = max(running, 1)
    pad_l, pad_r = 14.0, 16.0
    plot_w = width - pad_l - pad_r
    top_y = 28.0
    base_y = 63.5
    plot_h = base_y - top_y

    pts: List[Tuple[float, float]] = []
    for i, v in enumerate(cum_vals):
        x = pad_l + (plot_w * i / max(n_days - 1, 1))
        y = base_y - (v / total) * plot_h
        pts.append((x, y))

    line_d = monotone_cubic_path(pts)
    area_d = f"{line_d} L {pts[-1][0]:.2f} {base_y:.2f} L {pts[0][0]:.2f} {base_y:.2f} Z"

    lx, ly = pts[-1]
    mid_label = ""
    if n_days >= 40:
        mid_d = first_d + dt.timedelta(days=n_days // 2)
        mid_x = pad_l + plot_w / 2.0
        mid_label = f'<text x="{mid_x:.1f}" y="77" text-anchor="middle" class="axis">{fmt_date(mid_d)}</text>'

    grad_id = f"cg-{slug}-{theme}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="{top_y}" x2="0" y2="{base_y}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{fill_col}" stop-opacity="{top_op}" />
      <stop offset="100%" stop-color="{fill_col}" stop-opacity="{bot_op}" />
    </linearGradient>
  </defs>
  <style>
    .kicker {{ font: 600 9.5px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; letter-spacing: 0.06em; fill: {muted_fg}; }}
    .stat {{ font: 600 10px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {title_fg}; }}
    .stat-muted {{ font: 400 10px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {muted_fg}; }}
    .axis {{ font: 500 9px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {muted_fg}; }}
  </style>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" fill="{bg}" stroke="{border}" />
  <circle cx="14" cy="14" r="2.8" fill="{accent}" />
  <text x="22" y="17.2" class="kicker">COMMITS</text>
  <text x="{width - 14}" y="17.2" text-anchor="end"><tspan class="stat">{running}</tspan><tspan class="stat-muted"> total · since {fmt_date(first_d)}</tspan></text>
  <line x1="{pad_l:.0f}" y1="{top_y + plot_h/2:.1f}" x2="{width - pad_r:.0f}" y2="{top_y + plot_h/2:.1f}" stroke="{grid_fg}" stroke-width="0.75" stroke-dasharray="2 3" opacity="0.4" />
  <path d="{area_d}" fill="url(#{grad_id})" />
  <path d="{line_d}" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none" />
  <line x1="{pad_l:.0f}" y1="{base_y + 0.5:.1f}" x2="{width - pad_r:.0f}" y2="{base_y + 0.5:.1f}" stroke="{grid_fg}" stroke-width="0.75" opacity="0.75" />
  <circle cx="{lx:.2f}" cy="{ly:.2f}" r="5.5" fill="{accent}" opacity="{halo_op}" />
  <circle cx="{lx:.2f}" cy="{ly:.2f}" r="2.6" fill="{accent}" />
  <text x="{pad_l:.0f}" y="77" class="axis">{fmt_date(first_d)}</text>
  {mid_label}
  <text x="{width - pad_r:.0f}" y="77" text-anchor="end" class="axis">{fmt_date(end_d)}</text>
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default="assets")
    parser.add_argument("--local-root", default="", help="Optional local projects directory to read git logs directly")
    args = parser.parse_args()

    today = dt.datetime.now(dt.timezone.utc).date()
    token = os.environ.get("PULSE_PAT", "").strip()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    local_root = Path(args.local_root) if args.local_root else None

    for entry in ALLOWLIST:
        counts: Optional[Dict[str, int]] = None
        if local_root is not None:
            counts = fetch_commit_counts_local(local_root / entry["local_dir"])
        elif token:
            counts = fetch_commit_counts_github(entry["repo"], token)

        if not counts:
            print(f"Skipping {entry['slug']}: no commit data retrieved")
            continue

        for theme in ("light", "dark"):
            svg = render_cumulative_chart(
                slug=entry["slug"],
                counts=counts,
                width=entry["width"],
                theme=theme,
                kind=entry["kind"],
                end_d=today,
            )
            out_file = out_dir / f"commits-{entry['slug']}-{theme}.svg"
            out_file.write_text(svg, encoding="utf-8")
        print(f"Updated {entry['slug']}: {sum(counts.values())} commits ({min(counts)} to {today})")


if __name__ == "__main__":
    main()
