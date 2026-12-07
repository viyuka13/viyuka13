#!/usr/bin/env python3
"""Render data/journal.json into README.md between JOURNAL:START and JOURNAL:END markers."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JOURNAL_PATH = ROOT / "data" / "journal.json"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- JOURNAL:START -->"
END_MARKER = "<!-- JOURNAL:END -->"


def format_section(title: str, items: list[str]) -> str:
    lines = [f"**{title}**"]
    for item in items:
        lines.append(f"- {item}")
    return "\n".join(lines)


def render() -> None:
    data = json.loads(JOURNAL_PATH.read_text(encoding="utf-8"))
    blocks = [
        format_section("Currently Building", data.get("currentlyBuilding", [])),
        format_section("Recently Explored", data.get("recentlyExplored", [])),
        format_section("Challenges", data.get("challenges", [])),
        format_section("Milestones", data.get("milestones", [])),
    ]
    rendered = f"{START_MARKER}\n\n" + "\n\n".join(blocks) + f"\n\n{END_MARKER}"

    readme = README_PATH.read_text(encoding="utf-8")
    if START_MARKER not in readme or END_MARKER not in readme:
        raise ValueError("Missing JOURNAL markers in README.md")

    before = readme.split(START_MARKER)[0]
    after = readme.split(END_MARKER)[1]
    README_PATH.write_text(before + rendered + after, encoding="utf-8")
    print("Updated README.md journal block.")


if __name__ == "__main__":
    render()
