"""Generates real GitHub practice analytics and streak statistics in PRACTICE_STATS.md."""
from __future__ import annotations

import collections
import datetime
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
STATS_FILE = BASE_DIR / "PRACTICE_STATS.md"


def get_commit_dates() -> list[str]:
    result = subprocess.run(
        ["git", "log", "--date=short", "--format=%ad"],
        cwd=str(BASE_DIR),
        capture_output=True,
        text=True,
        check=True,
    )
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def generate_markdown() -> str:
    dates = get_commit_dates()
    counts = collections.Counter(dates)
    total_commits = len(dates)
    active_days = len(counts)
    day_folders = sorted(p.name for p in BASE_DIR.glob("day*") if p.is_dir())
    top_days = counts.most_common(10)

    lines = [
        "# Daily Python Practice -- Repository Analytics",
        "",
        f"> Automatically generated on **{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}**",
        "",
        "## Overview Metrics",
        "",
        "| Metric | Value |",
        "| :--- | :--- |",
        f"| Total Commits | **{total_commits}** |",
        f"| Active Coding Days | **{active_days}** |",
        f"| Practice Challenges Scaffolded | **{len(day_folders)}** |",
        f"| Peak Single-Day Commits | **{top_days[0][1] if top_days else 0}** ({top_days[0][0] if top_days else 'N/A'}) |",
        "",
        "## Top 10 Highest-Activity Days",
        "",
        "| Rank | Date | Commits | Intensity |",
        "| :---: | :---: | :---: | :--- |",
    ]

    max_count = top_days[0][1] if top_days else 1
    for rank, (date_str, count) in enumerate(top_days, 1):
        bar_len = max(1, int((count / max_count) * 20))
        bar = "#" * bar_len
        lines.append(f"| {rank} | `{date_str}` | **{count}** | `{bar}` |")

    lines.append("")
    return "\n".join(lines)


def main() -> int:
    STATS_FILE.write_text(generate_markdown(), encoding="utf-8")
    print(f"Wrote analytics report to {STATS_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
