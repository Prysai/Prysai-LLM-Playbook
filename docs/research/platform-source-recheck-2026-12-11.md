# Platform maintenance source recheck — 2026-12-11

**Status:** `candidate / source-checked / not_run`

**Access date:** 2026-12-11 (America/Chicago)

**Owner:** facts-maintainer

**Next review:** 2027-01-11, or earlier when a linked product instruction changes

**Scope:** official documentation, first-party repository text, and published
package metadata for Grok Bot, Grok Build, Claude Code, Gemini CLI, and DeepSeek
Harness. This is a scoped maintenance receipt for the September platform guide,
not a complete platform audit.

## Corrections supported by the sources

1. **Grok Bot account prerequisites changed.** The current getting-started and
   privacy pages describe Grok Build authentication and account data settings,
   eligible subscriptions or account links, and required cloud data storage.
   They say Legacy Privacy Mode is unsupported. The getting-started page asks
   affected users to switch to Privacy Mode, with a team administrator making
   the team setting change. They no longer support the guide's instruction to
   select a **Cursor** data setting. Remove that product-specific instruction;
   direct readers to the current Grok account flow before changing a privacy
   setting. Sources: G1 and G3.
2. **The published DeepSeek Harness package now declares a Node requirement.**
   The registry's `latest` endpoint returned `0.2.2-rc.5`. Its exact-version
   record declares `engines.node: >=24.9.0`, `bin.dsh: lib/bin.js`, and
   `license: MIT`. The September observation of `0.1.2-rc.1` without an engines
   field remains historical. An unpinned `npx` entry must check the selected
   release's published metadata; the README's instruction to install Node.js
   does not establish that any Node.js version is sufficient. Sources: D1–D3.
3. **Use the current Grok documentation destination.** The requested
   `docs.x.ai/grok-bot/get-started` and approvals URLs redirected successfully
   to `docs.grok.com/grok-bot/...`. A working redirect is not a broken-link
   finding. Prefer the observed destination in newly revised material. Sources:
   G1 and G3.

The affected September-guide locations at baseline `e0597d36` are
`book/routes/platform-adapter-guide-EN.md:687` (account/storage prerequisites),
`:694` and `:710` (Grok documentation links), and `:986` and `:1013`
(published DeepSeek version and Node requirements). These line numbers identify
the reviewed baseline and may move after editing.

## Boundaries that remain supported

| Area | What the source supports as accessed | Maintenance implication |
| --- | --- | --- |
| Grok Bot shared computer | Own Bots share a user-account cloud computer; its files, browser sessions, and command-line credentials are available across the roster. Deleting a Bot does not remove shared files or sessions. | Distinct Bot names do not establish isolation. Source G3. |
| Grok Bot approvals | Auto Review examines actions and lets most proceed automatically; matching `Ask first` rules pause for the user. A saved Vault payment card can be filled without a separate approval each time; the page also describes card details visible to the model in Bot-app chats. | Preserve explicit human approval as the exercise boundary; do not describe every product action or payment as automatically requiring human approval, or all Vault values as invisible to the model. Source G3. |
| Grok Bot mobile | The mobile page lists iOS 18+/Android 9+ and now explicitly supports iPadOS 18+, the same hosted Bots and cloud computer, and desktop-only computer update/recovery. | Mobile access is a client boundary; it does not establish local filesystem or terminal access. Source G2. |
| Grok Bot desktop | The setup page lists macOS Apple silicon/Intel, Windows x64/Arm64, and Linux x64/Arm64. | Listed downloads do not prove plan eligibility or installation on a particular machine. Source G1. |
| Grok Build | The first-party README still lists the shell and PowerShell quick-install URLs used in the guide, prebuilt macOS/Linux/Windows binaries, and Windows source builds as best effort. | Retain the binary/source-build distinction. No installer was fetched or executed. Source B1. |
| Claude Code | The overview and setup pages still document native shell, PowerShell, CMD, Homebrew, and WinGet entries, plus distinct desktop and IDE paths. Setup says Git for Windows is optional and provides Bash; native Windows can otherwise use the PowerShell tool. Package-manager updates are manual by default, with a documented opt-in for Homebrew/WinGet. | Existing installation commands remain supported; a future update-policy statement should retain the “by default” qualification. Sources C1–C2. |
| Gemini CLI | The installation page still lists npm/npx, Homebrew, and MacPorts, Node.js 20+, and Bash/Zsh/PowerShell. The page labels its OS list as recommended specifications. | Do not turn recommended OS specifications into a claim that every older system is unsupported. Source M1. |
| Gemini account transition | The installation and authentication page banners still give an unpaid-tier/Google One transition notice. The authentication body also describes account-specific login paths. | Retain a dated eligibility check; the pages alone do not establish whether a particular account can start a session. Sources M1–M2. |
| DeepSeek Harness safety | The first-party README still calls it developer preview; its safety notice says it has not undergone a security audit and that sandbox/approval controls do not guarantee isolation. | Keep the experimental status and disposable-workspace boundary. A published version does not prove a secure runtime. Sources D1 and D4. |

## Grok field-note review: all 13 evidence rows

This table reviews the evidence table at baseline lines 132–144 of
`docs/research/grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02.md`.
It contains **11 `current` rows**, one `unverified` private account, and one
`candidate` project inference. All 11 `current` rows had a next-review date of
2026-10-08. A review deadline alone does not make an old observation false, but
it does mean the row needs a fresh scope check before use as current guidance.
Here `supported` means the stated scope is supported by the pages read;
`changed` means the current page or observation differs; `not_rechecked` means
the complete claim was not re-established. These labels do not report runtime
testing or validate an entire product.

| Baseline row | Claim area | Result | Actual access and supported scope | Maintenance action |
| --- | --- | --- | --- | --- |
| 132 | 2026-08-11 launch / beta | `supported` | 2026-12-11, G4: the dated announcement is 2026-08-11 and describes a beta at launch. | Write “launched in beta”; the announcement does not establish today's release stage, plans, or account availability. |
| 133 | Private reader account | `not_rechecked` | No new access. Original access remains 2026-09-02. No private material was reopened or reproduced. | Keep `unverified`; do not assign a new source-access date. |
| 134 | Grok / Grok Bot distinction | `supported` | 2026-12-11, G5: the FAQ describes Grok Bot as persistent AI teammates and distinguishes it from Grok at grok.com and the ordinary mobile apps. | Retain the product-surface distinction with the current FAQ destination. |
| 135 | Persistent cloud environment / shared state | `supported` | 2026-12-11, G3/G6/G13: a persistent cloud computer provides browser, command line, and filesystem; own Bots share files, sessions, and credentials. G6 describes separate screens as work surfaces rather than security boundaries. | Use the verified phrase “persistent cloud computer.” The implementation term “VM” was not re-established in this review. |
| 136 | Cloud use / separate local execution | `supported` | 2026-12-11, G3/G6: cloud browser and command-line work are documented; local Mac/Windows controls are configured separately. | Retain the cloud/local distinction; a settings entry does not prove a local command succeeded. |
| 137 | Connectors / custom MCP / tunneling | `supported` | 2026-12-11, G7/G8: the Grok connector surface supports custom MCP; a local server requires an internet-reachable endpoint, with localhost/private addresses rejected and authentication still applicable. | Keep the network and permission prerequisites. Do not generalize every Grok connector into an identical Bot integration or claim an integration was configured. |
| 138 | Skills / scheduled and email-triggered routines | `supported` | 2026-12-11, G9/G10/G6: skills hold reusable instructions; routines can use schedules and events, including mail to the Bot's address and connected Gmail. | Link the current routine-trigger documentation; keep account, sender/filter, and authorization limits. No routine was created or run. |
| 139 | Async collaboration / separate Bot, group, and routine limits | `not_rechecked` | 2026-12-11, G11/G12 support asynchronous Bot messages and groups. G10 documents routine limits. The full claim of separate current Bot and group limits was not re-established. | Renew only the collaboration and routine-limit subclaims. Do not copy historical Bot/group counts or imply there are no limits because counts were not found. |
| 140 | Selected approvals / Auto Review | `supported` | 2026-12-11, G3: matching `Ask first` rules pause for the user; Auto Review lets most actions proceed automatically. Saved Vault cards can be filled without a separate approval each time. | Preserve explicit exercise approval boundaries, and avoid implying every action/payment requires human confirmation or every Vault value is invisible to the model. |
| 141 | Mobile requirements / iPad exclusion | `changed` | 2026-12-11, G2: iOS 18+/Android 9+ remain listed, and the iOS app now explicitly runs on iPadOS 18+. | Replace the obsolete “phones rather than iPad” statement. This does not establish store or regional availability. |
| 142 | Product-page GET returned 403 | `changed` | 2026-12-11, G14: an unauthenticated GET to `https://x.ai/bot` redirected to `https://grok.com/product/bot` and returned HTTP 200 with readable content. The earlier 2026-09-08 request remains a dated 403 observation. | Record both dates if preserving the history; do not carry the old 403 forward as a current result or infer account eligibility from 200. |
| 143 | Project teaching rule | `not_rechecked` | No independent external validation was performed; the original inference's date remains 2026-09-08. The current source facts above remain compatible with a bounded exercise. | Keep `candidate`: source alignment is not demonstrated teaching effectiveness or an audit-trail guarantee. |
| 144 | Public API/SDK, audit API, offline runtime, universal execution contract not found | `not_rechecked` | The original absence observation remains scoped to its 2026-09-08 search. This review read the listed official pages but did not perform a comprehensive API/SDK inventory. | Do not refresh the old absence conclusion as a verified current inventory. Keep it historical or explicitly state which capabilities this exercise did not test; absence from reviewed pages does not prove nonexistence. |

The currently published routine limits in G10 include 50 routines per Bot,
20 stored run records per routine, at least 5 minutes between scheduled runs,
8 triggers per routine, 300 runs per hour across all of a user's routines,
and 200 runs per hour for one routine. These are dated documentation values,
not measured capacity or guarantees. The page says a run past either hourly
limit fails and is not automatically retried; a busy service can delay a
scheduled start. Recheck the live page before teaching or relying on a number.

## Primary sources and observed scope

All sources below were read on **2026-12-11**. Their content is reference-only;
the descriptions above are original project synthesis. Repository SHAs and the
exact-version package URL identify the snapshots used, while hosted product
pages can change after access.

| ID | Official source | Observation scope |
| --- | --- | --- |
| G1 | [Grok Bot get started](https://docs.grok.com/grok-bot/get-started) | Desktop architectures, authentication, eligible plans/account links, required storage, and privacy-mode prerequisites. |
| G2 | [Grok Bot mobile](https://docs.grok.com/grok-bot/mobile) | Mobile OS requirements, shared hosted state, and desktop-only recovery/update. |
| G3 | [Grok Bot approvals, security, and privacy](https://docs.grok.com/grok-bot/approvals-security-and-privacy) | Auto Review, explicit rules, shared credentials/files, secure input distinctions, Vault payment behavior, and account data settings. |
| G4 | [Introducing Grok Bot](https://grok.com/news/introducing-grok-bot) | Dated 2026-08-11 announcement and launch-time beta wording; not a current release-stage inventory. |
| G5 | [Grok FAQ](https://docs.grok.com/grok/faq) | Grok Bot product identity and distinction from ordinary Grok clients. |
| G6 | [Use the computer and apps](https://docs.grok.com/grok-bot/computer-and-apps) | Persistent cloud computer, shared account state, separate screens, and agent-email routines. |
| G7 | [Grok connectors](https://docs.grok.com/grok/connectors) | Connector and custom-MCP documentation on the Grok surface. |
| G8 | [Custom MCP tunneling](https://docs.grok.com/grok/connectors/custom-mcp-tunneling) | Internet reachability, local/private-address rejection, and authentication requirements. |
| G9 | [Skills, routines, and automations](https://docs.grok.com/grok-bot/skills-routines-and-automations) | Reusable instructions and scheduled/event-triggered work. |
| G10 | [Routine triggers and limits](https://docs.grok.com/grok-bot/routine-triggers) | Supported event types including email, trigger prerequisites, routine limits, delay and retry distinctions. |
| G11 | [Create and manage Bots](https://docs.grok.com/grok-bot/bots) | Bot creation, persistent instructions, and roster-management workflow; no Bot-count claim renewed. |
| G12 | [Message and collaborate](https://docs.grok.com/grok-bot/chat-and-collaboration) | Groups, asynchronous messages, and their documented handoff boundaries; no group-count claim renewed. |
| G13 | [Grok Bot overview](https://docs.grok.com/grok-bot/overview) | Persistent cloud-work environment and durable Bot roles. |
| G14 | [Grok Bot product page](https://grok.com/product/bot) | Current 200 response and readable body after redirect from x.ai/bot; no installer or store link followed. |
| B1 | [Grok Build README at 2bdd1d6a](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/README.md) | Released binary install entries and separately limited Windows source-build support. |
| C1 | [Claude Code overview](https://code.claude.com/docs/en/overview.md) | Installation entries and terminal/desktop/IDE boundaries. |
| C2 | [Claude Code setup](https://code.claude.com/docs/en/setup.md) | Native Windows shell setup, package-manager update defaults, and opt-in behavior. |
| M1 | [Gemini CLI installation](https://geminicli.com/docs/get-started/installation/) | Installation commands, runtime, recommended specifications, and account-transition banner. |
| M2 | [Gemini CLI authentication](https://geminicli.com/docs/get-started/authentication/) | Account-specific sign-in and credential routes; no account was tested. |
| D1 | [DeepSeek Harness README at 741a7ae1](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/README.md) | Developer-preview status, npm/source routes, loopback default, and `--no-open`. |
| D2 | [DeepSeek Harness npm latest metadata](https://registry.npmjs.org/@deepseek-ai%2fdsh/latest) | Mutable tag observation: `0.2.2-rc.5`. |
| D3 | [DeepSeek Harness 0.2.2-rc.5 metadata](https://registry.npmjs.org/@deepseek-ai%2fdsh/0.2.2-rc.5) | Version-specific Node engines, bin, repository, and license metadata; no tarball downloaded. |
| D4 | [DeepSeek Harness safety notice at 741a7ae1](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/SAFETY.md) | Stated experimental status, lack of security audit, and limits of access controls. |

## Verification limits and next action

The cited pages returned readable content. This review did not run an installer, package,
model, authenticated session, device compatibility test, or security test. It
does not establish availability, retention/deletion guarantees, successful
installation, runtime behavior, learner outcomes, or production readiness.

Update the current English platform guide from these scoped findings, rebuild
the search index, and preserve September receipts as dated history. Renew the supported Grok field-note subclaims only within the scopes above;
keep historical observations dated and unresolved composite claims explicit.
This receipt does not prove that undocumented capabilities do not exist.
