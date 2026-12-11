# Codex maintenance source recheck — 2026-12-11

- Content status: `candidate`; product runtime and learner trials: `not_run`.
- Owner: `facts-maintainer`.
- Accessed: 2026-12-11. Next review: 2027-01-11, or an earlier source change.
- Scope: model retirement, current versus Legacy Cloud credentials, and the
  approval-annotation exception. This is a bounded update to the August source
  records, not a revalidation of every Codex feature or account entitlement.

## Findings and editorial decisions

| Finding | First-party source, accessed 2026-12-11 | Scope and decision |
| --- | --- | --- |
| The models page says GPT-5.6 Sol and Terra left the picker for most users on December 2, 2026. It schedules an automatic switch in affected threads on the next message starting December 23: Sol to GPT-6.2 Sol, Terra to GPT-6.1 Terra. It names exceptions for Daybreak Blue and UAE inference residency. | [Models: GPT-5.6 retirement](https://learn.chatgpt.com/docs/models.md#gpt-56-sol-and-terra-retirement) | Dated product notice, not evidence of this account's migration. Chapter 6 must not present the August GPT-5.6 recommendations as current choices. |
| The same page says GPT-5.5 retired from Codex with ChatGPT sign-in on October 14, 2026, at 19:00 UTC; API-key sessions and the API are outside that retirement. | [Models: GPT-5.5 retirement](https://learn.chatgpt.com/docs/models.md#gpt-55-retirement) | Check authentication as well as model ID before changing saved defaults, scripts, agents, or scheduled tasks. No migration was executed for this review. |
| Current positioning names GPT-6.3 Astra for demanding work, GPT-6.2 Sol for everyday work, GPT-6.1 Terra for writing and visual work, and Luna for focused repeatable work. Local app, CLI, and IDE defaults still use `config.toml`; the page now describes model selection on app/web surfaces. | [Models](https://learn.chatgpt.com/docs/models.md) | Product descriptions are hypotheses to test. The old universal statement that Cloud chats cannot change models is no longer supported by this page. Actual options depend on client, account, and workspace. |
| The security page now labels the setup-only secret lifetime and offline-by-default agent phase as **Codex Cloud (Legacy)** and links current Cloud separately. | [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security.md) | Narrow Chapter 5's old lifecycle description to Legacy Cloud. Do not infer current credential lifetime from that historical model. |
| Current Cloud distinguishes direct environment variables from network secrets. Programs receive placeholders for network secrets; the HTTPS proxy substitutes values for allowed destinations on port 443 during setup and tasks. | [Cloud environments: variables and network secrets](https://learn.chatgpt.com/docs/environments/cloud-environments.md#environment-variables-and-secrets) | Review credential type, destination rules, saved network policy, and runtime evidence separately. No real credential was supplied or tested. |
| The security page's destructive app/MCP approval rule has an exception when the tool also advertises a read annotation, which takes priority. | [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security.md) | Correct the old unconditional rule's fact status. Annotation-based behavior does not prove that an action is harmless or independently authorized. |

## Historical claim disposition

The August 9 canonical inventory retains its original wording and access dates.
`OF-003`, `OF-004`, `OF-010`, `OF-011`, and `OF-013` are marked `stale` and point
here: their Cloud scope, approval exception, or model/surface descriptions have
changed or are no longer established by the current page. Other inventory
claims were not comprehensively rechecked. Their old review deadlines remain
visible; this update does not silently extend them.

The August 11 model-selection note remains a historical source record. Its old
model positioning and Cloud restriction should be read through this update.
The stable comparison method remains: record model, provider, authentication,
surface, effort, tools, permissions, task revision, and the observed result.

## Evidence and reuse boundary

The source pages were retrieved successfully as official Markdown on
2026-12-11 and the relevant sections were read. These are original summaries
with reference-only links. No external prose, screenshots, code, or other
assets are bundled, and no license grant is inferred from public access.

No model task, Cloud setup, credential delivery, approval prompt, installation,
or migration was run. The review establishes what the dated documentation
says; it does not establish account access, enforcement, reliability, cost,
learning outcomes, independent language review, or production readiness.
