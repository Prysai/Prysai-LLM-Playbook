# Publication sync recovery — 2026-12-11

**Record type:** dated live observation and candidate implementation evidence.
**Public baseline:** `main@c6f33bbe7735d346c3f39912a1f8b1add6cb7db3`, merged
through [PR #103](https://github.com/Prysai/Prysai-LLM-Playbook/pull/103).
**Owner:** `governance-maintainer`; **next review:** 2027-01-11.

## Observed failure and recovery

| Surface | Verified cause | Action and result |
| --- | --- | --- |
| Docs | Run `48894229869` built current main, but its Docs job waited for the `docs-prysai-production` environment reviewer. Public files were still dated September 11. | Approved that concrete current-main deployment using the authorized administrator account. The job succeeded; the platform guide now contains `2026-12-11-maintenance-refresh` and the corrected Node requirement. Its observed Last-Modified became `Fri, 11 Dec 2026 23:04:55 GMT`. |
| GitHub Pages | The Pages API returned `cname=prysai.com` and `html_url=http://prysai.com/`. The github.io URL redirected to the separate company homepage. | Backed up the nonsecret Pages settings and removed the incorrect CNAME. The API now returns `cname=null`, workflow build type, HTTPS enforced, and the independent github.io URL below. No company homepage content or DNS record was changed. |
| Hugging Face | The same run failed at `hf repo create`: `No such command 'repo'. Did you mean 'repos'?` | Candidate workflow pins `huggingface-hub==2.7.0` and uses `hf repos create`. Its create/upload help and flags were checked locally with that exact version. A real upload with this change has not run. |

The [publication run](https://github.com/Prysai/Prysai-LLM-Playbook/actions/runs/48894229869)
finished with successful build, Pages, and Docs jobs, and a failed Hugging Face
job. Its overall failure must not be reported as a successful complete run.
The separate exact-main quality run
[`48894229792`](https://github.com/Prysai/Prysai-LLM-Playbook/actions/runs/48894229792)
and security run
[`48894229738`](https://github.com/Prysai/Prysai-LLM-Playbook/actions/runs/48894229738)
completed successfully.

## Expanded public-byte evidence

The candidate verifier used the bounded `pages-candidate` downloaded from run
`48894229869`, not a rebuild from the dirty shared development checkout.
Both hosts passed comparisons for **820 paths**: entry assets plus every
existing Reader document declared by that artifact's locale manifest.

- Docs: `DEPLOYED_SITE_OK attempts=1 paths=820 base=https://docs.prysai.com/llm-playbook/`
- Pages: `DEPLOYED_SITE_OK attempts=1 paths=820 base=https://prysai.github.io/Prysai-LLM-Playbook/`

These are dated checks, not continuous monitoring. Before request pacing was
added, the full Docs scan returned 520 HTTP 429 responses. Those responses
were rate-limit failures, not demonstrated content mismatches. Repeating the
scan with the default 0.25-second request-start interval passed all 820 paths
in one attempt. Matching files are retained across retries so a transient
failure does not trigger another complete crawl.

Reproduce the comparison with the downloaded artifact:

```powershell
python -X utf8 scripts/check_deployed_site.py `
  --artifact <downloaded-pages-candidate-directory> `
  --base-url https://docs.prysai.com/llm-playbook/ `
  --attempts 2 --delay-seconds 10 --timeout-seconds 10 `
  --cache-buster c6f33bbe7735d346c3f39912a1f8b1add6cb7db3
```

Repeat with the independent Pages base URL. A later main merge needs that
merge's artifact and cache-buster SHA instead of this historical candidate.

## Authorized publication policy

The owner selected automatic publication after reviewed merges to `main`.
Authenticated environment API reads after the mutation confirmed:

- `docs-prysai-production` has no required-reviewer rule.
- `can_admins_bypass=false` remains unchanged.
- Its custom deployment policy contains only branch `main`, with no tag rule.
- Ruleset `20903386` remains active with an empty bypass list, signed commits,
  one approving PR review, and strict `candidate-evidence`,
  `repository-security`, and `pull-request-contract` checks.

The host configuration is live. The new exact-main quality/security gate,
per-surface retry input, expanded automatic verification, and pinned Hugging
Face command are repository changes that require normal review and merge
before they execute on main. See
[ADR-0054](../adr/0054-automatic-reviewed-main-publication.md) for the
authorization boundary, stale-transfer race, and recovery procedure.

## Local checks and limits

- Unified runner: 52 script suites plus unittest discovery, **53 passed**.
- Security validator passed; policy regression fixtures: **73 passed**.
- Project, structure, completeness, canonical English learning contract, and
  bounded Pages artifact checks passed. Workflow YAML parsed with five jobs
  and four selectable publication targets.
- The candidate main gate accepted the live current-main SHA using read-only
  metadata. Mocked cases reject stale/failed/wrong-event candidates and a
  newer active rerun; a main change during metadata reads also blocks publish.
- Public-verifier fixtures detect stale assets, stale translated documents,
  missing locale entries, wrong-path redirects, unsafe manifest paths, and
  transient 429 responses without refetching successful files.

`audit_input_archives.py` remains incomplete because no archive directory is
configured. This recovery does not close source-license, independent language
review, learner-study, or release-readiness requirements. Byte equality does
not establish editorial correctness, uptime, or production readiness.
