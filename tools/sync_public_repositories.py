#!/usr/bin/env python3
"""Refresh the public-only GitHub repository snapshot used by the portfolio."""

from __future__ import annotations

import argparse
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


OWNER = "mujahid-ali-F"
OUTPUT = Path(__file__).resolve().parents[1] / "github-projects.json"
FIELDS = (
    "id",
    "name",
    "full_name",
    "description",
    "html_url",
    "homepage",
    "language",
    "topics",
    "created_at",
    "updated_at",
    "pushed_at",
    "stargazers_count",
    "forks_count",
    "fork",
    "archived",
    "default_branch",
)


def fetch_repositories() -> list[dict[str, object]]:
    repos: list[dict[str, object]] = []
    page = 1
    while page <= 10:
        url = (
            f"https://api.github.com/users/{OWNER}/repos"
            f"?type=owner&sort=updated&per_page=100&page={page}"
        )
        request = Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "ubuntu-portfolio-public-project-sync",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        try:
            with urlopen(request, timeout=25) as response:
                batch = json.load(response)
        except (HTTPError, URLError, TimeoutError) as error:
            raise RuntimeError(f"GitHub API request failed on page {page}: {error}") from error
        if not isinstance(batch, list):
            raise RuntimeError("GitHub returned an unexpected repository response")
        for repo in batch:
            if not isinstance(repo, dict) or repo.get("private") is True:
                continue
            owner = repo.get("owner")
            if not isinstance(owner, dict) or str(owner.get("login", "")).lower() != OWNER.lower():
                continue
            repos.append({field: repo.get(field) for field in FIELDS})
        if len(batch) < 100:
            break
        page += 1
    repos.sort(key=lambda repo: str(repo.get("updated_at") or ""), reverse=True)
    return repos


def read_current() -> dict[str, object]:
    if not OUTPUT.exists():
        return {}
    try:
        value = json.loads(OUTPUT.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def check_snapshot() -> int:
    value = read_current()
    repos = value.get("repos")
    if value.get("owner") != OWNER or not isinstance(repos, list):
        raise RuntimeError("Snapshot must include this owner and a repositories array")
    for repo in repos:
        if not isinstance(repo, dict) or repo.get("private") is True:
            raise RuntimeError("Snapshot contains invalid or private repository data")
        if not str(repo.get("full_name", "")).lower().startswith(f"{OWNER}/".lower()):
            raise RuntimeError("Snapshot contains a repository outside the portfolio owner")
    print(f"Snapshot valid: {len(repos)} public repositories")
    return 0


def write_snapshot(repos: list[dict[str, object]]) -> int:
    current = read_current()
    if current.get("owner") == OWNER and current.get("repos") == repos:
        print("Public repository snapshot is current; no file change needed")
        return 0
    snapshot = {
        "owner": OWNER,
        "source": "GitHub public repositories API",
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "repos": repos,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    temp_path: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=OUTPUT.parent, delete=False
        ) as temp:
            json.dump(snapshot, temp, ensure_ascii=False, indent=2)
            temp.write("\n")
            temp_path = temp.name
        os.replace(temp_path, OUTPUT)
    finally:
        if temp_path and os.path.exists(temp_path):
            os.unlink(temp_path)
    print(f"Wrote {len(repos)} public repositories to {OUTPUT.name}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate the checked-in snapshot without network access")
    args = parser.parse_args()
    if args.check:
        return check_snapshot()
    return write_snapshot(fetch_repositories())


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as error:
        raise SystemExit(str(error))
