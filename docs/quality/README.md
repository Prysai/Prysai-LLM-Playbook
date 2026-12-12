# Quality and review records

This directory contains the standards and review records used to decide what
the project can honestly claim.

## Start here

- [Skill quality standard](skill-quality-standard.md)
- [December documentation maintenance audit](maintenance-content-audit-2026-12-11.md) — scoped source corrections, overdue-review inventory, and remaining evidence boundaries
- [December publication recovery](publication-sync-recovery-2026-12-11.md) — separate Docs/Pages repairs, current-main artifact checks, and automatic publication policy
- [Evaluation framework](evaluation-framework.md)
- [Current-state review](current-state-review-2026-08-09.md)
- [September public baseline and maintenance review](public-baseline-and-maintenance-review-2026-09-10.md) — historical public `main` evidence and remaining blockers at that date
- [Public baseline and maintenance review](public-baseline-and-maintenance-review-2026-09-09.md) — public `main`, local/worktree boundary, named checks, artifact evidence, and separate host observations
- [Current adversarial and visual review](adversarial-current-state-and-visual-review-2026-08-15.md) — a current worst-case review of learner evidence, model-evaluation evidence, release operations, scope boundaries, mobile rendering, direct-link behavior, and one candidate search-discovery gap
- [Model-output integrity adversarial addendum](adversarial-model-output-integrity-addendum-2026-08-15.md) — updates the model-evidence finding after the v1 capture defect, preserves the no-new-Skill decision, and separates real output collection from an eligible comparative study
- [Static-site security review](static-site-security-review-2026-08-15.md) — an evidence-bounded JavaScript and workflow review; no critical or high client-side finding was confirmed locally, while host HTTP-header/framing and Ruleset enforcement remain explicit medium release risks
- [Public-site review](review-public-site-browser-2026-08-10.md)
- [Current First Win pilot protocol](first-win-pilot-protocol-v2.md)
- [First Win blank results template](first-win-pilot-blank-results-v1.md) — public field shape only; no participant data or result
- [LLM Foundation Core learner observation protocol](core-course-pilot-v1.md) — five-unit, fixed-revision observation design; no recruitment or participant result
- [LLM Foundation Core pilot run sheet](core-course-pilot-run-sheet-v1.md) — moderator sequence, freeze fields, help/stopping records, scoring handoff, and deletion boundary; no participant data or result
- [LLM Foundation Core blank results](core-course-pilot-blank-results-v1.md) — public aggregate field shape only; no participant data or result
- [Newcomer entry observation protocol](newcomer-entry-observation-protocol-v1.md)
- [Five repeated local verification runs](verification-stability-2026-08-15.md) — engineering stability only, not a learner or model result
- [Shift Handoff pilot protocol](shift-handoff-pilot-protocol-v1.md) — a candidate process study with frozen prompt packets, a manifest-bound analyzer, and an explicit non-claim boundary
- [Shift Handoff captured-output record](shift-handoff-pilot-capture-2026-08-15.md) — 18 fictional-prompt responses collected on one anonymous web surface; raw outputs and web timing are retained, while independent human scoring remains pending and the v1 input-byte defect prevents comparative analysis
- [Shift Handoff input-integrity review](../../evals/results/shift-handoff-pilot-chatgpt-anonymous-2026-08-15/input-integrity-review.md) — records the v1 Windows newline mismatch and the v2 corrective boundary
- [Shift Handoff blind-score packet](shift-handoff-blind-score-packet-v1.md) — a local two-reviewer handoff that hides condition metadata where practical and keeps the condition key sealed until both score sheets return
- [Shift Handoff candidate fixture](../../evals/candidates/shift-handoff-v1/README.md)
- [Commit-bound First Win pilot-kit contract](../governance/first-win-pilot-kit.yaml)
- [Public beta feedback contract](public-beta-feedback-contract-v1.md)
- [Community evidence contribution protocol](community-evidence-contribution-protocol-v1.md) — a two-route intake that fast-tracks fictional test material but keeps real learner/model evidence out of public PRs until an authorized study and independent review exist
- [Fast fictional test-material review](../governance/fast-material-review.md) — contributor scaffold plus a short human review sequence; passing static CI remains neither a merge bot nor a learning/model result
- [Context Packet Builder proposal fixture](../../evals/candidates/context-packet-builder-v1/README.md)
- [Superseded first-task pilot protocol](first-task-pilot-protocol-v1.md)
- [Red-team release and learning audit](red-team-release-and-learning-audit-2026-08-13.md)
- [Lab navigation and locale integrity review](review-lab-navigation-and-locale-integrity-2026-08-13.md)
- [Reader teaching-card placement review](review-reader-teaching-card-placement-2026-08-13.md)
- [Current teaching-board visual audit addendum](visual-asset-audit-addendum-2026-08-14.md)
- [Foundation route visual check](foundation-route-visual-check-2026-08-19.md) — local desktop and mobile checks for the new five-step teaching map and supporting cards; visual evidence does not establish learner outcomes or release readiness
- [Homepage Reader entry integrity](homepage-reader-entry-integrity-2026-08-19.md) — registered Markdown links enter through the Reader while governance and unindexed source files remain explicit source routes
- [Lab 008 deterministic reference review](lab-008-reference-run-review-2026-08-13.md)
- [Universal Seam Fixture](../../examples/universal-seam-v1/README.md)
- [Project map](../project-map-EN.md)
- [Content integrity standard](content-integrity-standard.md)
- [Current quality register](quality-register.md)

## Status boundary

`draft`, `candidate`, `verified`, and `production-ready` are evidence states,
not visual labels. A passing structural checker can establish consistency of
files and metadata; it cannot establish runtime behavior, translation quality,
reader comprehension, or customer impact. Review records must say what was
checked and what remains outside scope.

The minimum release gate also includes
`python scripts/validate_content_completeness.py`. It checks stable content
identity, canonical English paths, chapter order, reader entries, and
generated site outputs. A passing result does not prove a lab was run, a
translation was reviewed, or a public deployment is reachable.

New curriculum units also pass the machine-readable
[gold-content admission contract](../governance/gold-content-admission.yaml).
The contract rejects padding and unsupported maturity before a unit enters the
main curriculum. Its score is not a learner score: admission does not prove the
exercise ran, the advice transfers, or a reader mastered the capability.

The [quality register](quality-register.md) is generated from the
[machine-readable register](../governance/quality-register.yaml). Historical
review reports remain useful evidence, but they do not close an item without a
recorded status, evidence path, and resolution scope. Active P0/P1 items block
`verified`; any active item blocks `production-ready`.

The commit-bound release packet is generated only during a run, using
[`release-evidence.yaml`](../governance/release-evidence.yaml) as its stable
contract. It records the exact candidate SHA, named gate dimensions, logs,
current blockers, source freshness, rollback boundary, and blind spots. It is
uploaded as a workflow artifact rather than committed as a self-stale report.

Authoritative fact URLs have a separate weekly, report-only audit governed by
[`external-url-audit.yaml`](../governance/external-url-audit.yaml). It maps
network observations back to claim IDs and categorizes failures. HTTP success
does not refresh claim semantics or close Q-007; the staged rollout must first
accumulate evidence about false positives and retry behavior.

- [Plain-language audit and eight-language route review](plain-language-audit-2026-12-12.md) — Reader-wide heuristic triage and one route reviewed across eight languages; AI-assisted candidates with human language review pending.
