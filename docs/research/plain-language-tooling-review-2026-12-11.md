# Plain-language and localization tools: source review

**Accessed:** 2026-12-11. **Owner:** localization-maintainer.
**Next review:** 2027-01-11. **Status:** reference-only tool evaluation.

## Selection

Four public repositories were downloaded with shallow Git clones for local,
read-only inspection. The table pins the inspected content rather than a
moving default branch. The downloads remain outside the distributed project
in its ignored work area. No installer, external agent, package hook, or
repository-supplied command was run.

| Repository | Inspected commit | License observed | Useful scope | Limit |
| --- | --- | --- | --- | --- |
| [blader/humanizer](https://github.com/blader/humanizer) | `a32f24407364c74c812b43c15926d638bee1e072` | Root MIT notice; skill declares MIT | Editorial patterns such as staged openings, inflated claims, repetition, and missing actors | Primarily a prose editing guide, not a multilingual fluency test |
| [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) | `f4518a8eab97b8bfebc66a89d34320a89bef6930` | Root MIT notice | Chinese expression, factual fidelity, and uncertainty preservation | Does not establish another language's idiom or human authorship |
| [fengyiqicoder/shuorenhua](https://github.com/fengyiqicoder/shuorenhua) | `0bdd4a7b39cd30dfecfd288a21962ab92ae36d44` | Root MIT notice; skill declares MIT | Making the next action and result easy to find | A response-format skill; its psychological generalizations and persistent-session instructions are not adopted |
| [aimerge-studio/native-localization-review](https://github.com/aimerge-studio/native-localization-review) | `95e7b770d99a9dc5a705fffcc8e035281cc77d76` | Root MIT notice | Target-language-first reading, later source comparison, per-locale conventions, placeholder checks, and recorded decisions | Agent judgments remain AI-assisted editorial proposals; they do not supply a named independent human language reviewer |

The upstream license observations apply to those snapshots. Linked source
material can have its own terms. The project does not redistribute or adapt
their skill text, code, examples, persona, or installer. The project's audit,
review rules, and wording are original work; sources inform the method only.
This avoids treating a top-level license as permission for every nested asset.

## Application to this repository

The project has Markdown chapters, labs, and routes, rather than one message
catalog. Its existing locale manifest and learning-contract validators supply
the mechanical inventory. A new read-only prose audit extracts paragraphs
from those declared files and records review signals with paths and line
numbers. It excludes fenced/indented code, metadata, quoted teaching examples,
inline code, and link destinations.

Language editors read each selected route in its target language before
looking at English. They then check meaning, operations, terminology, and
the exact code/link/status tokens. The pilot uses one existing content identity,
`first-safe-change-route`, across eight languages. Existing source revision
and translation maturity labels remain unchanged. Candidate language fixes
are submitted separately by locale under the translation contribution protocol.

The rules are scoped to beginner technical documentation. German keeps the
route's existing `du`; a finance-oriented example's `Sie` rule is irrelevant.
Chinese and Japanese punctuation is judged in its own language. Real negative
instructions and status disclosures stay even if a generic humanizer pattern
would flag their sentence shape. English is reviewed as the canonical source,
with any deferred source edit distinguished from localized corrections.

## Evidence limits

The audit reports possible editing work, not an AI percentage, a language
ranking, a native-fluency score, or an instruction to replace text globally.
Different languages have different paragraph thresholds; signal totals are
not comparable quality measurements. A short paragraph may still be wrong,
and a long paragraph may be appropriate.

An AI editor and a separate AI skeptic provide useful checks but share model
limitations. Independent human language review, source-fact review, learner
observations, and release decisions retain their existing requirements.
