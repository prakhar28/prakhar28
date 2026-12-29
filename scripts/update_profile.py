"""Refresh the recent-activity section of the profile README.

Fills the block between <!--LIVE:START--> and <!--LIVE:END--> with the last
push date of each project in PROJECTS, newest first. Only projects listed here
are ever shown.
"""
import datetime as dt
import json
import os
import re
import urllib.request
from pathlib import Path

USER = os.environ.get("GH_USER", "prakhar28")
README = Path(__file__).resolve().parent.parent / "README.md"
PROJECTS = {
    "statusquo": "Permission-aware AI agent that cross-checks meetings, Jira, GitHub and Slack to report verified status and draft tickets",
    "AiVillage": "Local-first 5-agent job application system with atomic folder state, Gemini-to-Ollama failover, and a 16-bit RPG Mission Control UI",
    "ai-trip-planner": "Autonomous planning agent on a scalable worker architecture with replayable SSE streaming, cost controls and CI-gated evals",
    "daily-ai-digest": "Autonomous pipeline that scans, classifies and ranks 150 top stories and publishes a curated AI briefing every day",
}


def get(url: str, token: str | None = None):
    headers = {"User-Agent": f"{USER}-profile", "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
        return json.load(r)


def recent_projects() -> list[str]:
    repos = get(
        f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=100&type=owner",
        os.environ.get("GITHUB_TOKEN"),
    )
    rows = []
    for r in sorted(repos, key=lambda r: r["pushed_at"], reverse=True):
        if r["name"] in PROJECTS and not r["private"]:
            pushed = dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))
            rows.append(f"| [{r['name']}]({r['html_url']}) | {PROJECTS[r['name']]} | {pushed:%b %d, %Y} |")
    return rows


def main() -> None:
    now = dt.datetime.now(dt.timezone.utc)
    rows = recent_projects()
    if not rows:
        raise SystemExit("No projects returned; README left unchanged")

    block = "\n".join([
        "<!--LIVE:START-->",
        "| Project | What it is | Last updated |",
        "|---|---|---|",
        *rows,
        "",
        f"<sub>Updated automatically on {now:%b %d, %Y}</sub>",
        "<!--LIVE:END-->",
    ])
    text = README.read_text(encoding="utf-8")
    new = re.sub(r"<!--LIVE:START-->.*?<!--LIVE:END-->", lambda _: block, text, flags=re.S)
    README.write_text(new, encoding="utf-8")
    print("README activity section refreshed" if new != text else "no change")


if __name__ == "__main__":
    main()
