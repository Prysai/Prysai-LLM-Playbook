# Plain-language audit and eight-language route review

**Reviewed:** 2026-12-11–2026-12-12. **Owner:** localization-maintainer.
**Next review:** 2027-01-12, or before accepting a locale change.
**Status:** AI-assisted editorial candidate; independent human language review pending.

## Scope and method

The baseline is `c6f33bbe7735d346c3f39912a1f8b1add6cb7db3`.
The read-only [prose audit](../../scripts/audit_plain_language.py) scanned all
790 unique existing Reader Markdown files declared in the locale manifest.
It found 25 dense-paragraph signals for inspection; the stock-opening and
possible-English-residue rules found no matches. These are review hints,
not 25 confirmed defects. Different
locale thresholds make the totals unsuitable for ranking language quality.
Headings, tables, code, comments, and quoted teaching examples are excluded;
this is not a full semantic or factual audit of the repository.

| Locale | Documents | Prose blocks | Review signals |
| --- | ---: | ---: | ---: |
| English | 104 | 5,489 | 3 |
| Simplified Chinese | 98 | 4,528 | 2 |
| Spanish | 98 | 3,595 | 1 |
| Japanese | 98 | 4,184 | 14 |
| Korean | 98 | 3,728 | 0 |
| German | 98 | 3,497 | 1 |
| Traditional Chinese (Taiwan) | 98 | 4,532 | 2 |
| French | 98 | 4,079 | 2 |

The clean-baseline scan was repeated after restoring the seven task-owned
route edits from verified saved candidates. The original source bytes were
not rewritten by the scanner. The [baseline findings inventory](native-language/plain-language-triage-2026-12-12.json)
keeps the paths, lines, excerpts, and triage boundary. An initial parser merged
adjacent list items and included identity/title-prefixed YAML metadata, inflating
its count to 435. Both parser issues were corrected with regression fixtures;
that preliminary count is superseded, not an improvement in document quality.
Reproduce the complete findings with:

```powershell
python -X utf8 scripts/audit_plain_language.py --json
python -X utf8 scripts/test_audit_plain_language.py
```

Four public GitHub projects were downloaded and inspected as references:
Humanizer, Humanizer-zh, shuorenhua, and native-localization-review. Their
exact revisions, license observations, adoption boundaries, and source URLs
are in the [tooling source review](../research/plain-language-tooling-review-2026-12-11.md).
No external installer was run and no external skill text or code is shipped.

## Editorial pilot

The semantic and prose review covers one complete content identity,
`first-safe-change-route`, in all eight languages. Separate AI editors read
the target-language page first, then compared it with English. The
[pilot style rules](../governance/plain-language-style.json) favor explicit
actions, ordinary tutorial language, accurate conditions, and keeping useful
safety/status disclosures. German keeps `du`; Taiwan wording follows the
existing local register. A generic English phrase ban is not applied globally.

English remains unchanged, with 13 recorded keep decisions in its
[decision ledger](native-language/first-safe-change-EN.jsonl). Seven localized
candidates contain 110 change decisions and five keep decisions. Counts
describe ledger rows, not independent factual bugs or measured improvements.

| Locale | Change decisions | Keep decisions | Example addressed |
| --- | ---: | ---: | --- |
| Simplified Chinese | 10 | 1 | Literal fixture terminology; distinguish browser title from in-page heading |
| Spanish | 12 | 1 | `paso` used for a successful test result; clearer exercise instructions |
| Japanese | 16 | 1 | Separate changing CSS, adding a framework/form, and fetching an image |
| Korean | 19 | 0 | Literal noun chains; restore the prohibition on changing CSS |
| German | 16 | 0 | Explain a disposable practice project; analytics means usage analysis |
| Traditional Chinese (Taiwan) | 23 | 1 | Local tutorial wording and the browser title/heading distinction |
| French | 14 | 1 | Title versus heading, explicit viewport width, method versus pattern |

Seventeen correctness proposals received separate AI skeptical checks.
Fifteen were upheld; two were rejected because the proposed Chinese and
Taiwan rewrites could drop the constraint of one permitted local edit.
The original restriction was retained. The French title and width fixes
affect one paragraph and were composed into one ledger key. Spec-governed
wording decisions are separate from these correctness checks.

Each locale PR carries its own source diff and decision ledger, with the
baseline and candidate file hashes. The ledger records rejected alternatives
as well as applied candidates. AI review remains disclosed and does not
provide the named independent human reviewer required by the
[translation contribution protocol](../governance/translation-contribution-protocol.md).

## Preservation and local rendering

Across all seven candidate source files, a baseline comparison preserved
identity comments, fenced code bodies, inline-code contents and order,
link destinations, headings, numeric tokens, and brace placeholders.
Commands, URLs, source revision metadata, translation maturity, and learner
status were not changed. The prose around existing technical tokens was edited.

A local bounded Pages artifact was rendered with the repository's pinned
Playwright/Chromium. All eight routes passed at both 1440px and 390px widths:
16 page checks. The checks covered localized headings, document language,
visible in-progress notices, same-locale Reader links, the expected checker
tokens, horizontal overflow, and page script errors. Chinese and French
narrow-page screenshots were also inspected. The browser and local server
were closed after the run. This was a local candidate check, not a public
deployment or an accessibility review.

## Remaining work and evidence boundaries

The structural locale matrix still reports 56 full units per language and
zero structural issues. The localized learning-contract audit still reports
seven attention items across 280 units: German Chapter 5; Spanish and German
Chapter 11; and Japanese, Korean, German, and French Lab 001. These are heading
coverage prompts for review, not confirmed mistranslations or completed edits.

The French route introduction still describes an optional route where the
current English source describes the default beginner sandbox. Some
continuation/status notices also differ from English. These source-alignment
questions remain for a separate scoped review; this prose pilot does not
silently promote or remove governance notices. The English route's dense
evidence vocabulary was reviewed and kept within this pilot.

Independent human native-language review, full semantic review of the other
Reader documents, learner comprehension, model behavior, and live publication
remain unverified. The optional original-input archive audit is
`not_configured`; those archive contents were not inspected. Content remains
`candidate`, translations `in-progress`, and learner execution `not_run`.

## Repository checks

The audit branch passed project structure, content completeness, canonical
English learning contract, localization, local links, site i18n, update
registry, locale matrix, and localized learning-contract checks. Locale
manifest and search-index generators were rerun and passed `--check` without
changing their outputs. The temporary Pages build passed. The unified test
runner passed 53 processes (52 focused script suites plus unittest discovery),
including the new read-only prose-audit tests. Additional regression cases
protect identity/title-prefixed YAML and separate list items. The optional archive audit
returned incomplete `not_configured`, as disclosed above.

Each locale slice reruns its focused contracts and both generators before
submission. Public CI and human review remain distinct from these local checks.

## Review slices

The tooling/audit work and seven locale changes are submitted separately.
Each locale PR contains only this content identity and one target language.
The common audit/tooling change is [PR #105](https://github.com/Prysai/Prysai-LLM-Playbook/pull/105).
The localized candidates are:

| Locale | PR |
| --- | --- |
| Simplified Chinese | [#106](https://github.com/Prysai/Prysai-LLM-Playbook/pull/106) |
| Spanish | [#107](https://github.com/Prysai/Prysai-LLM-Playbook/pull/107) |
| Japanese | [#108](https://github.com/Prysai/Prysai-LLM-Playbook/pull/108) |
| Korean | [#109](https://github.com/Prysai/Prysai-LLM-Playbook/pull/109) |
| German | [#110](https://github.com/Prysai/Prysai-LLM-Playbook/pull/110) |
| Traditional Chinese (Taiwan) | [#111](https://github.com/Prysai/Prysai-LLM-Playbook/pull/111) |
| French | [#112](https://github.com/Prysai/Prysai-LLM-Playbook/pull/112) |

Each source change also regenerates the shared search index. After merging a
locale slice, refresh the remaining slices from main and rerun both generators
if Git reports a generated-file conflict. Do not hand-merge generated excerpts.
No slice is merged or declared independently language-reviewed by this report.
