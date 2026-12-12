"""Exercise publication decisions without GitHub credentials or network calls."""

from __future__ import annotations

from copy import deepcopy

from check_publication_candidate import evaluate_candidate


SHA = "a" * 40
REPO = "Prysai/Prysai-LLM-Playbook"


def main() -> int:
    runs = {
        workflow: [{"id": 10, "run_attempt": 1, "head_sha": SHA,
                    "head_branch": "main", "event": "push",
                    "status": "completed", "conclusion": "success"}]
        for workflow in ("quality.yml", "security-policy.yml")
    }

    def check(data=runs, head=SHA):
        def read(path):
            if path.endswith("/git/ref/heads/main"):
                return {"object": {"sha": head}}
            for workflow, values in data.items():
                if f"/workflows/{workflow}/runs?" in path:
                    return {"workflow_runs": values}
            raise AssertionError(f"unexpected API request: {path}")
        return evaluate_candidate(REPO, SHA, read)

    assert check()[0] == "ready"
    assert check(head="b" * 40)[0] == "superseded"
    changed = deepcopy(runs)
    changed["quality.yml"][0]["conclusion"] = "failure"
    assert check(changed)[0] == "failed"
    changed = deepcopy(runs)
    changed["quality.yml"].append({**changed["quality.yml"][0], "run_attempt": 2,
                                 "status": "in_progress", "conclusion": None})
    assert check(changed)[0] == "waiting", "old successful attempt hid an active rerun"
    for field, value in (("head_sha", "b" * 40), ("head_branch", "feature"),
                         ("event", "pull_request")):
        changed = deepcopy(runs)
        changed["quality.yml"][0][field] = value
        assert check(changed)[0] == "waiting", f"accepted wrong {field}"
    changed = deepcopy(runs)
    changed["security-policy.yml"] = []
    assert check(changed)[0] == "waiting"

    ref_reads = 0

    def main_advances(path):
        nonlocal ref_reads
        if path.endswith("/git/ref/heads/main"):
            ref_reads += 1
            return {"object": {"sha": SHA if ref_reads == 1 else "b" * 40}}
        return {"workflow_runs": runs["quality.yml"]}

    assert evaluate_candidate(REPO, SHA, main_advances)[0] == "superseded"
    print("PUBLICATION_CANDIDATE_TESTS_OK checks=9 network=mocked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
