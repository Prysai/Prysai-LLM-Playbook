# Grok Bot: from AI chat to an auditable ongoing workflow

> **Content status:** `candidate`
> **Fact status:** `stale` for the historical API-absence search; refreshed product facts are labeled per row
> **Last reviewed:** `2026-12-11`
> **Next review:** `2026-12-18`
> **Owner:** `research-maintainer`

## Identity and editorial intent

- `content_id`: `grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02`
- `title`: Grok Bot: from AI chat to an auditable ongoing workflow
- `canonical_path`: `docs/research/grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02.md`
- `kind`: `field-note`
- `content_status`: `candidate`
- `admission_profile`: `timely-source-first`
- `owner`: `research-maintainer`
- `audience`: learners deciding whether a low-risk ongoing AI workflow is appropriate
- `reader_question`: what should a learner check before treating Grok Bot as an ongoing work partner?
- `why_now`: Grok Bot has changing documented surfaces and controls.
- `scope_in`: the official Grok Bot surfaces and controls documented in the dated sources below, rechecked on 2026-12-11 where indicated, plus the separately labeled user-provided demand signal accessed on 2026-09-02.
- `scope_out`: account, plan, regional, and device entitlement; runtime reliability; learning outcomes; and production use.
- `related_stable_route`: `book/routes/llm-foundation-core-v1-EN.md`

## The practical question

What should a learner check before treating Grok Bot as an ongoing work
partner rather than as another one-off chat window?

The short answer is: identify the work surface, the data and action boundary,
the evidence that will remain, and the point at which a person must decide.
Grok Bot launched in beta and is documented with persistent
cloud computers, named Bots, connectors, Skills, routines, collaboration, and
action approvals. Those capabilities make a longer workflow possible. They do
not by themselves prove availability for a particular account, reliable
completion, complete auditing, or a successful outcome.

## Why this is timely

The supplied reader material reports interest in moving from one-off chat
toward delegated, multi-step work that can continue, use tools, and return for
judgment. This is a single-user demand signal, not evidence of a general
population shift or measured adoption. This note responds to the question
without reproducing the supplied person's name, private context, screenshots,
paths, transcript, or efficiency claims.

The timing also matters because the official documentation is time-sensitive
and may change during a rollout; this snapshot should be rechecked
against each recorded access date. The launch announcement describes a beta release on 2026-08-11; it does not
establish today's release stage. Current help pages document its platforms
and controls within the dated scopes below.

## The smallest useful concept

An AI chat is usually evaluated at the response boundary. An ongoing Bot
workflow has more boundaries:

1. **Work surface:** the shared cloud computer, browser, terminal, local
   execution option, or a connected service.
2. **Context:** files, browser sessions, credentials, connector permissions,
   Bot memory, and messages passed between Bots.
3. **Action:** a proposed read, write, message, publication, purchase, delete,
   permission change, or production change.
4. **Evidence:** the source, diff, file, log, approval decision, or failure
   record that lets a person inspect what happened.

The product documentation supports parts of this model. The project adds the
evidence checkpoint as a teaching rule. It is a Prysai inference, not a claim
that Grok Bot supplies a complete audit trail for every side effect.

## The decision a reader can make now

Use Grok Bot for a low-risk, inspectable workflow only when the first pass can
stay within a reversible boundary. Before adding a connector, local execution,
or a routine, write down:

- the one result you want;
- whether the work belongs on the shared cloud computer or the local computer;
- the minimum input and permissions needed;
- the evidence you expect to inspect;
- the action that must pause for human approval; and
- the condition that makes the task stop rather than retry.

This is a routing decision, not a recommendation to purchase, install, log in,
connect an account, expose an MCP server, or delegate a real external action.

## Start with one job, not a full team

Do not copy a company org chart on day one. Start with one Bot and one
repeatable result. Add another Bot only when a genuinely separate goal,
source/tool set, working style, approval boundary, or recurring schedule gives
the handoff a real reason to exist. This keeps the first workflow small enough
to inspect and gives collaboration a testable purpose.

## Safe reader action and limits

- `low_risk_action_or_observation`: map one non-sensitive, reversible read-and-draft task before enabling writes or external effects.
- `approval_or_external_effect_boundary`: no connector write, message, publication, purchase, deletion, permission change, or production change without a human decision.
- `failure_or_contradiction_case`: stop when the surface, permission scope, source, or product documentation is missing or contradictory.
- `not_run_or_not_observed`: no Grok Bot task, connector, routine, handoff, local command, or account entitlement was run or independently observed for this project.
- `claims_forbidden`: do not claim availability, reliability, security, complete auditability, productivity, ROI, learning, transfer, or production readiness.
- `next_smallest_check`: compare one low-risk task's declared surface, input, evidence, and stop condition with the account-specific help page before any trial.

Do not start by asking a Bot to publish, send, buy, delete, change permissions,
or modify production data. Instead, take one existing low-risk task and map it
on paper or in a local note:

```text
Goal: summarize one supplied, non-sensitive document into three review points.
Surface: cloud computer or local computer, explicitly named.
Input: one file I am allowed to share.
Allowed action: read and draft only.
Evidence: source file, draft output, and a human check against the source.
Approval boundary: no connector write, message, publication, or deletion.
Stop condition: missing source, unexpected permission request, or unsupported claim.
```

For this exercise, take over the computer for login challenges, 2FA, CAPTCHAs,
identity checks, or payment details. This is the exercise boundary: current
product documentation also permits some saved-card actions without a new
approval each time, so do not rely on a universal built-in payment pause.
Do not paste a password or one-time code into ordinary chat. If the task cannot
produce the stated evidence without expanding authority, record `blocked` and
stop.

## What the evidence supports

This table deliberately separates official facts, a reported experience, a
project inference, and observations that were not available to this review.
The evidence class and limitation columns are part of the claim, not optional
metadata; a row is only as strong as the evidence class and scope it declares.

| Claim | Evidence class | Source URL and owner | Accessed | Applies to | Limitation | Fact status | Next review |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Grok Bot launched in beta on 2026-08-11. | `official_fact` | xAI/SpaceXAI, [Introducing Grok Bot](https://grok.com/news/introducing-grok-bot) | 2026-12-11 | The launch announcement and its stated eligible plans. | The announcement establishes launch-time beta status, not today's release stage, plans, SLA, or account availability. | `current` | 2027-01-11 |
| A supplied reader account describes interest in a longer-running AI work pattern rather than a one-off chat. | `reported_experience` | User-provided material; private and not published or linked. | 2026-09-02 | A demand signal for deciding whether this topic merits a bounded field note. | It is not independently verified product evidence, a representative user study, or a performance result; personal details and claims are not reproduced. | `unverified` | 2026-12-18 |
| Grok Bot is distinct from the ordinary Grok website and mobile Grok apps. | `official_fact` | xAI/SpaceXAI, [Grok FAQ](https://docs.grok.com/grok/faq) | 2026-12-11 | Product identity and documented surface boundaries. | It does not describe every account, region, or rollout condition. | `current` | 2027-01-11 |
| Bots use a persistent cloud computer with a browser, filesystem, and terminal; own Bots share a user-account computer. | `official_fact` | xAI/SpaceXAI, [computer and apps](https://docs.grok.com/grok-bot/computer-and-apps) and [security](https://docs.grok.com/grok-bot/approvals-security-and-privacy) | 2026-12-11 | The documented cloud Bot environment. | Files, browser sessions, and CLI credentials are shared across the roster; deleting a Bot does not remove them. A Bot name is not a security isolation boundary. | `current` | 2027-01-11 |
| Browser/computer use and command-line work are documented, while local computer execution is a separate configurable capability. | `official_fact` | xAI/SpaceXAI, [Use the computer and apps](https://docs.grok.com/grok-bot/computer-and-apps) | 2026-12-11 | Cloud computer use and the documented desktop settings. | A visible setting does not prove that a given account has access or that a command ran successfully. | `current` | 2027-01-11 |
| Connectors, including custom MCP connections, can provide access to external tools and data. | `official_fact` | xAI/SpaceXAI, [Connectors](https://docs.grok.com/grok/connectors) and [custom MCP tunneling](https://docs.grok.com/grok/connectors/custom-mcp-tunneling) | 2026-12-11 | Documented connector types and their permission/network prerequisites. | Connector lists, scopes, administrator controls, OAuth permissions, and rollout status can change; a local MCP server needs a public tunnel for this surface. | `current` | 2027-01-11 |
| Skills store reusable task instructions; routines can run a Bot on a schedule and, in the documented examples, after an email arrives. | `official_fact` | xAI/SpaceXAI, [Skills and routines](https://docs.grok.com/grok-bot/skills-routines-and-automations) and [routine triggers](https://docs.grok.com/grok-bot/routine-triggers) | 2026-12-11 | The documented Bot workflow UI. | Trigger conditions, account permissions, limits, and delays apply; no routine was created or run here. A Skill UI does not establish a public package format. | `current` | 2027-01-11 |
| Bots can exchange messages asynchronously and collaborate in groups; the routine-trigger page documents routine limits. | `official_fact` | xAI/SpaceXAI, [message and collaborate](https://docs.grok.com/grok-bot/chat-and-collaboration) and [routine triggers](https://docs.grok.com/grok-bot/routine-triggers) | 2026-12-11 | Current documented account and collaboration rules. | Bot-count and group-count limits were not re-established. Collaboration does not prove arbitrary topology, ordering, retries, or reliability. | `current` | 2027-01-11 |
| Matching Ask first rules pause for the user; Auto Review evaluates actions and lets most proceed automatically. | `official_fact` | xAI/SpaceXAI, [Approvals, security, and privacy](https://docs.grok.com/grok-bot/approvals-security-and-privacy) | 2026-12-11 | Documented action-level controls. | Saved Vault cards can be filled without separate approval each time, and card details may be visible to the model in Bot-app chats. Set explicit exercise boundaries; product approval is not complete auditing or rollback. | `current` | 2027-01-11 |
| The mobile page lists iOS 18+, Android 9+, and iPadOS 18+; mobile clients use the same hosted Bots and computer. | `official_fact` | xAI/SpaceXAI, [Grok Bot mobile](https://docs.grok.com/grok-bot/mobile) | 2026-12-11 | The documented mobile requirements. | Computer update and recovery remain desktop-only. Listed requirements do not establish app-store, account, or regional availability. | `current` | 2027-01-11 |
| A 2026-12-11 unauthenticated GET to x.ai/bot redirected to grok.com/product/bot and returned HTTP 200 with readable content. | `not_observed` | xAI/SpaceXAI, [Grok Bot product page](https://grok.com/product/bot) | 2026-12-11 | One unauthenticated request from the review environment. | The 2026-09-08 request returned 403; that is a historical observation. Neither response proves entitlement, device compatibility, or runtime success. | `current` | 2027-01-11 |
| Requiring an explicit work surface, action boundary, evidence check, human decision, stop condition, and a reason for each added Bot is the teaching rule this note derives from the product facts. | `project_inference` | Prysai Lab, this original note, grounded in the official sources in this table. | 2026-09-08 | A low-risk, inspectable first observation for Playbook readers. | It is not a Grok Bot feature claim, product recommendation, or proof of a complete audit trail. | `candidate` | 2026-12-18 |
| In the historical 2026-09-08 search, a public Grok Bot API/SDK, complete approval-audit API, offline model runtime, and universal multi-Bot execution contract were not found. | `not_observed` | xAI/SpaceXAI, [Grok Bot overview](https://docs.grok.com/grok-bot/overview), [approvals documentation](https://docs.grok.com/grok-bot/approvals-security-and-privacy), and the official URLs in this table. | 2026-09-08 | This bounded documentation search. | Historical 2026-09-08 search only; no comprehensive API/SDK inventory was performed in December. This row must not be used as a current absence claim. | `stale` | 2026-12-18 |

The [December source recheck](platform-source-recheck-2026-12-11.md) records
which subclaims were supported, changed, or left unrechecked. Source-access
dates for the private report, original inference, and old API search are
retained. Their December 18 maintenance date schedules disposition; it does
not certify new evidence. The original review deadline was October 8.

## What this note does not prove

- It does not prove that Grok Bot is available to the reader's plan, country,
  account, device, or organization.
- It does not prove that any Bot, connector, routine, handoff, or local command
  was run for this project. The project status remains `candidate / not_run`.
- It does not prove reliability, security, complete auditability, productivity,
  return on investment, learning, retention, or transfer.
- It does not turn the supplied friend report into a case study or a general
  user result.
- It does not treat a cloud computer, a local-execution setting, a connector,
  or a visible button as permission to perform an external action.

## Failure and contradiction cases

**Cloud versus local.** A Bot's persistent cloud computer is not the same as
the learner's laptop. A local execution option is a separate permission and
must be named before a command is treated as local.

**Read versus write.** A connector that can read a service does not necessarily
have write, send, delete, or event-trigger permissions. Check the connector's
scope and the account or administrator boundary for the specific action.

**Approval versus audit.** A prompt for approval is evidence that an approval
decision was requested. It is not proof that every side effect was reviewed or
that the final external state matches the proposal.

**Mobile availability.** The official mobile help page now lists iOS 18+,
Android 9+, and iPadOS 18+. The product page returned readable content after a
redirect on December 11; the September 403 is retained as history. Neither the
requirements nor a successful page request proves download eligibility for
every account or region. Computer update and recovery still require desktop.

**Many Bots versus a guaranteed system.** Named Bots and asynchronous handoffs
support a collaboration pattern. They do not establish arbitrary topology,
completion ordering, retry guarantees, resource isolation, or an API contract.

## Source and authorship boundary

- `source_type`: first-party official product pages and help documentation,
  plus a user-provided demand signal.
- `source_record`: the authoritative URLs and evidence classes in the
  "What the evidence supports" table in this note.
- `source_license_or_usage_boundary`: official pages are linked as external
  reference sources. This note is an original Prysai rewrite; it copies no
  screenshots, transcript, private report, source wording, code, logo, or
  external asset. No new bundled asset is added.
- `adaptation_decision`: original rewrite / reference-only sources.
- `personal_data_removed`: yes.
- `private_material_removed`: yes.
- `long_quotation_or_asset_reused`: no.
- `asset_register_entry`: no new bundled asset; the external sources remain
  reference-only under `docs/sources/asset-register.md`.

## Reader projection and maintenance

- `locale_matrix_entry`: `grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02` in `docs/governance/locale-matrix.yaml`.
- `source_locale`: `EN`.
- `translation_policy`: `source-first`.
- `translation_state`: EN source; ZH, ES, JA, KO, DE, ZH-TW, and FR are
  `not-started`. Structural route records do not mean translation review.
- `overview_target`: `site/index.html#field-research`.
- `generated_outputs`: `site/locale-manifest.js`, `site/search-index.js`.
- `entry_design`: one low-interference link in the existing research area;
  the Foundation route and existing page hierarchy remain primary.
- `rollback_projection`: remove this matrix record and its one Reader link,
  then regenerate both generated outputs; retain this dated note for audit
  history if it remains useful.
- `review_trigger`: official source change, product rollout, user report,
  source dispute, or review date due.
- `stale_action`: narrow the wording, label the claim stale or disputed, or
  remove the Reader projection while retaining the dated record.
- `reviewer_role`: `research-maintainer`.
- `validation_commands`: `scripts/validate_timely_content.py`,
  `scripts/validate_timely_content.py --as-of 2026-09-08`,
  `scripts/test_validate_timely_content.py`,
  `scripts/validate_update_registry.py`,
  `scripts/validate_project.py`, `scripts/check_local_links.py`,
  `scripts/build_site_locale_manifest.py --check`,
  `scripts/build_site_search_index.py --check`, and the affected browser
  review.
- `runtime_or_browser_evidence`: not run for Grok Bot; only the existing local
  site projection is in scope for this change.
- `release_commit`: to be recorded after review and merge.
- `rollback_target`: `c85cfbe4` before this Reader projection.
- `unverified_boundary`: account entitlement, regional availability, runtime
  behavior, source freshness beyond each recorded access date, complete audit coverage, API/SDK
  availability, reliability, security, ROI, learning outcomes, and production
  readiness remain unverified.
