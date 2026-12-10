#!/usr/bin/env python3
"""Generate deterministic portfolio-matched SVG assets for amanhammadK's GitHub profile README.

Zero external Python dependencies (stdlib only) so it runs cleanly both locally and in
GitHub Actions (.github/workflows/update-stats.yml).
"""

from __future__ import annotations

import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USERNAME = "amanhammadK"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# Exact tokens from https://aman-hammad-portfolio-5g1p.vercel.app/
ESPRESSO = "#161012"
SURFACE = "#1f1619"
RAISED = "#2b1e22"
CREAM = "#f8f5ec"
PAPER = "#fbf8f1"
PAPER_RULE = "#d9cfbd"
META_INK = "#5b4a4f"
MUTED_DARK = "#b8afa4"
HAIRLINE_DARK = "#35282c"

MANILA = "#efe6d2"
TERRACOTTA = "#e2725b"
CLARET = "#7f1734"
CHARCOAL = "#2a1d21"
VERMILION = "#e3513b"

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Space Grotesk', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def _dither_strip(y: int, width: int = 900, step: int = 6) -> str:
    """Deterministic pixel-dithered horizon band matching the portfolio footer strip."""
    rects: list[str] = []
    # 3 pixel rows of stepped vermilion / terracotta / claret dither
    for row, (color, mod, offset) in enumerate(
        [
            (CLARET, 3, 0),
            (TERRACOTTA, 2, 1),
            (VERMILION, 1, 0),
        ]
    ):
        ry = y + row * 4
        for x in range(0, width, step):
            if ((x // step) + offset) % mod == 0:
                rects.append(f'<rect x="{x}" y="{ry}" width="{step - 2}" height="3" fill="{color}"/>')
    return "\n  ".join(rects)


def _folder_tab(x: int, y: int, w: int, h: int, fill: str, ink: str, num: str, label: str, active: bool = False) -> str:
    """Pixel-stepped folder tab mirroring the portfolio's 01-05 desk tabs."""
    ty = y - (6 if active else 0)
    th = h + (6 if active else 0)
    # 4px pixel-chamfered top corners
    pts = f"{x+4},{ty} {x+w-4},{ty} {x+w-4},{ty+4} {x+w},{ty+4} {x+w},{ty+th} {x},{ty+th} {x},{ty+4} {x+4},{ty+4}"
    num_opacity = "0.78" if not active else "0.92"
    return (
        f'<polygon points="{pts}" fill="{fill}"/>'
        f'<text x="{x+14}" y="{ty+21}" font-family="{MONO}" font-size="11" font-weight="600" '
        f'letter-spacing="1.4" fill="{ink}" opacity="{num_opacity}">{num}</text>'
        f'<text x="{x+36}" y="{ty+21}" font-family="{MONO}" font-size="11" font-weight="500" '
        f'letter-spacing="1.5" fill="{ink}">{label}</text>'
    )


def render_hero(dark: bool) -> str:
    bg = ESPRESSO if dark else CREAM
    frame_stroke = HAIRLINE_DARK if dark else PAPER_RULE
    chrome_bg = ESPRESSO
    chrome_ink = CREAM
    chrome_rule = HAIRLINE_DARK
    paper_shadow = "#0b0708" if dark else "#d2c6b0"

    tabs = [
        (28, 66, 152, 32, MANILA, ESPRESSO, "01", "WORK", False),
        (186, 66, 152, 32, TERRACOTTA, ESPRESSO, "02", "LAB", False),
        (344, 66, 166, 32, CLARET, CREAM, "03", "ABOUT", True),
        (516, 66, 174, 32, CHARCOAL, CREAM, "04", "SERVICES", False),
        (696, 66, 176, 32, VERMILION, ESPRESSO, "05", "CONTACT", False),
    ]
    tabs_svg = "\n  ".join(_folder_tab(*t) for t in tabs)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="340" viewBox="0 0 900 340" role="img" aria-label="Aman Hammad - AI Solutions Architect and AI Systems Engineer">
  <rect width="900" height="340" fill="{bg}"/>
  <rect x="0.5" y="0.5" width="899" height="339" fill="none" stroke="{frame_stroke}"/>

  <!-- Persistent portfolio top chrome bar -->
  <rect x="0" y="0" width="900" height="44" fill="{chrome_bg}"/>
  <rect x="28" y="18" width="8" height="8" fill="{VERMILION}"/>
  <text x="46" y="26" font-family="{MONO}" font-size="12" font-weight="600" letter-spacing="2.4" fill="{chrome_ink}">AMAN HAMMAD</text>
  <rect x="752" y="10" width="120" height="24" fill="none" stroke="{HAIRLINE_DARK}" stroke-width="1.2"/>
  <text x="812" y="26" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="500" letter-spacing="1.8" fill="{CREAM}">AI SYSTEMS</text>
  <line x1="0" y1="44" x2="900" y2="44" stroke="{chrome_rule}" stroke-width="1"/>

  <!-- 5-folder pixel-notched tab strip -->
  {tabs_svg}

  <!-- Active Claret Folder 03 Band -->
  <rect x="0" y="98" width="900" height="226" fill="{CLARET}"/>
  <text x="28" y="121" font-family="{MONO}" font-size="10.5" font-weight="500" letter-spacing="1.8" fill="{CREAM}" opacity="0.82">DESK / FOLDER 03 / GITHUB PROFILE DOSSIER</text>
  <rect x="738" y="107" width="134" height="22" fill="none" stroke="{CREAM}" stroke-opacity="0.45" stroke-width="1"/>
  <text x="805" y="122" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="500" letter-spacing="1.5" fill="{CREAM}">GITHUB.COM</text>

  <!-- Archival Paper Dossier Sheet -->
  <rect x="33" y="142" width="844" height="168" fill="{paper_shadow}" opacity="0.35"/>
  <rect x="28" y="137" width="844" height="168" fill="{PAPER}" stroke="{PAPER_RULE}" stroke-width="1"/>
  <text x="54" y="160" font-family="{MONO}" font-size="10" font-weight="500" letter-spacing="1.8" fill="{META_INK}">DOSSIER · AI SOLUTIONS ARCHITECT &amp; SYSTEMS ENGINEER</text>
  <line x1="54" y1="170" x2="846" y2="170" stroke="{PAPER_RULE}" stroke-width="1"/>

  <!-- Editorial Display Serif Headline + Vermilion Rule -->
  <text x="54" y="226" font-family="{SERIF}" font-size="52" font-weight="400" letter-spacing="-1" fill="{ESPRESSO}">Aman Hammad</text>
  <line x1="54" y1="238" x2="412" y2="238" stroke="{VERMILION}" stroke-width="2.5"/>

  <!-- Tagline & Subcopy -->
  <text x="54" y="264" font-family="{SANS}" font-size="16" font-weight="600" fill="{ESPRESSO}">I build AI systems that survive production.</text>
  <text x="54" y="286" font-family="{SANS}" font-size="13" font-weight="400" fill="{META_INK}">Multi-Agent Orchestration · MCP &amp; Tool-Boundary Security · Evaluation Gates · Full-Stack AI</text>

  <!-- Right-side Stamp & Tactile Pixel Chips -->
  <rect x="656" y="186" width="190" height="32" fill="none" stroke="{VERMILION}" stroke-width="1.6"/>
  <rect x="660" y="190" width="182" height="24" fill="none" stroke="{VERMILION}" stroke-width="0.7" stroke-dasharray="3,2"/>
  <text x="751" y="206" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.8" fill="{VERMILION}">VERIFIED · PRODUCTION</text>

  <!-- Pixel-stepped tactile chips -->
  <polygon points="658,236 756,236 756,239 759,239 759,264 756,264 756,267 658,267 658,264 655,264 655,239 658,239" fill="{VERMILION}"/>
  <text x="707" y="255" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.2" fill="{ESPRESSO}">AGENT OPS</text>

  <polygon points="770,236 844,236 844,239 847,239 847,264 844,264 844,267 770,267 770,264 767,264 767,239 770,239" fill="{MANILA}" stroke="{PAPER_RULE}" stroke-width="1"/>
  <text x="807" y="255" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.2" fill="{ESPRESSO}">OSS PRs</text>

  <text x="846" y="286" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="1.1" fill="{META_INK}">PAKISTAN · REMOTE WORLDWIDE</text>

  <!-- Dithered horizon strip -->
  <rect x="0" y="324" width="900" height="16" fill="{ESPRESSO}"/>
  {_dither_strip(326)}
</svg>
"""


def render_telemetry(stats: dict[str, Any], dark: bool) -> str:
    bg = ESPRESSO if dark else PAPER
    panel_bg = SURFACE if dark else CREAM
    border = HAIRLINE_DARK if dark else PAPER_RULE
    ink = CREAM if dark else ESPRESSO
    muted = MUTED_DARK if dark else META_INK
    num_primary = CREAM if dark else ESPRESSO
    accent_bar_bg = RAISED if dark else "#e7decc"

    contribs = f"{stats['total_contributions']:,}"
    repos = str(stats["public_repos"])
    prs_total = str(stats["total_prs"])
    oss_merged = stats["external_prs_merged"]
    oss_open = stats["external_prs_open"]
    oss_str = f"{oss_merged} merged · {oss_open} open"
    updated = stats["updated_utc"]

    # Language bar math (top 4 + Other)
    raw_langs: list[tuple[str, float]] = stats["top_langs"]
    top4 = raw_langs[:4]
    other_pct = round(max(0.0, 100.0 - sum(p for _, p in top4)), 1)
    if other_pct > 0:
        langs = top4 + [("Other", other_pct)]
    else:
        langs = top4

    palette = [VERMILION, TERRACOTTA, MANILA if dark else CLARET, CLARET if dark else "#b9a98a", "#5b4a4f"]
    bar_x, bar_y, bar_w, bar_h = 486, 86, 384, 16
    bar_segments: list[str] = []
    cx = float(bar_x)
    for i, (name, pct) in enumerate(langs):
        seg_w = max(4.0, bar_w * (pct / 100.0)) if pct > 0 else 0.0
        if i == len(langs) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cx)
        if seg_w > 0:
            bar_segments.append(f'<rect x="{cx:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{palette[i % len(palette)]}"/>')
            cx += seg_w

    legend_items: list[str] = []
    for i, (name, pct) in enumerate(langs):
        col = i % 2
        row = i // 2
        lx = 486 + col * 198
        ly = 126 + row * 24
        color = palette[i % len(palette)]
        legend_items.append(
            f'<rect x="{lx}" y="{ly-9}" width="9" height="9" fill="{color}"/>'
            f'<text x="{lx+16}" y="{ly}" font-family="{MONO}" font-size="11.5" fill="{ink}">{name}</text>'
            f'<text x="{lx+172}" y="{ly}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{muted}">{pct:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="224" viewBox="0 0 900 224" role="img" aria-label="GitHub Telemetry and Language Mix">
  <rect width="900" height="224" fill="{bg}"/>
  <rect x="0.5" y="0.5" width="899" height="223" fill="none" stroke="{border}"/>

  <!-- Left Panel: GitHub Telemetry -->
  <rect x="18" y="18" width="424" height="188" fill="{panel_bg}" stroke="{border}" stroke-width="1"/>
  <rect x="18" y="18" width="424" height="4" fill="{VERMILION}"/>
  <text x="36" y="46" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.8" fill="{VERMILION}">DESK / TELEMETRY · 12M</text>
  <text x="424" y="46" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1.1" fill="{muted}">SYNCED {updated}</text>
  <line x1="36" y1="58" x2="424" y2="58" stroke="{border}" stroke-width="1"/>

  <!-- 2x2 Metric Grid -->
  <text x="36" y="102" font-family="{SERIF}" font-size="34" fill="{VERMILION}">{contribs}</text>
  <text x="36" y="119" font-family="{MONO}" font-size="10" letter-spacing="1.4" fill="{muted}">CONTRIBUTIONS (12M)</text>

  <text x="242" y="102" font-family="{SERIF}" font-size="34" fill="{num_primary}">{repos}</text>
  <text x="242" y="119" font-family="{MONO}" font-size="10" letter-spacing="1.4" fill="{muted}">PUBLIC REPOSITORIES</text>

  <line x1="36" y1="134" x2="424" y2="134" stroke="{border}" stroke-width="1"/>

  <text x="36" y="174" font-family="{SERIF}" font-size="32" fill="{TERRACOTTA}">{prs_total}</text>
  <text x="36" y="191" font-family="{MONO}" font-size="10" letter-spacing="1.4" fill="{muted}">PULL REQUESTS</text>

  <text x="242" y="172" font-family="{SERIF}" font-size="22" fill="{num_primary}">{oss_str}</text>
  <text x="242" y="191" font-family="{MONO}" font-size="10" letter-spacing="1.4" fill="{muted}">UPSTREAM OSS PRs</text>

  <!-- Right Panel: Language Mix -->
  <rect x="458" y="18" width="424" height="188" fill="{panel_bg}" stroke="{border}" stroke-width="1"/>
  <rect x="458" y="18" width="424" height="4" fill="{TERRACOTTA}"/>
  <text x="486" y="46" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.8" fill="{TERRACOTTA}">DESK / LANGUAGE MIX</text>
  <text x="866" y="46" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1.1" fill="{muted}">OWNED PUBLIC REPOS</text>
  <line x1="486" y1="58" x2="866" y2="58" stroke="{border}" stroke-width="1"/>

  <!-- Stacked Editorial Bar -->
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" fill="{accent_bar_bg}"/>
  {"".join(bar_segments)}
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" fill="none" stroke="{border}" stroke-width="1"/>

  <!-- Language Legend -->
  {"".join(legend_items)}
</svg>
"""


def render_footer(dark: bool) -> str:
    outer_border = HAIRLINE_DARK if dark else PAPER_RULE
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="132" viewBox="0 0 900 132" role="img" aria-label="Send a signal - Contact Aman Hammad">
  <rect width="900" height="132" fill="{VERMILION}"/>
  <rect x="0.5" y="0.5" width="899" height="131" fill="none" stroke="{outer_border}"/>

  <text x="32" y="29" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.8" fill="{ESPRESSO}" opacity="0.82">DESK / FOLDER 05 / WORK WITH ME</text>
  <text x="32" y="80" font-family="{SERIF}" font-size="44" font-weight="400" letter-spacing="-0.8" fill="{ESPRESSO}">Send a signal.</text>
  <text x="32" y="106" font-family="{SANS}" font-size="13.5" font-weight="500" fill="{ESPRESSO}" opacity="0.9">AI Solutions Architecture · LLM &amp; MCP Security Audits · Production Multi-Agent Systems</text>

  <!-- Tactile Cream Paper Action Plate -->
  <rect x="614" y="42" width="256" height="44" fill="{ESPRESSO}" opacity="0.22"/>
  <rect x="610" y="38" width="256" height="44" fill="{PAPER}" stroke="{ESPRESSO}" stroke-width="1.2"/>
  <text x="738" y="64" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{ESPRESSO}">AMANHAMMADK@GMAIL.COM</text>

  <rect x="0" y="120" width="900" height="12" fill="{ESPRESSO}"/>
  {_dither_strip(121)}
</svg>
"""


def render_divider() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="14" viewBox="0 0 900 14" role="img" aria-hidden="true">
  <rect width="900" height="14" fill="{ESPRESSO}"/>
  {_dither_strip(1)}
</svg>
"""


def fetch_github_stats(token: str) -> dict[str, Any]:
    query = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
          totalCount
          nodes {
            stargazerCount
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name }
              }
            }
          }
        }
        contributionsCollection {
          contributionCalendar { totalContributions }
        }
        pullRequests(first: 100) {
          totalCount
          nodes {
            state
            merged
            repository { nameWithOwner isPrivate }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "amanhammadK-profile-assets",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))["data"]["user"]

    langs: dict[str, int] = {}
    for repo in data["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            langs[name] = langs.get(name, 0) + edge["size"]
    total_bytes = sum(langs.values()) or 1
    top_langs = [(n, round(sz * 100.0 / total_bytes, 1)) for n, sz in sorted(langs.items(), key=lambda x: x[1], reverse=True)[:6]]

    ext_prs = [
        p
        for p in data["pullRequests"]["nodes"]
        if not p["repository"]["isPrivate"] and not p["repository"]["nameWithOwner"].startswith(f"{USERNAME}/")
    ]
    return {
        "followers": data["followers"]["totalCount"],
        "public_repos": data["repositories"]["totalCount"],
        "total_contributions": data["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "total_prs": data["pullRequests"]["totalCount"],
        "external_prs_merged": sum(1 for p in ext_prs if p["merged"]),
        "external_prs_open": sum(1 for p in ext_prs if p["state"] == "OPEN"),
        "top_langs": top_langs,
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    }


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN or GH_TOKEN environment variable is required")

    stats = fetch_github_stats(token)
    ASSETS.mkdir(parents=True, exist_ok=True)

    (ASSETS / "hero-desk-dark.svg").write_text(render_hero(dark=True), encoding="utf-8")
    (ASSETS / "hero-desk-light.svg").write_text(render_hero(dark=False), encoding="utf-8")
    (ASSETS / "telemetry-dark.svg").write_text(render_telemetry(stats, dark=True), encoding="utf-8")
    (ASSETS / "telemetry-light.svg").write_text(render_telemetry(stats, dark=False), encoding="utf-8")
    (ASSETS / "signal-footer-dark.svg").write_text(render_footer(dark=True), encoding="utf-8")
    (ASSETS / "signal-footer-light.svg").write_text(render_footer(dark=False), encoding="utf-8")
    (ASSETS / "divider.svg").write_text(render_divider(), encoding="utf-8")
    print(f"Generated 7 portfolio-matched SVGs in {ASSETS} (stats={stats})")


if __name__ == "__main__":
    main()
