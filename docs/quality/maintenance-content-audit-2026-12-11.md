# Documentation maintenance audit — 2026-12-11

- Owner: `curriculum-maintainer`.
- Status: `candidate`; no learner, model-comparison, or platform-installation
  result is claimed. Next maintenance review: 2026-12-18.
- Baseline: public `main` at `e0597d36de933e0be62a1834ca9e43ba45437a44`.

## Why an update is needed

PR #102 is merged; its September 23 commit is the public baseline inspected
for this audit. Passing scheduled URL or security jobs since then does not
establish that product instructions are current. A fresh content check found
actionable drift in setup prerequisites, mobile support, approvals, model
retirement, and Cloud credential scope.

At baseline, `validate_timely_content.py --as-of 2026-12-11` rejected **11**
overdue `current` rows in the Grok Bot field note. A separate recursive scan
of JSON-compatible governance YAML found **120 `next_review` field occurrences
across 18 files** due on or before December 11. These are review obligations,
not 120 independently established content errors; repeated references can
describe the same underlying fact.

| Governance file | Due field occurrences at baseline |
| --- | ---: |
| `fact-impact-registry.yaml` | 28 |
| `page-trust-registry.yaml` | 26 |
| `update-registry.yaml` | 22 |
| `quality-register.yaml` | 13 |
| `content-status.yaml` | 9 |
| `repository-security-policy.yaml` | 7 |
| `gold-content-admission.yaml` | 4 |
| Eleven other governance files, including Core, locale, release, and URL audit records | 11 |

Reproduce the baseline inventory from that commit: parse each
`docs/governance/*.yaml` file that is valid JSON, recursively traverse objects
and lists, and count `next_review` string fields whose ISO date is less than
or equal to `2026-12-11`. This scan does not inspect prose dates or establish
whether a source still supports its claim.

## Corrections in this maintenance change

| Reader problem | Correction and evidence |
| --- | --- |
| DeepSeek Harness instructions relied on an old package observation and did not state the new published Node constraint. | Record `0.2.2-rc.5` and `engines.node >=24.9.0`; place the prerequisite before the first `npx` instruction. See the [platform source recheck](../research/platform-source-recheck-2026-12-11.md). |
| Grok Bot setup referred to a Cursor privacy setting. | Use the current Grok Build sign-in, conditional Grok account-link route, and Privacy Mode transition; preserve team-admin and eligibility limits. |
| The Grok field note excluded iPad and carried a September 403 as current. | Add the documented iPadOS 18+ support and the December 200/redirect observation; preserve the September observation as history. |
| Approval prose could imply that every payment is paused for a person. | Distinguish explicit Ask first rules and the exercise's human decision boundary from Auto Review and saved-card behavior. |
| August GPT-5.6 positioning and a blanket Cloud model restriction could be read as current guidance. | Add dated model positioning and retirement scope; mark superseded historical claims `stale`. See the [Codex source recheck](../research/codex-maintenance-source-recheck-2026-12-11.md). |
| Legacy Cloud's setup-only secret lifetime was described as universal Cloud behavior. | Name Legacy Cloud and separately summarize current direct variables and network-secret substitution. No credential path was tested. |
| The platform guide still routed foundation-first readers to the four-unit reference route. | Link the canonical five-unit LLM Foundation Core. No course breadth or outcome status changes. |

The Grok note keeps its original identity and private-report access date. Its
old API-absence search is explicitly `stale`; it was not replaced with a claim
that undocumented capabilities do not exist. The note's December 18 review
date schedules disposition of that unresolved historical row.

## Remaining work and boundaries

- Recheck the other overdue governance records by owner and claim, beginning
  with product safety/account scope and public release evidence. Historical
  dates remain visible rather than being extended without review.
- Synchronize affected translations against the new English revision and
  obtain independent language review. Existing translations retain their old
  source revisions and `in-progress` status.
- Run the existing five-unit learner observation and model-comparison
  protocols only when their required participants, authorization, and evidence
  are available. Static validators do not supply those outcomes.
- Supply the optional original input-archive directory for a complete local
  source-archive audit. An unconfigured archive audit remains incomplete.

## Validation and recovery

Local checks on December 11 passed: `validate_project.py`,
`validate_project_structure.py`, `validate_content_completeness.py`,
`validate_learning_contract.py --canonical-en`,
`validate_timely_content.py --as-of 2026-12-11`,
`validate_fact_impact_registry.py`, `validate_page_trust_registry.py`,
`validate_update_registry.py`, `validate_site_i18n.py`,
`audit_locale_content_matrix.py`, `audit_reader_locale_coverage.py`,
`check_local_links.py`, `build_site_locale_manifest.py --check`, and
`build_site_search_index.py --check`. These are scripts under `scripts/`, run
with `python -X utf8`. The search check covers 105 documents; locale coverage
checks paths and declarations, not translation quality.

The existing timely-content regression fixtures now read the current official
row's source cell and claim deadline, rather than depending on an old vendor
URL or assuming that every current claim shares the document's earliest review
date. Negative mutations must change the row. The focused suite passes 71
fixtures; the unified runner passes all 51 script suites plus unittest
discovery (`passed=52`, `failed=0`). Runtime validator behavior is unchanged.

`validate_core_course.py` still reports five units, five outcomes, and
`candidate / not_run`. `validate_release_readiness.py` accepts the honest
`not_ready` decision with a release-evidence blocker. `audit_input_archives.py`
returns `INPUT_ARCHIVE_AUDIT_INCOMPLETE` with six `not_configured` inputs.
Remote CI and merge state belong in the PR and must be checked separately.

Changes are documentation, generated Reader metadata, and the affected test
fixture. Recovery is a normal
revert of the maintenance commit followed by regeneration of locale/search
outputs. No installation, migration, credential submission, model trial,
production change, or external message is part of the content audit. GitHub
submission is a separate authorized delivery action. Release readiness and
the course's `candidate / not_run` boundary remain unchanged.
