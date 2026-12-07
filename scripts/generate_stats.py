#!/usr/bin/env python3
"""Generate assets/generated/github-stats.svg from the GitHub REST API."""

import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "assets" / "generated" / "github-stats.svg"
USERNAME = "viyuka13"


def fetch_repos() -> list[dict]:
    url = f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated"
    headers = {"User-Agent": "viyuka13-profile-stats"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    repos = fetch_repos()
    total = len(repos)
    forks = sum(1 for r in repos if r.get("fork"))
    original = total - forks

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 220" width="1000" height="220" role="img" aria-label="GitHub Activity Summary for {USERNAME}: {total} public repositories ({original} original, {forks} coursework/forks).">
  <rect width="1000" height="220" rx="8" fill="#0E1110"/>
  <rect x="1" y="1" width="998" height="218" rx="7" fill="none" stroke="#2A302D" stroke-width="1"/>
  <text x="32" y="42" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" letter-spacing="1.4">GITHUB SNAPSHOT · VIYUKA13</text>
  <line x1="32" y1="56" x2="968" y2="56" stroke="#2A302D" stroke-width="1"/>

  <text x="32" y="92" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13">PUBLIC REPOSITORIES</text>
  <text x="32" y="124" fill="#E6E8E3" font-family="Georgia, 'Times New Roman', serif" font-size="32" font-weight="bold">{total}</text>
  <text x="32" y="148" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12">{original} original · {forks} coursework/forks</text>

  <text x="360" y="92" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13">PRIMARY STACK</text>
  <text x="360" y="124" fill="#B5C96A" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="22" font-weight="bold">Java · Python</text>
  <text x="360" y="148" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12">Spring Boot, FastAPI, TypeScript, SQL</text>

  <text x="700" y="92" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13">CERTIFICATION</text>
  <text x="700" y="124" fill="#E6E8E3" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="22" font-weight="bold">Java SE 21 (94%)</text>
  <text x="700" y="148" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12">Oracle Certified Developer</text>

  <line x1="32" y1="176" x2="968" y2="176" stroke="#2A302D" stroke-width="1"/>
  <text x="32" y="198" fill="#8C938E" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12">Updated via GitHub Actions · Static fallback committed</text>
</svg>
"""
    OUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({total} repos)")


if __name__ == "__main__":
    main()
