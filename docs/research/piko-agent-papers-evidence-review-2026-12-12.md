# Piko agent papers: evidence review and teaching uses

**Accessed:** 2026-12-12 (UTC). **Owner:** research-track-maintainer.
**Next review:** 2027-01-12, or when a cited paper version or evidence package changes.
**Status:** original, AI-assisted source review; no benchmark replication performed.

## Question and source boundary

Which ideas in three recent reports by Ruiming Zhao can improve the
Playbook's teaching about context, recovery, research, and evaluation without
turning a product's research page into an endorsement?

The inspected sources are the reports' complete English web Markdown,
their Zenodo deposit metadata, and the research index. They support attribution
and inspection of the authors' methods and results. They do not establish
independent replication, peer-review acceptance, or the present behavior of a
reader's installation. No benchmark script or proprietary system was executed
for this review. A published result is described below as a result **reported
by the paper**, not as a measurement performed by the Playbook.

| Source | Inspected edition | Persistent reference | Source locations used |
| --- | --- | --- | --- |
| [PESA: Personal Ecosystem Super Agent](https://piko.prysai.com/research/pesa) | PIKO-RESEARCH-2026-01, v1.5, updated 2026-12-01; first published 2026-11-15 | [10.5281/zenodo.24722272](https://doi.org/10.5281/zenodo.24722272) | Sections 4.3–4.4, 5.2, 10.2–10.3, 11.2–11.3, 12.1; Tables 13, 15, 16 |
| [Can a Personal Agent Actually Forget?](https://piko.prysai.com/research/memory-forgetting) | PIKO-RESEARCH-2026-02, v1.1, updated 2026-12-01; first published 2026-11-29 | [10.5281/zenodo.24722296](https://doi.org/10.5281/zenodo.24722296) | Sections 3.3, 4.2–4.3, 7.2, 9.1–9.5, 11; Tables 2, 6, 7, 10, 11 |
| [Delegation Without Approval](https://piko.prysai.com/research/delegation-without-approval) | PIKO-RESEARCH-2026-03, v1.0, 2026-12-01 | [10.5281/zenodo.24729210](https://doi.org/10.5281/zenodo.24729210) | Sections 3.3, 4, 7.1–7.4, 8–9; Tables 4–8; Appendices A–B |

Metadata was checked through the primary deposit APIs for
[PESA](https://zenodo.org/api/records/24722272),
[MFPM](https://zenodo.org/api/records/24722296), and
[RFD](https://zenodo.org/api/records/24729210). All three records classify
these editions as **Preprint**. Their creators are recorded as Zhao, Ruiming,
ORCID `0009-0007-8335-5067`, affiliated with Prysai Lab. A DOI is a persistent
identifier; it does not itself establish peer review or independent validation.
No such independent evidence was inspected in this review.

The PESA web Markdown matches the deposited `pesa.en.md` file metadata:
156,430 bytes and MD5 `1ccdfcebd826ec96e704d8c60368f2a1`. The other two
deposits list multilingual PDFs and `data.zip`, but no Markdown file. Their
web Markdown was read; equivalence with every deposited PDF was not
established here. RFD's deposit language field is `cmn` even though the
package includes English and Chinese PDFs; the record should not be described
as an English-only deposit. Its web Markdown expands the shorter deposited
title with a descriptive subtitle, while retaining the same report ID,
version, and DOI.

## Authorship, competing interests, and reuse

The papers' declarations identify the author as founder of Prysai Lab, which
develops the evaluated Piko system. The Playbook is also maintained by Prysai
Lab. This relationship should remain visible beside the case study. Three
reports from this research line are not three independent confirmations of
the same product claim.

The inspected Zenodo records specify CC BY 4.0; the reports also declare
that license for their text and identified original research artifacts.
This record is an original synthesis with attribution and changed emphasis;
it does not copy abstracts, figures, or benchmark implementations. Third-party
works cited by the papers keep their own terms. Proprietary Piko client and
server code should not be treated as open merely because the paper is open;
the RFD declaration distinguishes that code from Apache-2.0 `piko-crm-mcp`.

## PESA: distinguish observed traffic, analytical accounting, and replay

The useful systems idea is to keep active context bounded while preserving
exact constraints and pointers to inspectable evidence. Section 5.2 defines
a six-part handoff containing task constraints, facts and failed approaches,
step receipts, completion conditions, the next action, and archive references.
This can inform an original context exercise without adopting the product's
interface or recommending an installation.

Three evidence classes must remain separate:

| Reported result | What generated it | What it can and cannot support |
| --- | --- | --- |
| Mean human steps fall from 3.75 to 1.25; manual transfers from 2.75 to zero | Section 10.2, Table 13: explicit step accounting across four selected workflows | An auditable analytical comparison under the listed task and unit-weight assumptions; not a measured 66.7% productivity improvement in a user study |
| 13,965 inference calls over 46.2 days; 12 active beta accounts; latency p50 1.13s at at most 8K input versus 2.28s above 64K on 12,997 calls using one primary model | Section 11.2, Table 15: author-reported observational beta telemetry | Evidence of the reported cohort's traffic and latency association; fixing the model does not randomize task difficulty, input length, or network conditions |
| Joint 24K/18K policy: net input 405.72M to 147.32M tokens, estimated mean latency 1.753s to 1.350s, modeled serving-cost multiplier 10.30 | Section 11.2.1, Table 16: deterministic offline replay of 3,430 runs and 13,876 step calls | A replay/projection under explicit reconstruction, compaction, cache, and cost assumptions; not an observed live rollout with unchanged task accuracy |

The replay accounts for compaction calls, including an 800-token recap
output, and resets working state to a prefix plus 2,000 tokens. It also
reconstructs missing increments using a fallback when the existing context
ceiling caused an earlier drop. The latency curve is interpolated from
observed calls; the serving-cost multiplier is derived from a model and
reported sensitivity range. Neither should be rewritten as a measured API
invoice reduction for a new deployment (Section 11.2.1).

Table 16 provides a useful failure case: compaction alone at 16K/12K
thrashes in 1,047 of 3,430 runs because the reset prefix exceeds the threshold.
This supports teaching a budget test, rather than a rule to summarize more
aggressively. Section 12.1 explicitly says replay does not measure the
closed-loop accuracy loss or retries that could follow a dropped constraint;
task-completion A/B evaluation is still required. It also identifies the small,
power-user/internal beta cohort, attention-step weighting, model sensitivity,
OS constraints, and honest-cloud-coordinator assumption.

Section 10.3 proposes PESA-Bench. Its specification must not be mistaken for
a completed benchmark campaign. Likewise, the source-file and test inventory
in Section 11 is implementation context, not a comparative quality score.
The report's L0–L4 architectural capability taxonomy is separate from the
Playbook's learner levels.

## MFPM: deletion is a lifecycle property with an availability cost

The transferable question is whether a deleted fact can re-enter a system
through a delayed extraction, another device, a stale index, a legacy client,
or a damaged control ledger. Section 3.3, Table 2 names six concrete vectors;
Sections 4.2–4.3 make the claimed safety conditional on client and server
invariants. That is a stronger teaching unit than a generic instruction to
"clear memory."

**Keep the denominators:** ForgetBench uses five specified engines, six
vectors, and 1,000 episodes per engine/vector cell: 30,000 engine runs in
total (Section 9.1). The reported zero-resurrection result is **0/6,000 for
the Piko protocol**, not 0/30,000 for the whole suite (Table 6). The baseline
engines instantiate selected architectures; their names do not establish
failure rates for every commercial vector store or memory product.

The 60-fact bilingual corpus and seeded schedules are curated mechanistic
tests. Repeating a deterministic structural case is useful for regression
coverage, but the resulting percentages are not estimates from 30,000
independent people or naturally sampled conversations. Table 6 explains why
several rates arise directly from the chosen subcase proportions and arrival
orders.

Suite U1 makes the cost visible: 500/500 unrelated preference syncs succeed,
while 500/500 innocent offline edits to the memory document pause until a
one-round-trip barrier pull. The safety result therefore includes rejecting
otherwise benign work; it is not a claim of free safety or unrestricted
offline availability (Sections 9.1–9.2, Table 6).

The retrieval study has different denominators again. Section 9.3 uses
80 EN/ZH queries divided into four groups of 20. Its 85% active Recall@5
combines the 60 active/updated/paraphrase queries. Deleted-secret leakage is
measured on the separate 20 deletion probes: the ungated pipeline returns
17/20 deleted facts, while the gated hybrid prototype returns 0/20
(Table 7). These are benchmark results for the tested pipelines, not the
probability that any personal agent leaks any secret. The hybrid retrieval
and F4 signed-state/epoch-compaction mechanisms are evaluated prototypes;
Section 11 distinguishes them from deployed F3 behavior.

The most useful limitations are explicit in Section 11:

- New user messages can restate a deleted preference in unseen wording;
  hash-based controls do not identify arbitrary semantic equivalence.
- F3 assumes an honest sync server; F4 prototype results do not establish
  deployment to customer accounts or solve every key-recovery case.
- The tested corpus is EN/ZH and latency was measured on one Apple Silicon
  Mac. Other languages, devices, and network conditions need their own checks.
- Removing an authoritative record does not automatically erase already
  derived summaries, pending tool plans, or persistent KV caches. The report
  also distinguishes external-memory deletion from model-weight unlearning
  (Section 2.2).

The teaching claim should therefore be about a named deletion path, replica,
and retrieval boundary. It should not say "the AI has forgotten forever."
The F0–F4 ladder is the paper's own classification, not a certification
standard granted by this review.

## RFD: reversible operations require prior authority and enforced containment

The report is useful for comparing three classes of side effect: an internal
state change that can be restored, an outbound action that can only be
cancelled before dispatch, and an irreversible commitment. Sections 3.3 and
4.2 require enforced scope, a journal, delayed dispatch, exception handling,
revision-bound revocation, and no blind retry after uncertain delivery.

The main comparison uses a deterministic, constructed stream of 1,000
candidate actions over 25 nominal workdays, with 40 actions/day and a
deliberate 24% hazard rate. The reviewer-fatigue curves and scrutiny parameters
come from a model informed by prior literature; they are not newly observed
behavior from 25 days of participants (Sections 7.1 and 9). Real SQLite and
outbox operations do not make the human-response assumptions an observed
field trial.

Under those conditions, Tables 4–5 report 131 unrecovered failures per 1,000
actions for the moderate habituation comparison, versus 16 for full RFD with
no live glance and 12 with a 25% live-glance setting. The corresponding
daily oversight figures, 6.40 and 2.54 minutes for moderate confirmation and
zero-glance RFD, belong to this modeled workload and time accounting.
The remaining 16 failures are tone-only external replies that pass the
factual checks and leave the hold window uncancelled. The result is not
zero harm.

Section 7.4 adds an important counterexample: at a 180-second hold with no
daily digest compliance, the tested setting reaches 85 unrecovered failures
per 1,000 actions. Its base live-glance setting is 20%, so the reported 13
at full digest compliance is not the same condition as Table 4's 16 or 12.
Do not compare those cells without their conditions.

The live production-code probes in Section 7.2, Table 6 and the local SQLite
microbenchmarks in Section 7.3, Table 7 are a separate evidence class. They
exercise particular parsers, revocation paths, journals, and tests on named
code, including temporary databases. They do not measure all user behavior
or prove end-to-end safety on a live external messaging service. Table 8
and Appendix A explicitly separate shipped mechanisms from the proposed
open-source Full-Delegation extension.

**Permission boundary for the Playbook:** the title does not grant an Agent
authority to skip approval. Appendix B describes an explicit opt-in grant;
the default remains confirmation. An outbox hold is cancellability before
send, not recall after send. Hard deletes, money movement, secrets, legal
commitments, and public distribution keep their applicable authorization and
review rules. This project cannot infer authority from reversibility, a
benchmark, or a product's available permission mode. Section 9 also notes
that undo must preserve later human edits through conflict-aware restoration.

## Integration decisions for the existing curriculum

The following are editorial uses proposed by this review, not new empirical
findings or additional curriculum identities.

| Existing teaching home | Useful integration | Learner artifact and failure test |
| --- | --- | --- |
| [Chapter 4: context, permissions, and Agent behavior](../../book/chapters/04-context-permissions-and-agent-EN.md) | A compact, source-linked handoff with exact constraints, status, next action, and evidence references; stale-memory provenance and revocation | Use fictional input. Remove one constraint during handoff and show why the resumed action must stop or retrieve its source |
| [Chapter 9: verification and recovery](../../book/chapters/09-verification-and-recovery-EN.md) | Distinguish restoring local state, cancelling an undispatched action, and an already external side effect; check deletion across replicas and derived state | Classify a disposable-file edit, held draft, and already sent message; reject an "undo" claim that only restores a local copy |
| [Chapter 15: research](../../book/chapters/15-research-track-EN.md) | A worked claim-to-evidence case using all three reports with the affiliation disclosure and strongest counterexample beside each headline | Record version, section/table, denominator, method, assumptions, and an admissible conclusion. Correct "peer-reviewed," "live savings," or "0/30,000" overclaims |
| [Chapter 19: evaluating models and workflows](../../book/chapters/19-evaluate-models-and-workflows-EN.md) | Separate observational telemetry, replay, conformance tests, and modeled human response; retain safety, availability, task success, cost, and attention as different outcomes | Compare matched conditions and show the trade-off when digest review or offline availability changes; do not rank a model by source-file count or passing tests |
| [Chapter 21: team governance](../../book/chapters/21-team-capability-system-EN.md) | A delegated-operation contract with explicit owner grant, target, expiry, caps, revocation, independent verification, and conflict-aware undo | Review a fictional delegation request; missing authority, ambiguous target, or uncertain delivery yields blocked/pending, not a permission expansion |

Keep the substantial research case in Chapter 15 and use short applications
or cross-links elsewhere. This avoids repeating the same paper summary as
padding. No installation, signup, promotional testimonial, or product adoption
recommendation is needed for any of these exercises. The underlying concepts
can be practiced with text and fictional local state.

## What remains unverified

This review did not execute the archived reproduction packages, inspect all
proprietary source modules, reproduce a Swift or server benchmark, recruit
participants, or establish the current deployed Piko version. Recomputing a
published numeric snapshot would verify that arithmetic or replay artifact
under its assumptions; it would still be distinct from an independent
end-to-end field experiment. No learner outcome, universal safety guarantee,
translation quality, or maturity promotion follows from adding these sources
to the Playbook.
