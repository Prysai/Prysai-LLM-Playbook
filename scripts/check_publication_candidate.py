"""Allow publication only for current main with successful commit-bound checks.

This read-only gate waits on existing workflows; it does not rerun their tests,
approve a PR, change an environment, or obtain a deployment credential.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


WORKFLOWS = ("quality.yml", "security-policy.yml")


def evaluate_candidate(repository: str, sha: str, read) -> tuple[str, str]:
    """Return ready, waiting, failed, or superseded for one exact main SHA."""
    ref = read(f"repos/{repository}/git/ref/heads/main")
    if ref.get("object", {}).get("sha") != sha:
        return "superseded", "candidate is no longer the current main commit"
    pending = []
    for workflow in WORKFLOWS:
        data = read(f"repos/{repository}/actions/workflows/{workflow}/runs?head_sha={sha}&event=push&per_page=100")
        values = data.get("workflow_runs")
        if not isinstance(values, list) or not all(isinstance(run, dict) for run in values):
            raise ValueError("invalid workflow run metadata")
        runs = [run for run in values
                if run.get("head_sha") == sha and run.get("head_branch") == "main"
                and run.get("event") == "push"]
        if not runs:
            pending.append(f"{workflow}: no main push run yet")
            continue
        latest = max(runs, key=lambda run: (int(run["id"]), int(run.get("run_attempt", 1))))
        if latest.get("status") != "completed":
            pending.append(f"{workflow}: {latest.get('status')}")
        elif latest.get("conclusion") != "success":
            return "failed", f"{workflow}: {latest.get('conclusion')}"
    if pending:
        return "waiting", "; ".join(pending)
    # Main can advance while workflow metadata is being read.
    if read(f"repos/{repository}/git/ref/heads/main").get("object", {}).get("sha") != sha:
        return "superseded", "main advanced while validating workflow results"
    return "ready", "current main quality and security workflows passed"


def github_reader(token: str):
    def read(path: str):
        request = Request("https://api.github.com/" + path, headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Prysai-publication-gate/1",
        })
        try:
            with urlopen(request, timeout=20) as response:
                data = json.load(response)
                if not isinstance(data, dict):
                    raise ValueError("invalid GitHub metadata object")
                return data
        except HTTPError as exc:
            raise ValueError(f"GitHub publication metadata returned HTTP {exc.code}") from None
        except (OSError, URLError, TimeoutError, json.JSONDecodeError):
            raise ValueError("GitHub publication metadata is unavailable or invalid") from None
    return read


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--wait-seconds", type=int, default=0)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repository):
        parser.error("repository must be owner/name")
    if not re.fullmatch(r"[0-9a-f]{40}", args.sha):
        parser.error("sha must be a full lowercase commit SHA")
    if not 0 <= args.wait_seconds <= 1200:
        parser.error("wait-seconds must be between 0 and 1200")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        print("PUBLICATION_CANDIDATE_FAILED: a read-only GitHub token is required")
        return 1
    deadline = time.monotonic() + args.wait_seconds
    previous = None
    while True:
        try:
            state, message = evaluate_candidate(args.repository, args.sha, github_reader(token))
        except (ValueError, KeyError, TypeError, AttributeError):
            print("PUBLICATION_CANDIDATE_FAILED: GitHub metadata could not be validated")
            return 1
        if (state, message) != previous:
            print(f"PUBLICATION_CANDIDATE_{state.upper()} sha={args.sha} {message}", flush=True)
            previous = (state, message)
        if state == "ready":
            return 0
        if state != "waiting" or time.monotonic() >= deadline:
            return 1
        time.sleep(min(15, max(0, deadline - time.monotonic())))


if __name__ == "__main__":
    sys.exit(main())
