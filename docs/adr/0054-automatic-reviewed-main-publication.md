# ADR-0054: Automatic reviewed-main publication

## Status

Accepted owner direction on 2026-12-11; workflow implementation remains a
candidate until reviewed and merged. The live Docs environment and Pages
domain repairs are recorded separately in the
[dated recovery receipt](../quality/publication-sync-recovery-2026-12-11.md).

This supersedes ADR-0051's second Docs approval requirement and updates
ADR-0045's token permissions. It does not change content maturity.

## Date

2026-12-11

## Context

After PR #103 merged, the Docs publisher waited for an environment reviewer
while readers still received September files. GitHub Pages was bound to
`prysai.com`, redirecting the independent Pages URL to a separate company
homepage. The optional Hugging Face job failed because its unpinned CLI no
longer recognized `hf repo create`. One red workflow therefore obscured three
different host states.

The old public verifier checked 30 shell/asset paths. It could accept a site
whose navigation was current but whose Reader documents were stale. Expanding
that comparison to 820 paths also exposed HTTP 429 responses from the Docs
host, so full verification needs request pacing and selective retries.

The owner explicitly chose automatic publication of reviewed `main` changes.
GitHub's active ruleset already requires signed commits, an approving PR
review, current-base checks, and no bypass actors.

## Decision

1. Keep PR review as the change-approval boundary. Remove the duplicate Docs
   environment reviewer while retaining `can_admins_bypass=false` and the
   custom branch policy allowing only branch `main`. Environment settings
   remain host state and require independent API verification.
2. Before publishing, wait for the **same current-main SHA's** successful
   `quality.yml` and `security-policy.yml` push runs. Missing, running, failed,
   canceled, or superseded candidates cannot publish. The newest run attempt
   controls the decision. Build waiting is bounded to 1,200 seconds.
3. Keep the bounded, single candidate artifact and separate serialized
   publisher groups. Recheck current main and checks before each mutation.
   The Docs job downloads its trusted gate/verifier from the read-only build
   job, runs the gate before configuring the SSH key, and never checks out or
   builds repository source. Its token has only `actions: read` and
   `contents: read`; the latter reads the current main ref.
4. Verify Docs and the independent HTTPS github.io Pages URL against the same
   artifact after each publish. Compare shell assets, locale entries, and all
   existing Reader documents from the locale manifest. Reject unexpected
   host/path/scheme redirects and unsafe manifest paths. Pace requests at
   four starts per second by default; retry only failed paths. A failed
   comparison stays a visible publication failure.
5. Let maintainers retry `docs`, `pages`, or `huggingface` separately through
   `workflow_dispatch` on current main. A normal main push publishes all
   configured surfaces. `deploy=false` remains a build-only preview.
6. Pin Hugging Face's CLI to `huggingface-hub==2.7.0` and use the verified
   `hf repos create` command. Keep its failure independent from Docs/Pages,
   with an always-run summary naming each job result. A missing token is
   explicitly `not_configured`, not evidence of upload success.

## Alternatives considered

- Keeping a second manual deployment approval preserves the observed cause
  of stale Docs and conflicts with the owner's chosen publication policy.
- Removing main review or required checks would weaken change approval. It
  is unnecessary for automatic publication and is outside this decision.
- Rebuilding per host would allow different published bytes. Retaining one
  artifact makes the two comparisons meaningful.
- Checking only the homepage misses stale book text. Unpaced full checks can
  trigger rate limits and also give misleading failures.

## Limits and recovery

The version gate reduces stale queued publication but cannot lock the main
ref across an external transfer. If main advances just after the check, the
in-flight transfer can finish before the next serialized publisher replaces
it. A provider outage, failed new checks, or a later failed transfer still
needs an explicit retry. The workflow does not claim zero downtime.

Use Actions to dispatch `pages.yml` on current `main`, `deploy=true`, and the
failed `target`. Do not replay an old successful candidate to override newer
main. Roll back content by reverting through a reviewed PR, then publish the
resulting current-main artifact. To restore the previous deployment approval
policy, restore the named required reviewer and update this ADR, policy, and
tests together. The restricted SSH publisher and company homepage are outside
this code change; no credential rotation or DNS mutation is needed.

## Evidence and sources

- [Publication workflow](../../.github/workflows/pages.yml)
- [Candidate gate and fixtures](../../scripts/test_check_publication_candidate.py)
- [Public verifier and fixtures](../../scripts/test_check_deployed_site.py)
- [Security policy](../governance/repository-security-policy.yaml)
- [Live recovery receipt](../quality/publication-sync-recovery-2026-12-11.md)

References below were read for API/command behavior only. No vendor prose or
implementation was copied. Owner: `governance-maintainer`; next review:
2027-01-11.

| Source | Accessed | Scope |
| --- | --- | --- |
| [GitHub environment API](https://docs.github.com/en/rest/deployments/environments?apiVersion=2022-11-28#create-or-update-an-environment) | 2026-12-11 | Required reviewers and branch policy fields; resulting state checked through the authenticated API |
| [GitHub Pages API](https://docs.github.com/en/rest/pages/pages?apiVersion=2022-11-28#update-information-about-a-github-pages-site) | 2026-12-11 | A null CNAME removes the custom domain; resulting independent HTTPS URL checked live |
| [Hugging Face package metadata](https://pypi.org/pypi/huggingface-hub/json) | 2026-12-11 | Observed 2.7.0 package; `hf repos create --help` and `hf upload --help` checked locally with that exact version |

These are publication-integrity checks, not evidence of editorial accuracy,
native translation quality, learner outcomes, or production readiness.
