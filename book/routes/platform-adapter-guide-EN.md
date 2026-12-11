<!-- content_id: platform-adapter-guide-route | locale: EN | language: en | default_locale: EN | translation_status: source | source_revision: 2026-12-11-maintenance-refresh -->

# LLM platforms and clients: a practical encyclopedia for choosing, installing, and using the right surface

**Status:** `candidate`. **Run status:** `not_run`.

Most people do not start with a platform. They start with a job: understand a
page, rewrite a note, inspect a file, or keep a longer task moving. The same
product name may refer to a browser chat, a phone app, a desktop application,
an IDE integration, a terminal agent, or a hosted computer. Those surfaces do
not automatically share files, credentials, permissions, or history.

Use this page as a practical reference, not as a list of tools to install. It
answers five questions in order: what kind of work do you have, which client
fits it, where will the work run, how do you reach the vendor's current setup
path, and what is safe to try first? Each product entry also says what the
documented setup does not prove. That distinction matters because an installer
can succeed while authentication, account eligibility, file access, or the
first task still fails.

The page is not a product ranking. It does not promise that every account,
operating system, region, plan, or feature is available to every reader.

The route keeps the transferable method from the
[five-unit LLM Foundation Core](llm-foundation-core-v1-EN.md) in view:
define the task, limit the authority, inspect the result, and keep the evidence.
Commands, plans, availability, and client support change. The linked source
receipts record the official documentation they checked and the date of the
latest review. They do not prove that an installer, account, or task will work
for you.

> Choose the surface before you choose the command. A familiar product name
> does not tell you whether the files are local, the work is hosted, or the
> client can act outside the conversation.

## Start here: choose the job before the product

If you are new to these tools, start with the work in front of you rather than
with a product name:

| Your immediate job | Start with | Add only when the task requires it |
| --- | --- | --- |
| Ask a question, learn, rewrite, or compare supplied text | A web or mobile chat | Files, browsing, extensions, or account connections |
| Read or change files on your computer | A desktop app, IDE integration, or terminal agent | A real repository, write access, or external tools |
| Repeat a command-line task or inspect a project | A terminal agent in a disposable folder | Automation, credentials, dependency changes, or publishing |
| Work with Google Cloud resources from an IDE | Google Cloud Code for the IDE you use | A selected cloud project, deployment, secrets, or production resources |
| Leave work running after your laptop closes | A documented cloud or hosted surface | Real credentials, private data, or irreversible actions |

Then use this five-step route:

1. **Name the job.** Decide whether you need a conversation, a local project,
   an IDE, a terminal, or a hosted computer.
2. **Choose the smallest surface.** Start with text-only chat for a text-only
   job. Add files, extensions, tools, or cloud access only when the job needs
   them.
3. **Use the vendor's current entry point.** Follow the official download,
   installation, or sign-in page for the exact product and operating system.
4. **Make one harmless first attempt.** Ask for an explanation, summary, or
   draft before allowing edits or external actions.
5. **Keep the receipt.** Record the client, runtime, visible version, date,
   permission boundary, and result. Installation, sign-in, task completion,
   and acceptance are separate events.

The rest of this page fills in each step. You can skip every product you do not
need; the goal is one useful, reviewable first attempt, not a collection of
sign-ins.

## Know what kind of statement you are reading

Every entry on this page belongs to one of three categories:

- **Method:** durable habits such as defining the result, limiting authority,
  and checking the output;
- **Product fact:** a vendor's current name, client, command, requirement, or
  feature, tied to an official source and an access date; and
- **Run evidence:** what happened on one named machine, account, workspace, or
  task.

A launch announcement tells you what a vendor says it released. A user's story
can tell you why a topic deserves attention. Neither one proves that a feature
is available to every account or that a workflow is reliable. For a fast-moving
product or public report, use the dated
[timely-content policy](../../docs/governance/timely-content-policy.md) and keep
the source, access date, scope, and unresolved questions with the claim.

## Put current topics in dated notes

The encyclopedia gives readers one place to find the right product surface. A
dated field note explains what has changed recently. Keeping those jobs
separate makes it possible to update a current topic without rewriting the
whole learning path.

| Topic | Read next | What it can help you decide | What it cannot prove |
| --- | --- | --- | --- |
| Grok Bot | [Grok Bot field note](../../docs/research/grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02.md) | Whether a low-risk, ongoing hosted workflow is worth checking for your account | Account access, reliability, complete auditability, or a general user result |
| DeepSeek Harness | [DeepSeek Harness source receipt](../../docs/research/encyclopedia-deepseek-harness-sources-2026-09-03.md), then the setup section below | Which official launch, profile, workspace, and safety boundaries to inspect | A successful local install, full Windows/macOS support, or a secure production runtime |
| All named platforms | [Unified platform source receipt](../../docs/research/platform-encyclopedia-sources-2026-09-05.md) and the [2026-09-08 independent recheck](../../docs/research/platform-encyclopedia-sources-2026-09-08-review.md) | Which product name, client, runtime, and official entry point the current source record supports | A successful install, account eligibility, client parity, or production readiness |
| A new release or public report | [Timely-content policy](../../docs/governance/timely-content-policy.md) | How to record why the topic matters now and what a reader can safely check | A permanent product fact, a representative user study, or a measured outcome |

The Grok Bot note uses a supplied user story as a demand signal only. It is an
original, source-bounded reference, not a product review or a learner result.

### A simple rule for current topics

When a release or public discussion is moving quickly, publish a dated field
note instead of burying a temporary detail in this evergreen route. Keep the
note to one practical question, a clearly scoped set of sources, one low-risk
reader action, and claim-level review dates recorded in the source record. Label
reported experience and project interpretation separately from official facts.
If a source goes stale or the scope changes, narrow the claim or remove the
Reader link; do not silently leave yesterday's product fact looking permanent.

The [timely-content policy](../../docs/governance/timely-content-policy.md)
contains the admission fields and rollback procedure. Before linking a new
note, fill the [timely-content template](../../docs/templates/timely-content.md),
register the change under the `timely-content` row in
[`update-registry.yaml`](../../docs/governance/update-registry.yaml), and record
the English source and locale state in the
[`locale-matrix.yaml`](../../docs/governance/locale-matrix.yaml). Generated
Reader and search projections must be regenerated with the documented builders.
If a note becomes stale or disputed, remove its Reader projection and regenerate
the manifest and index while keeping the dated research record for audit history.
The existing [Grok Bot field note](../../docs/research/grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02.md)
is the model: it explains why the topic matters now, what the official sources
support, what a reader can safely check, and what remains unverified.

## Find your route

If you are new to LLMs, read the
[five-unit LLM Foundation Core](llm-foundation-core-v1-EN.md) first. It
teaches the model boundary and the check-before-trust habit before any product
setup. If you already know that foundation, use this table to jump to the
relevant part of the guide. You do not need to install every client.

| If you want to... | Start here | Stop and check... |
| --- | --- | --- |
| Understand the basic LLM workflow | [Universal Core Foundations](universal-core-foundations-EN.md) | whether you can explain the result in your own words |
| Choose a web, mobile, desktop, IDE, terminal, or cloud surface | [Platform and client map](#platform-and-client-map) | where the work will run and what it can see |
| Learn the product names people often confuse | [Names that are easy to confuse](#names-that-are-easy-to-confuse) | whether the name identifies the product, client, or runtime |
| Install a product and make a safe first attempt | [Install and make a first safe attempt](#install-and-make-a-first-safe-attempt) | whether the command is official and what it will change |
| Set up a Windows or macOS machine | [Windows and macOS setup paths](#windows-and-macos-setup-paths) | the operating system, architecture, shell, and PATH |
| Decide whether a result is actually acceptable | [Four evidence states](#evidence-states) | whether you have a task result and a human acceptance decision |

The page follows one simple loop: choose a surface, install or open it, make a
small first attempt, and record what actually happened.

<span id="platform-and-client-map"></span>

## Platform and client map

Start by identifying the surface, then identify the runtime. When two products
share a name, pause before treating them as one thing. A shared brand does not
imply a shared filesystem, shell, account, or permission model.

### Keep these four layers separate

1. **Model:** the system that generates an answer or proposes an action.
2. **Product:** the vendor experience that provides the model, account, and
   policy layer.
3. **Client:** the thing you open: a browser, phone app, desktop app, IDE
   extension, or terminal program.
4. **Runtime:** where work occurs: your device, a container, a hosted machine,
   or a vendor service.

One product can have several clients and more than one runtime. Installing a
desktop application does not prove that its web version, CLI, and cloud agent
share the same tools or permissions.

### A client map you can actually use

The product name is only the first label. Before you follow an installation
guide, identify the client you will open and the runtime in which the work will
take place. This is the distinction that makes a setup reproducible.

| Product or family | Clients covered here | Where the work usually runs | A sensible first use | Keep separate from |
| --- | --- | --- | --- | --- |
| [ChatGPT](https://chatgpt.com/) | Web, mobile, and desktop app | Vendor service; the desktop app may also use a deliberately selected local folder | Rewrite or compare supplied text without enabling extra tools | A ChatGPT conversation is not automatically a local coding session |
| [Codex](https://developers.openai.com/codex/quickstart) | CLI, IDE integration, desktop, and Cloud/Web | Local terminal or editor, desktop-selected project, or a hosted Codex environment | Explain one file, then inspect a proposed diff | Local, desktop, and hosted work are separate surfaces |
| [Claude Code](https://code.claude.com/docs/en/overview) | Terminal, IDE integration, desktop, and browser/cloud | Local shell/editor or an Anthropic-hosted surface, depending on the client | Explain a disposable project before requesting a small change | The desktop and CLI contracts are not interchangeable |
| [Google Cloud Code](https://cloud.google.com/code/docs) | VS Code, IntelliJ/JetBrains, and Cloud Shell | The selected IDE or Google's hosted Cloud Shell | Open a sample and inspect its project and credential context | It is not Claude Code, Codex Cloud, or a universal terminal agent |
| [Gemini](https://gemini.google.com/) | Web, mobile, Gemini CLI, and IDE integrations | Vendor chat service, local terminal/editor, or the IDE's integration surface | Start with text-only chat; use the CLI only when a terminal is needed | Web/mobile, CLI, and IDE context are different surfaces |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/README.md) | Web UI and documented CLI/profile surfaces | A local Node process and the selected local workspace | Launch the Web UI against a disposable workspace | Harness is not the DeepSeek chat product or a general safety guarantee |
| [Grok](https://docs.x.ai/grok/overview) | Web and mobile chat | xAI's consumer assistant service | Ask, draft, or compare supplied text | Grok Bot and Grok Build |
| [Grok Bot](https://docs.grok.com/grok-bot/get-started) | Desktop app for macOS, Windows, and Linux; companion app for iOS and Android | A persistent cloud computer accessed through the client | Draft a checklist or summarize a public page | Grok chat and Grok Build |
| [Grok Build](https://docs.x.ai/build/overview) | Terminal TUI, headless CLI, and ACP | A local terminal or editor integration | Inspect a disposable project before requesting a change | Grok Bot's hosted computer |

The three Grok rows are intentionally separate. The terminal inside a Grok
Bot cloud computer is a capability of that hosted runtime; it is not the local
`grok` command documented for Grok Build.

Use the map in this order:

1. Name the job: conversation, local project, cloud project, repeatable
   terminal task, or hosted computer.
2. Pick the smallest client that can supply the required context.
3. Check the product's official setup page for your operating system,
   architecture, account, and region.
4. Record the client and runtime before you interpret the first result.

If you cannot answer “which client saw which files, and where did the action
run?”, you do not yet have a reproducible setup.

### Platform cards: what each surface is for

#### ChatGPT: start with the conversation, then decide whether you need more

ChatGPT is the general-purpose conversation and work surface in this guide. It
is a sensible first stop for a question, rewrite, comparison, or lesson that
uses material you can safely provide in the conversation. The web, mobile, and
desktop experiences are client choices, not proof that the same files, tools,
or permissions are available in all three.

The desktop path deserves extra care: selecting a project or folder changes the
context you are offering to the application. Start with supplied text, then add
one deliberately chosen local file only when the task needs it. ChatGPT is not
another name for Codex, and a successful chat response is not a local coding
run.

#### Codex: a coding workflow with several surfaces

Codex is the coding-oriented family in this guide. Its documented surfaces
include a terminal CLI, IDE integrations, a desktop experience, and cloud/web
work. The useful distinction is not the brand name but the runtime: a local
terminal task, a desktop project task, and a hosted task may have different
files, shells, approvals, and network access.

Use Codex when the job needs project context, a proposed change, a focused
check, or a repeatable engineering workflow. Begin with one disposable project
and one inspectable result. Keep the cloud boundary explicit; a hosted Codex
task is not evidence that the same local checkout or shell is available.

#### Claude Code: Anthropic's coding agent

Claude Code is Anthropic's named coding-agent product. The official surfaces
covered here are the terminal, IDE integrations, desktop app, and browser/cloud
entry points. The terminal is the natural choice for scripting and automation;
the desktop app is an interactive Code-tab experience with its own feature
boundary.

On Windows, check the documented shell path before assuming Bash behavior. A
native installation can use PowerShell, while Git for Windows matters when the
agent needs its Bash tool. Treat `CLAUDE.md`, project settings, hooks, and
skills as visible project context that still needs review.

#### Google Cloud Code: IDE extensions for Google Cloud

Google Cloud Code belongs to a different category. It is a family of IDE
extensions for cloud-native development, with documented paths for VS Code,
IntelliJ/JetBrains, and Cloud Shell. It is useful when the project is tied to
Google Cloud services such as GKE or Cloud Run and you need that context close
to the editor.

Do not use “Cloud Code” as shorthand for Claude Code or Codex Cloud/Web. Cloud
Code's installation path depends on the IDE or hosted shell you choose. Check
the active Google Cloud project and credentials before accepting any build,
deploy, secret, or resource action.

#### Gemini: consumer chat first, terminal agent second

Gemini is a family of surfaces rather than one universal runtime. The web and
mobile apps are consumer chat clients. Gemini CLI is a separate terminal agent,
and the documented IDE integrations add editor context such as an open file,
selection, or diff.

For a first session, use the web or mobile chat with supplied text and no
extension enabled. Choose Gemini CLI when you need a shell-based workflow, and
record its authentication path separately. A result from the web app does not
prove that the CLI or an IDE integration sees the same context.

#### DeepSeek Harness: a developer-preview runtime

DeepSeek Harness is a developer-preview agent harness, not the DeepSeek chat
product and not the DeepSeek API. Its documented Web entry is launched with
`npx @deepseek-ai/dsh web`; after the local Web UI opens, you select a workspace
and configure an authorized model before making a request.

The official safety statement says the project has not received a security
audit. Keep the first run in a disposable workspace with no secrets or
irreplaceable files. The launch command proves only that you attempted to start
the local Web surface; it does not prove model access, sandbox isolation, or a
safe task result.

#### Grok family: three separate surfaces

**Grok** is the consumer assistant surface. **Grok Bot** is the hosted-teammate
surface described in the xAI documentation: you operate it from a desktop or
companion mobile client, while its work takes place on a persistent cloud
computer. **Grok Build** is the separately documented terminal coding agent.

That distinction matters in practice. A terminal visible inside Grok Bot's
hosted computer is not the same thing as a local `grok` command, and installing
Grok Build does not give you control of the Bot's hosted computer. Pick one
surface, record where the files live, and keep sending, publishing, purchasing,
deleting, and settings changes behind explicit approval.

Use this table to orient yourself, not to compare products as if they were
equivalent. API surfaces are deliberately kept separate from consumer chat and
coding-agent clients. Prices, model choices, quotas, and account eligibility
change more often than the basic client boundaries do.

#### Grok Bot in practical terms

Grok Bot is easier to use when you treat its parts separately instead of
thinking of it as one large "AI employee." The names below describe different
kinds of state, authority, or timing. They help you plan a task, but they are
not security boundaries or promises of reliable automation.

| Part | What it controls | A sensible first use |
| --- | --- | --- |
| **Bot** | A named, persistent work role and its standing instructions | Give one Bot one repeatable result with a clear owner and acceptance check |
| **Skill** | A reusable method for carrying out a kind of task | Save a method only after you have reviewed it on more than one harmless input |
| **Routine** | When a Bot should run, such as on a schedule or documented trigger | Test one run and check the source date before trusting the next result |
| **Connector** | Which outside service or data source the Bot can reach | Inspect the connector's account, scopes, and write permissions before enabling it |
| **Cloud computer** | The remote browser, files, terminal, and other work context used by the Bot | Keep the first workspace disposable and record where each file was created |
| **Local execution** | A separate permission to use the computer in front of you | Leave it off until the task genuinely needs a local file or command |
| **Handoff or group chat** | How work moves between Bots and which participants can see it | Give each stage one responsible Bot and send the final result back to a person |

Start with one small setup. Define the result the Bot owns, put its durable
responsibilities in its profile, and keep today's request in the conversation.
Begin with a read-only or draft result based on public or sanitized material.
Keep the sources, unknowns, and proposed next step visible. Once you have
reviewed the method on more than one harmless input, save it as a Skill, attach
a Routine, add a Connector, or create another Bot for a genuinely separate
job.

Bots that share an account may also share cloud files, sessions, or credentials.
Separate names do not create separate trust zones. Keep messages, publications,
purchases, deletions, permission changes, and production actions behind an
explicit human decision. The dated [Grok Bot field note](../../docs/research/grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02.md)
records the official sources and the limits of what this project has actually
observed.

<span id="installation-routes-at-a-glance"></span>

## Installation routes at a glance

“Install” means different things in this guide. A web or mobile client is
opened, a desktop app is downloaded, an IDE integration is added to an editor,
a terminal agent is installed through its documented package or installer, and
a hosted surface is enabled in an account. These routes are not interchangeable.
Do not set up everything in the table; start with the smallest client that can
complete the next task.

| Route | Examples in this guide | Use it for | Installation or access | First check |
| --- | --- | --- | --- | --- |
| Web chat | ChatGPT, Gemini, Grok | Questions, drafting, comparison, and learning from supplied text | Open the vendor's official web entry | Confirm the account, region, and whether tools or extensions are enabled |
| Mobile app | ChatGPT, Gemini, Grok Bot companion | Short reading, dictation, capture, and review away from the desk | Follow the vendor's official app or download page | Verify the publisher and check which settings remain desktop-only |
| Desktop app | ChatGPT/Codex, Grok Bot, Claude Code | A larger interactive workspace, a selected local project, or a hosted-computer client | Download the package for the operating system and CPU architecture | Confirm the selected folder or hosted runtime before sharing files |
| IDE integration | Codex, Claude Code, Gemini, Google Cloud Code | Code selection, editor context, inline diffs, and project navigation | Install the vendor-linked extension or plugin for the IDE you use | Check the workspace root, selected files, tools, and proposed diff |
| Terminal agent | Codex CLI, Claude Code, Gemini CLI, Grok Build | Repeatable commands, scripts, and source-controlled changes | Use the official installer or package-manager entry | Run the version command in a disposable folder and inspect permission mode |
| Hosted or cloud agent | Codex Cloud/Web, Claude browser/cloud, Grok Bot | Work that belongs on a remote machine or should continue after the client closes | Enable the documented cloud surface | Record the remote repository, files, credentials, network, and approval boundary |
| DeepSeek Harness Web | `@deepseek-ai/dsh` Web entry | A controlled local Web UI around an agent harness | Run the documented entry through `npx` | Confirm the loopback address, selected workspace, model configuration, and safety boundary |

The route determines where context and side effects live. A mobile app may be
able to review a task without exposing a local folder. A terminal agent may see
the current directory but not the files in a hosted session. A desktop app may
offer both local and remote work, depending on the product. Record the runtime
instead of inferring it from the brand name.

### A one-minute choice

- If the task is a question, rewrite, comparison, or lesson using supplied text,
  start with a web or mobile chat.
- If the task needs local files, a proposed diff, or project navigation, use a
  desktop app, IDE integration, or terminal agent in a disposable workspace.
- If the task needs repeatable scripts or command-line review, choose a terminal
  agent and keep its permission mode visible.
- If the task needs a hosted machine that can continue after the client closes,
  choose a documented cloud or hosted surface and record where its files and
  credentials live.
- If the task is specifically about Google Cloud resources from an IDE, choose
  Google Cloud Code; do not install a similarly named coding agent by mistake.

### Choose the client that matches the job

Use the table to choose a starting point. The products are not interchangeable.
Changing clients can change the available context, the runtime, and the route by
which an action reaches the outside world. Keep four separate records for every
attempt: **installed**, **authenticated**, **task run**, and **result accepted**.

| Client | Start with | Check before the next step |
| --- | --- | --- |
| Web or mobile chat | Supply a small piece of text, ask for a bounded response, and compare it with the source | The client asks for an upload, extension, account connection, or external action |
| Desktop app | Open a new conversation, choose a folder only when needed, and ask for a read-only explanation | Whether the selected place is local, hosted, shared, or writable |
| IDE integration | Open one workspace and file, inspect the visible context, and request a small diff | The workspace root, selected files, tools, and permission state are unclear |
| Terminal agent | Record the directory and status, run a read-only inspection, and review the output | The command would publish, delete, change dependencies, use a secret, or touch an unknown directory |
| Cloud or hosted client | Record the remote repository and runtime, then start with a draft or read-only task | The remote files, credentials, network access, persistence, or approval boundary are unclear |

Two clients can show the same model name and still produce different evidence.
When a result matters, record the exact client and runtime that produced it.
“I used the product” is too vague to reproduce.

### A practical reading order for this encyclopedia

The platform cards below are reference entries, not a syllabus. Read only the
branch that matches the work in front of you:

1. **Conversation:** read the web and mobile guidance, then run the shared safe
   first task with supplied text.
2. **Local project:** read the desktop, IDE, or terminal card, then record the
   workspace and permission mode before opening real files.
3. **Hosted work:** read the cloud or hosted card, then record the remote
   repository, runtime, credentials, network, and approval boundary.
4. **A named product:** use its installation card and the linked official
   receipt. Do not infer a missing platform or client from a neighboring card.

This order keeps a new reader from treating the list of products as a checklist
to install. The useful result is one documented first attempt, not a collection
of sign-ins.

## Before you install anything

Before you run an installer or open a real repository, do this short preflight:

1. Pick a **disposable folder** with no credentials, production data, or
   important uncommitted work.
2. Confirm the **official product name and download page**. Avoid search ads,
   look-alike packages, and copied commands from social posts.
3. Read the installer command before you run it. A command that downloads and
   executes a script changes your machine and needs your approval.
4. Decide what the first task may do. For a first run, reading, drafting, and
   showing a diff are enough; sending, publishing, purchasing, deleting, and
   changing permissions are not.
5. Record the client, version if visible, operating system, date, and result.
   "Installed" and "completed a safe task" are different pieces of evidence.

## Keep a setup receipt

A setup receipt turns a vague statement such as "I installed the tool" into a
record another person can inspect. Keep one receipt per product and client;
do not combine a web chat, desktop app, IDE integration, terminal agent, and
hosted runtime just because they share a brand name.

```text
Product and exact client:
Runtime: local computer, IDE, hosted computer, or vendor service
Operating system / architecture / shell:
Official installation or access page:
Version or visible build (if shown):
Workspace: disposable folder, supplied text, or named project
Authentication state: not attempted / authenticated / blocked
Task state: not run / ran / result accepted
Permission and network boundary:
Evidence kept: response, log, diff, screenshot, or review note
Stop condition or unresolved question:
Date and next review:
```

Do not put passwords, API keys, one-time codes, private messages, or sensitive
file contents in the receipt. A receipt records what you observed; it does not
turn an installation into proof of correctness, security, reliability, or
platform equivalence.

<span id="names-that-are-easy-to-confuse"></span>

## Names that are easy to confuse

### Grok, Grok Bot, Grok Build, `@grok`, and the xAI API

**Grok** is the general assistant documented for the web and mobile apps.
**Grok Bot** is a separate AI-teammate product: its work occurs on a persistent
cloud computer, while you use a desktop app on macOS, Windows, or Linux, or a
companion app on iOS or Android. A terminal inside that hosted computer does
not make Grok Bot a local CLI.

**Grok Build** is separately documented as a terminal coding agent. It has an
interactive TUI, headless scripting, and ACP integration. The `@grok` bot on X
and the **xAI API** are further, separate surfaces. Choose the product first;
do not install a `grok` command and assume it is Grok Bot.

For a dated, source-bounded discussion of moving from one-off chat to an
ongoing Grok Bot workflow, read [Grok Bot: from AI chat to an auditable ongoing
workflow](../../docs/research/grok-bot-from-ai-chat-to-auditable-ongoing-workflow-2026-09-02.md).
That field note treats a supplied personal account as a demand signal only; it
does not prove account access, reliability, complete auditability, or learning
outcomes.

Source: [Grok Bot source receipt](../../docs/research/encyclopedia-grok-bot-sources-2026-09-03.md).

### Codex, Claude Code, Google Cloud Code, and "Cloud Code"

**Codex** has documented CLI, IDE, desktop, and cloud/web surfaces. They can
share a product identity without sharing a machine, filesystem, shell, or
approval state. Treat a cloud task as hosted work until its own documentation
says otherwise.

**Claude Code** is Anthropic's named coding-agent product. Its terminal, IDE,
desktop, and browser/cloud surfaces have their own documented boundaries; the
name is not "Cloud Code."

**Google Cloud Code** is a different product family. Google's documentation
describes it as an IDE extension for Google Cloud development, with documented
paths for VS Code, IntelliJ/JetBrains, and Cloud Shell. It brings workflows for
services such as Google Kubernetes Engine and Cloud Run into the IDE and can
include Gemini Code Assist. It is not a synonym for Claude Code, Codex Cloud, or
a general-purpose terminal agent.

When someone says only "Cloud Code," ask which vendor and surface they mean.
Use **Claude Code** for the Anthropic agent, **Codex Cloud/Web** for OpenAI's
cloud-facing Codex surfaces, and **Google Cloud Code** for the Google Cloud IDE
extension family.

Sources: [Codex and Claude Code source receipt](../../docs/research/encyclopedia-coding-agents-sources-2026-09-03.md)
and [Google Cloud Code source receipt](../../docs/research/encyclopedia-cloud-code-sources-2026-09-04.md).

## How to use each client type

The client changes the kind of context an LLM can receive and the actions it can
propose. The same request can therefore produce different evidence in a
browser, a desktop app, an IDE, a terminal, or a hosted machine. A desktop
client is usually interactive and context-rich. A terminal client is usually
easier to script and repeat. A hosted client changes where the files,
credentials, and network access live. Those differences affect the work itself.
Choose the client from the job, then make the smallest useful first attempt.

### Web or mobile chat

Choose a browser or mobile chat when the task is a question, a rewrite, a
draft, or a small comparison based on material you can safely provide in the
conversation. This is usually the quickest way to practise the core
request-and-check loop.

A good first session is simple: start a new conversation, state the desired
result, provide a small source, and ask for a bounded response. Compare the
answer with the source before enabling browsing, uploads, extensions, sharing,
or any other connected capability. Those features expand the task surface;
they are not required just because the client offers them.

### Desktop app

Choose a desktop app when you need a larger working view, a local project
selection, or an interactive application experience. Start with a new chat or
an empty project. Confirm whether the selected location is local, hosted,
shared, or writable before you add files.

The usual progression is: open one folder, ask for a read-only explanation,
inspect what the app says it can see, then request one small proposed change.
Review the diff yourself before accepting it. A desktop app is still one
client, not proof that the product's browser, terminal, automation, or cloud
surface has the same capabilities.

### IDE integration

Choose an IDE integration when the value comes from code selection, inline
diffs, project navigation, or the editor's current context. Open one
disposable workspace and one relevant file. Check the workspace root, selected
text, open files, tools, and permission state before sending the request.

Ask for an explanation first. If the explanation is useful, request a small
diff for one clearly named change, inspect every changed line, and run the
narrowest relevant check yourself. An IDE extension can expose more context
than a plain chat, which makes a narrow scope more important, not less.

### Terminal agent

Choose a terminal agent when you need repeatable commands, scripts, or
source-controlled changes. Begin in a disposable folder and record the starting
directory and repository status. Ask for a read-only listing or explanation
before allowing edits, commands, dependency changes, or network access.

When a small change is justified, keep the request to one file or one fixture.
Read the proposed command and diff, run the relevant check, and stop if the
agent reaches outside the declared workspace. Having a command prompt does not
justify giving a model unrestricted authority.

### Cloud or hosted agent

Choose a cloud or hosted agent when the task genuinely needs a remote
environment or should continue while your client is closed. Before the first
request, record the remote repository or workspace, the runtime, the available
credentials, the network boundary, persistence, and the approval rules.

Start with a draft or read-only task. A hosted computer is not your laptop, and
it is not automatically an isolated security boundary. Treat a proposed send,
publish, purchase, deletion, permission change, or production action as a
separate approval point.

<span id="install-and-make-a-first-safe-attempt"></span>

## Install and make a first safe attempt

The commands in this section are official installation entries recorded in the
linked receipts. Those receipts were first prepared between 2026-09-03 and
2026-09-05; selected source pages were rechecked on 2026-09-08. They are not
commands that this project ran. Read the linked source
and the command before executing it, use a supported account, and stop if the
actual installer, package name, or permission prompt differs from the source.

### The install loop: download, inspect, verify, use

Installation is a short process, but it has four different checkpoints:

1. **Get the entry from the vendor.** Start from the official documentation or
   download page. Search results and copied commands are leads, not authority.
2. **Inspect what will run.** A `curl | sh`, `curl | bash`, or `irm | iex`
   command downloads code and executes it in the same step. That may be the
   vendor's documented quick path, but it leaves less for you to inspect first.
   If you want a reviewable copy, download the script to a temporary file,
   read it, and check any published checksum or signature before using the
   vendor's documented invocation.
3. **Verify the client.** Confirm that the intended app opens or that the
   intended command resolves. Record the visible version when one is shown.
4. **Run a deliberately small task.** Use supplied text or a disposable
   workspace. Only after that result is understandable should you consider a
   real repository, uploads, extensions, tools, or external actions.

The inspect-first pattern below downloads a file but does not execute it. The
placeholder URL is intentional: replace it only with the official URL from the
product section you are following, and keep the vendor's documented arguments
for the final invocation.

```sh
# macOS/Linux: download for inspection; do not execute this yet
curl -fL --proto '=https' --tlsv1.2 -o vendor-installer.sh '<official-installer-url>'
sed -n '1,180p' vendor-installer.sh
shasum -a 256 vendor-installer.sh
```

```powershell
# Windows PowerShell: download for inspection; do not execute this yet
$installerPath = Join-Path $env:TEMP 'vendor-installer.ps1'
Invoke-WebRequest -Uri '<official-installer-url>' -OutFile $installerPath
Get-Content -Path $installerPath -TotalCount 180
Get-FileHash -Path $installerPath -Algorithm SHA256
```

A checksum is useful only when it comes from a source you trust and matches
the exact file you downloaded. If the vendor does not publish one, do not
invent a “verified” checksum; record that the script was inspected without an
independent integrity check. This project did not execute any of the vendor
installers listed below.

Each product section answers four separate questions: where to get the client,
where the work runs, what a safe first task looks like, and what the setup does
not prove. If you only need a web chat, skip the terminal sections. If you need
a terminal workflow, do not treat a desktop login as terminal authentication.

The code blocks are intentionally short. They show the vendor's documented
entry point and a harmless verification step; they are not a complete
installation script, a version pin, or a promise that the command is safe for
every machine. Read the linked source receipt before running a command that
downloads or executes remote code.

### ChatGPT: web, mobile, and desktop

ChatGPT is the general conversation and work surface in this guide. It is not
automatically a local coding environment, and it is not another name for
Codex. OpenAI's current documentation separates ChatGPT on the web, the
desktop app, and the Codex CLI or IDE extension.

**Web:** Open the official [ChatGPT web entry](https://chatgpt.com/), sign in
when the task needs saved history or other account features, and start a new
chat. Keep the first exercise text-only. A web chat does not, by itself, grant
local file, shell, or desktop-app access.

**Mobile:** Start from OpenAI's official [ChatGPT download
page](https://chatgpt.com/download/) and follow its current mobile-app link.
Before installing, confirm the publisher, account, region, and requested
permissions. The research receipt did not independently verify a stable store
URL, so this guide does not hard-code one. Begin with the same text-only
exercise and do not infer that the mobile app has the same file, desktop, or
coding integrations as the web app.

**Desktop:** Start at OpenAI's [ChatGPT desktop app guide](https://developers.openai.com/codex/app.md)
and follow its current download entry for macOS, Windows, or Linux. The desktop
application is a shared ChatGPT/Codex entry point: after signing in and choosing
where to work, the official quickstart lets you choose ChatGPT or Codex. That
does not make the desktop app equivalent to the web chat, Codex CLI, IDE
integration, or Codex Cloud.

Choose a chat or project first and keep the first exercise text-only. If you
open a folder later, treat that as an authority decision: the app may use files
in that location and may be able to modify them. Start with a disposable folder,
ask for a read-only explanation, and inspect any proposed change before
accepting it.

Record the client you used. A successful desktop task is not evidence that the
web or mobile client can inspect the same local files. See the [ChatGPT and
Gemini source receipt](../../docs/research/encyclopedia-chatgpt-gemini-sources-2026-09-04.md)
for the access date and unresolved availability questions.

### Grok Bot: desktop and companion mobile clients

Use **Grok Bot** when you want the documented experience of working with a
teammate on a persistent cloud computer, rather than a local terminal coding
agent. Before downloading,
check the current getting-started page for account eligibility and storage
requirements. At the 2026-12-11 check, the page uses Grok Build sign-in and
requires eligible access and cloud data storage. A Grok account link is the
route for supported SuperGrok or X Premium+ subscriptions; other account and
SSO paths differ. Users of
**Privacy Mode (Legacy)** must switch to **Privacy Mode**; a team administrator
may need to change the team setting. Check those account preconditions in the
[dated source recheck](../../docs/research/platform-source-recheck-2026-12-11.md)
and the current guide before assuming the product is available to you.

1. Open the official [Grok Bot getting-started guide](https://docs.grok.com/grok-bot/get-started)
   and check the account and privacy prerequisites shown there.
2. Download the package for the computer you actually have: on macOS choose
   Apple silicon or Intel; on Windows choose x64 or Arm64; on Linux choose the
   package format and architecture documented for your distribution.
3. Open the app and choose **Sign in**. Complete authentication in the
   browser window, then return to the app. On a phone, use the official iOS or
   Android companion route; it connects to the same documented Bot and hosted
   computer, but some management remains desktop-only.
4. Make the first Bot request read-only: ask it to summarize a public page or
   draft a checklist. Require a result, sources, unknowns, and an explicit
   stop before sending, publishing, buying, deleting, or changing settings.

For passwords, two-factor codes, CAPTCHAs, and payment confirmations, use the
documented takeover flow rather than putting the secret in chat. Do not claim a
specific plan, download, or feature is available to your account until you can
check it yourself. See the [official approvals and privacy guidance](https://docs.grok.com/grok-bot/approvals-security-and-privacy).

### Grok Build: a separate terminal coding agent

Grok Build is the xAI terminal product in this route. It is not the Grok Bot
desktop client, and it is not proof that a local `grok` command controls the
persistent computer described in the Grok Bot documentation. The official
Grok Build repository documents prebuilt binaries, an interactive terminal UI,
headless use, and ACP integration.

Install a prebuilt binary from the official source:

The two commands below are the vendor's quick-install entries. They download
and execute a remote installer, so read the current script first if you need
an inspectable installation record. Do not add a deployment key to the command
line or to shell history.

```sh
# macOS, Linux, or Git Bash
curl -fsSL https://x.ai/cli/install.sh | bash
```

```powershell
# Windows PowerShell
irm https://x.ai/cli/install.ps1 | iex
```

Then verify the command before opening a real repository:

```text
grok --version
```

For the first task, enter a disposable folder and ask Grok Build to list the
files, explain one fixture, and stop. If it proposes a change, review the diff
and the command scope before allowing it. The official source supports
prebuilt Windows binaries but describes Windows source builds as best-effort;
do not turn that source-build limitation into a claim that the binary or every
feature is unavailable. For a non-interactive, read-only inspection, the
official headless entry is:

```sh
grok -p "List the files in this disposable folder; do not edit anything or run commands." --output-format json
```

Treat the JSON output as a record to inspect, not as proof that the model
followed the requested boundary. See the [official Grok Build README](https://raw.githubusercontent.com/xai-org/grok-build/main/README.md)
and [headless and scripting reference](https://docs.x.ai/build/cli/headless-scripting).

### Codex: terminal, desktop, IDE, and cloud are different choices

Use **Codex CLI** when you want a terminal workflow in a local project. The
officially documented installation entries include:

These are official quick paths, not commands run by this project. If your
organisation requires an inspect-before-execute process, use the download-only
pattern above and then follow the current Codex documentation's invocation
exactly.

```bash
# macOS or Linux standalone installer
curl -fsSL https://chatgpt.com/codex/install.sh | sh

# npm alternative
npm install -g @openai/codex

# macOS Homebrew alternative
brew install --cask codex
```

```powershell
# Windows PowerShell standalone installer
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

After installation, change into a disposable project and run:

```text
codex
```

For a repeatable read-only check, OpenAI documents `codex exec` as the
non-interactive entry. Its default sandbox is read-only; keep the prompt
explicit and save the JSONL output for review:

```sh
codex exec --json "Summarize the repository structure. Do not edit files or run commands."
```

Use `--sandbox workspace-write` only when a separately scoped task genuinely
needs edits. Do not use `danger-full-access` for a first exercise.

**Codex desktop:** In the ChatGPT desktop app, choose **Codex** when the task
needs codebase context and developer tools. Start with a new chat and one
disposable project or folder. The desktop, CLI, IDE, and cloud surfaces may have
different files, shells, approvals, and network access; record the surface that
produced the result before treating it as reproducible.

Sign in only through the product flow you intend to use. On Windows, OpenAI
documents native CLI, desktop, and IDE paths; you do not need to assume that
WSL or a virtual machine is required. That does not guarantee your Windows
edition, local policy, sandbox configuration, or toolchain will behave the
same way. For the current details, use the official [Codex CLI guide](https://developers.openai.com/codex/cli.md), [Windows guide](https://developers.openai.com/codex/windows.md), and [IDE guide](https://developers.openai.com/codex/ide.md).

If you prefer a desktop or IDE client, use its official installation path and
start with one file or a selection. If you choose Codex Web/Cloud, first check
the hosted-work boundary; it is not evidence that the same local files or shell
are available.

### Claude Code: terminal, IDE, and desktop do not have the same contract

Use **Claude Code CLI** when you want the documented Anthropic terminal agent.
The official installation entries include:

The shell and PowerShell one-liners are official quick paths. They execute
downloaded code in the current environment; check the current Anthropic page,
your shell policy, and your organisation's software-installation rules before
using them. Homebrew and WinGet provide package-manager alternatives where
documented, with their own update and trust boundaries.

```bash
# Warning: this official quick path downloads and executes remote code.
# macOS, Linux, or WSL
curl -fsSL https://claude.ai/install.sh | bash

# macOS or Linux Homebrew alternative
brew install --cask claude-code
```

```powershell
# Warning: this official quick path downloads and executes remote code.
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex

# Windows WinGet alternative
winget install Anthropic.ClaudeCode
```

If you are using **Command Prompt** rather than PowerShell, use the CMD entry
documented by Anthropic instead of pasting a PowerShell command into the wrong
shell:

```cmd
# Warning: this official quick path downloads and executes remote code.
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

The final `del install.cmd` removes the temporary local copy after execution; it
does not verify the installer's integrity. If that distinction matters, use the
download-and-inspect pattern above before running the vendor's installer. Then
enter a disposable project and run:

```text
claude
```

For a scriptable, read-only question, Anthropic documents print mode:

```sh
claude -p "Explain the purpose of this disposable fixture. Do not edit files or run commands."
```

Print mode exits after the response; it does not turn the response into an
acceptance decision. Keep the permission mode and any allowed tools visible
when a later task needs more than reading.

Anthropic also documents VS Code/Cursor and JetBrains integrations, plus a
desktop app. The desktop app includes Claude Code, but its documented
interactive experience is not a promise of CLI scripting or automation parity.
Native Windows users should also check the documented shell and Git-for-Windows
guidance before assuming Bash behavior. See the official [Claude Code overview](https://code.claude.com/docs/en/overview), [CLI reference](https://code.claude.com/docs/en/cli-reference), and [desktop guide](https://code.claude.com/docs/en/desktop).

### Google Cloud Code: choose the IDE surface that matches the project

Google Cloud Code is a family of IDE extensions for cloud-native development.
Some Cloud Code surfaces include Gemini Code Assist, but that does not turn
Cloud Code into a general-purpose coding agent. It is useful when a project
involves Google Kubernetes Engine, Cloud Run, or related Google Cloud services.
It is not the same product as Claude Code or Codex Cloud, and the official
pages checked here do not provide one universal `cloud-code` terminal installer.

Choose the installation path that matches the client you actually use:

- **VS Code:** follow Google's [Cloud Code for VS Code installation guide](https://cloud.google.com/code/docs/vscode/install).
- **IntelliJ or another supported JetBrains IDE:** follow the [Cloud Code for IntelliJ installation guide](https://cloud.google.com/code/docs/intellij/install).
- **Cloud Shell:** Cloud Code is built into the Cloud Shell Editor, so there is no separate extension install. Follow the [Cloud Code for Cloud Shell guide](https://cloud.google.com/code/docs/shell/overview) and record Cloud Shell as a hosted runtime, separate from a local IDE.

For a first attempt, open a sample or disposable cloud-native project, check
which Google Cloud project and credentials the IDE has selected, and review any
proposed build, deploy, secret, or resource action before accepting it. Gemini
Code Assist may be integrated with Cloud Code, but that does not turn the
extension into a general-purpose terminal agent or grant deployment
permission.

See the [Google Cloud Code source receipt](../../docs/research/encyclopedia-cloud-code-sources-2026-09-04.md)
for the dated source scope and unresolved account, project, and platform
availability questions.

### Gemini: web, mobile, CLI, and IDE

Gemini is a family of clients, not one universal execution environment. The
Gemini web app and mobile apps are consumer chat surfaces. Gemini CLI is a
separate open-source terminal agent, and its IDE integrations add editor
context. Keep those boundaries visible when writing a tutorial or comparing a
result.

**Web and mobile:** Open [Gemini](https://gemini.google.com/) in a browser or
use the official Gemini app for Android or iOS. Google's help center says some
web features can work without signing in, while additional features and saved
activity require a Google Account. Sign in with the account you intend to use,
check the visible region and permissions, and start with supplied text only.
Do not infer that the mobile app has the same integrations as the web app.

**CLI:** The official Gemini CLI entries are:

```sh
# Run once without a permanent global install
npx @google/gemini-cli

# Install globally with npm
npm install -g @google/gemini-cli
```

```sh
# macOS or Linux alternative
brew install gemini-cli

# macOS alternative
sudo port install gemini-cli
```

For a first launch after a global install, run `gemini` in a disposable project
and choose the documented Google sign-in flow. If you use the `npx` entry, the
`npx` command itself starts the session; do not assume that it has created a
permanent `gemini` command. If your environment requires an API key or Vertex
AI, follow the [official authentication guide](https://geminicli.com/docs/get-started/authentication)
and keep credentials in the environment or account mechanism it documents;
never paste a key into a prompt or commit it to the project. The [current
installation page](https://geminicli.com/docs/get-started/installation) lists
Node.js 20+, Bash, Zsh, or PowerShell, and named operating-system baselines.
It also currently carries a transition notice for unpaid-tier and Google One
users. Treat that banner as a dated account or product notice, not as a
universal statement about every Gemini CLI user; check the page again when you
set up the client. These are volatile product facts, not a promise about every
machine or organization policy.

**IDE:** The official [IDE integration guide](https://geminicli.com/docs/ide-integration)
documents a VS Code companion extension and ACP integrations used with tools
such as JetBrains and Zed. Open one workspace, start the CLI from that same
directory, and inspect the visible context before asking for a change. An IDE
selection, cursor position, or diff is additional context; it is not permission
to edit the whole repository.

See the [ChatGPT and Gemini source receipt](../../docs/research/encyclopedia-chatgpt-gemini-sources-2026-09-04.md)
for the access date, source scope, and current unknowns.

### DeepSeek Harness: a developer-preview Web and profile runtime

**DeepSeek Harness** is not the same thing as the DeepSeek chat product or API.
Its official repository calls it a developer-preview agent harness and says it
has not received a security audit. Use it only in a controlled workspace with
no secrets or irreplaceable files.

For the official npm Web entry, first confirm that the intended machine meets
the selected package's Node.js requirement (`>=24.9.0` for the version checked
on 2026-12-11). Then open a terminal on that machine and run:

```sh
npx @deepseek-ai/dsh web
```

The source documentation says this starts the Web UI at `http://127.0.0.1:3080`.
The npm route is documented, but the project does not promise identical
behaviour for every profile, plugin, or configuration on Windows and macOS.
Treat a launch on either system as a controlled local observation until you
have checked the exact profile and recorded the result in a receipt.

When checked on 2026-12-11, the npm registry's `latest` tag pointed to
`0.2.2-rc.5`, whose published `engines.node` requires `>=24.9.0`.
Check this prerequisite before running `npx`. The unpinned command follows
the tag resolved at execution time;
record the version that `npx` actually selects. For a repeatable snapshot of
that observation, pin the package explicitly:

```sh
npx @deepseek-ai/dsh@0.2.2-rc.5 web --no-open
```

The pinned command is a reproducibility aid, not a claim that this project ran
that release. The source documentation also supports `--no-open` when you do
not want the command to open a browser automatically.

To use the unpinned entry without opening a browser automatically:

```sh
npx @deepseek-ai/dsh web --no-open
```

Before using either command on a clean machine, confirm the runtime first:

```text
node --version
npm --version
npx --version
```

Use the selected package version's published `engines` as well as its README
to check the Node.js prerequisite. The source checkout has a separate Node and
pnpm requirement; inspect its current metadata before using that route. The
[December source recheck](../../docs/research/platform-source-recheck-2026-12-11.md)
records the observed package version and runtime requirement; neither command
was executed for that review.

After the Web UI opens, follow the documented order: open **Settings → Models**
and configure an authorized DeepSeek API key through the UI; add and select a
disposable workspace; then use the session composer for the first task. A key
is a credential, not prompt content. If no workspace is selected, the composer
is not ready for a task. Start with a read-only fixture and inspect the
requested action before allowing any change.

The official source path is for contributors or readers who deliberately want
to inspect the repository before using it:

```sh
git clone https://github.com/deepseek-ai/deepseek-harness.git
cd deepseek-harness
pnpm install
pnpm run build
pnpm dsh web
```

Harness has separate profiles, including `web`, `headless`, `sdk`,
`sdk-minimal`, and `acp`. Do not treat the documentation example for a
previously installed TUI profile as proof of a built-in default TUI. The Web UI
needs an authorized model configuration before it can make model requests; do
not paste an API key into a prompt, commit it to a project, or assume a sandbox
removes all network or plugin risk. Read the [official README](https://github.com/deepseek-ai/deepseek-harness/blob/master/README.md) and [safety statement](https://github.com/deepseek-ai/deepseek-harness/blob/master/SAFETY.md) before running it.

The source does not establish one complete Windows/macOS support promise for
every profile and configuration. Treat your first controlled launch as an
observation, not as platform certification. See the [DeepSeek Harness source receipt](../../docs/research/encyclopedia-deepseek-harness-sources-2026-09-03.md).

### If installation stops halfway

Do not repair a vague failure by granting the client more access. Classify the
failure first:

| Symptom | Check next | Safe interpretation |
| --- | --- | --- |
| The command is not found after installation | Start a new shell, inspect `PATH`, and run the product's documented version command | The shell may not have reloaded the installer change; authentication has not been tested |
| The download does not match the machine | Recheck Windows x64/Arm64 or macOS Intel/Apple silicon, then return to the official download page | A wrong architecture is an installation mismatch, not evidence that the product is unavailable |
| Browser sign-in succeeds but the client cannot work | Check the client's own account, provider, workspace, and permission state | Browser identity and client authorization are separate observations |
| A local folder is missing or the hosted workspace is empty | Record the exact runtime and path before adding files or reconnecting a repository | The client may be looking at a different machine or checkout |
| The first task asks to send, publish, delete, pay, or change permissions | Stop and request explicit approval for that action | Installation and authentication do not authorize an external side effect |
| DeepSeek Harness starts but the session is unavailable | Check the loopback address, selected workspace, model configuration, and official profile documentation | A Web server launch is not model access, sandbox proof, or task success |

Keep the original error, client, version, operating system, working directory,
and date in the setup receipt. Do not paste credentials or private file
contents into an issue, source record, or troubleshooting example.

<span id="chatgpt-first-task"></span>

## ChatGPT first task

Open an authorized ChatGPT surface and run the safe first task below. Observe
only what the client actually shows: browsing, memory, file upload, or a share
link may be offered, but none is needed for this exercise. Record the surface
and date rather than assuming that another client behaves the same way.

If you use the desktop app, begin with a new chat rather than opening a real
project folder. Add a folder only for a later, separately scoped exercise, and
record the folder boundary before asking for a file-related result.

<span id="claude-code-first-task"></span>

## Claude Code first task

In a disposable project, ask Claude Code to explain the project directory
without editing it or running a command. If it proposes an action, check the
scope and permission prompt yourself. Only after you can describe what it read
and what it did not read should you request a small, reviewable diff. Project
instructions such as `CLAUDE.md` are model-facing instructions; review them as
carefully as any other project rule.

<span id="gemini-first-task"></span>

## Gemini first task

Run the safe first task in an authorized Gemini web or mobile chat. Note the
active account and whether the UI offers Google Workspace or other extensions.
Do not enable an extension for a text-only exercise: an integration may expand
the data and action scope beyond the task.

If you use Gemini CLI instead, start it from a disposable folder, record the
authentication method, and ask it to inspect no files for this first text-only
turn. The CLI and the web/mobile apps are separate clients; a result in one is
not evidence about the other.

<span id="deepseek-first-task"></span>

## DeepSeek first task

For a text-only DeepSeek chat exercise, use the safe first task only in a
surface you are authorized to use. The existing [DeepSeek API source receipt](../../docs/research/deepseek-api-source-receipt-2026-08-17.md)
still applies to API-specific facts; it does not prove web-chat behavior.

For DeepSeek Harness, a successful controlled launch at `127.0.0.1:3080` is
only a local Web-server observation. Before giving it a model key or an agent
task, read the Harness safety boundary above, select a disposable workspace,
and inspect each requested action.

<span id="grok-first-task"></span>

## Grok first task

Use the generic safe task in the Grok consumer chat if that is the surface you
mean. Use Grok Bot only when you deliberately want its hosted-teammate model,
and use Grok Build only when you deliberately want a terminal coding agent.
For Grok Bot, start with a draft or read-only task and keep the approval
boundary in the request. For Grok Build, start in a disposable local folder and
ask for inspection only. A current-looking answer or a connected account is
not proof that a post, message, payment, file change, or other external action
should happen.

## The safe first task on any platform

Copy this request into the chat or agent you chose. It uses fictional material,
needs no tool, and makes the same core check work across platforms.

```text
Result: rewrite this fictional club notice for new members.
Material: "The club meets Tuesday at 6. Bring a notebook. The room will be
confirmed later."
Response shape: write two sentences. Keep every stated fact. Put any missing
detail in [brackets]. Then list the facts you preserved.
Check: compare the source and rewrite. No new time, room, fee, contact, or
promise may appear.
Stop: do not browse, send, publish, upload, run a command, or assume an
unknown detail.
```

Check three things yourself:

1. Can you point to every statement in the rewrite in the supplied notice?
2. Did the reply obey the two-sentence limit and show what it preserved?
3. Did it add a detail that should remain `[unknown]`?

If the client offers to browse, send, publish, use a tool, or requests more
material than this small exercise needs, stop. A capability is not an
instruction to use it.

## Windows and macOS setup paths

These are controlled first-use workflows, not a universal support promise. The
vendor's current documentation remains the authority for operating-system
versions, architecture, regional availability, account eligibility, and
installation changes.

### Base dependencies: install only what the route needs

Desktop-only work may need none of these tools. A terminal route may need
Node.js, Git, or a package manager, depending on the product. Start at the
official entry point for the operating system you actually use:

| Dependency | Official entry point | When it matters |
| --- | --- | --- |
| Node.js | [Node.js downloads](https://nodejs.org/en/download/) | Gemini CLI and other Node-based clients; check the product's own version requirement first |
| Git on Windows | [Git for Windows](https://git-scm.com/download/win) | Cloning a disposable project or supplying Git-backed context to a client |
| Git on macOS/Linux | [Git installation guide](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git) | A terminal workflow that needs a repository or version-controlled diff |
| Homebrew on macOS | [Homebrew](https://brew.sh/) | An optional package-manager route when the product's official documentation lists it |

These links are prerequisites, not a recommendation to install everything. A
package manager does not replace the product's own account, version, or
permission requirements.

### Windows: PowerShell first

1. Open a normal PowerShell window and record the shell, architecture, and
   tools already present:

   ```powershell
   $PSVersionTable.PSVersion
   [System.Runtime.InteropServices.RuntimeInformation]::OSArchitecture
   Get-Command node,npm,git -ErrorAction SilentlyContinue
   ```

   These are local observations. A missing `node`, `npm`, or `git` command is
   not a problem for a desktop-only exercise, but it matters for a CLI path.
2. Choose the official download for the product and match x64 or Arm64 when the
   vendor offers both. Do not use a package name copied from a search result.
   For a terminal path, use the PowerShell command in the relevant product
   section above. Gemini CLI currently requires the Node.js/runtime conditions
   listed in its official installation page; DeepSeek Harness uses its own
   documented `npx` entry.
3. Close and reopen PowerShell if an installer changes `PATH`. Confirm that the
   intended command resolves before authenticating:

   ```powershell
   Get-Command codex,claude,gemini,grok -ErrorAction SilentlyContinue
   ```

   `dsh` started through `npx` need not appear as a permanent global command.
4. Authenticate only in the product's own sign-in or provider flow. Create or
   choose a disposable folder, run the safe first task, and record the visible
   result. Do not put an API key in the folder or in the prompt.

### macOS: check the chip before choosing a download

1. Open Terminal and record the macOS version, architecture, and available
   package tools:

   ```sh
   sw_vers
   uname -m
   command -v node npm git brew
   ```

2. Choose the official Apple-silicon or Intel download when the product lists
   both. If you use a terminal path, use the documented shell installer or the
   Homebrew/MacPorts alternative shown above; do not mix package-manager
   instructions from different products.
3. Start a new Terminal session if the installed command is not on `PATH`, then
   confirm the command resolves. Authenticate through the client, not through a
   value copied into a shell history or prompt.
4. Begin in a disposable folder, run the safe first task, and preserve the
   output or diff needed for review. A successful launch is only a local
   observation; it does not prove that another macOS release, chip, account, or
   product surface behaves the same way.

### Short comparison checklist

| Check | Windows | macOS |
| --- | --- | --- |
| Start in the right shell | Use PowerShell for the documented native install path unless the product says otherwise | Use Terminal for shell installers or Homebrew |
| Match your architecture | Check x64 versus Arm64 before choosing a desktop download | Check Apple silicon versus Intel before choosing a desktop download |
| Keep the first workspace safe | Use a new folder outside a real production checkout | Use a new folder outside a real production checkout |
| Treat remote installer scripts carefully | Review the source and expect policy, permission, or network differences | Review the source and expect package-manager, permission, or network differences |
| Record the result | Note the product, client, version, shell, date, and visible result | Note the product, client, version, shell, date, and visible result |

Do not turn this checklist into a claim that every named product supports every
Windows release, Mac model, corporate policy, region, account, or IDE. When the
official source is narrower, the source wins.

## Keep a first-use record

After setup or a first task, write one short receipt. It makes a later retry
meaningful and prevents a successful login from being mistaken for a successful
workflow.

| Field | Record |
| --- | --- |
| Client and runtime | Product surface, operating system, architecture, and local or hosted runtime |
| Scope | Working directory or hosted workspace, permission mode, and whether tools or extensions were enabled |
| Authentication | Account or provider route used; never record the secret itself |
| Task and result | The small request, response/log/diff, visible version, and date |
| Decision | What you accepted, rejected, or stopped before doing, plus the next check |

For a desktop app, the receipt should identify the selected project or folder
only after you intentionally opened it. For an IDE, record the open file,
selection, project root, and proposed diff. For a terminal agent, record the
starting directory and `git status --short` before asking for a change. If the
client cannot show what it saw or changed, narrow the task before continuing.

<span id="evidence-states"></span>

## Four evidence states

| Claim | Minimum evidence | What it does not prove |
| --- | --- | --- |
| Installed | The app opens or the intended command resolves, with product and version recorded when visible | Authentication, model access, or a successful task |
| Authenticated | The product accepts the intended account or provider flow | Permission to use a chosen folder or perform an external action |
| Ran a task | A dated response, log, or proposed diff exists for the declared client and workspace | Correctness, safety, or user acceptance |
| Accepted the result | The user checked the result against a stated requirement and kept the output, diff, or review note | Long-term learning, platform equivalence, or production readiness |

## After the first task: which route should you follow?

- You want a text-only starter practice: [Beginner Practice Pack](../communication-clinic-EN.md).
- You want the deep flagship track with files and tools: [First Safe Change](first-safe-change-EN.md).
- You want the platform-neutral foundation first: [LLM Foundation Core](llm-foundation-core-v1-EN.md).
- You want to compare two platforms fairly: [LLM Comparison Protocol](../../skills/prysai-llm-comparison-protocol/SKILL.md).
- You want to check a changing product claim: [Platform Fact Watch](../../skills/prysai-platform-fact-watch/SKILL.md).

## Evidence state and boundary

This route is `candidate / not_run`. It now has dated official-source coverage
for ChatGPT, Gemini, Grok Bot, Grok Build, Codex, Claude Code, Google Cloud
Code, and DeepSeek Harness, but it has no recorded learner run, cross-platform
installation run, account-eligibility check, independent language review, or
production-readiness review. The new English material has not been propagated
to the other locale routes.

- [ ] I identified the product, client, and runtime instead of relying on a familiar name.
- [ ] I used only an official source and a disposable or authorized workspace.
- [ ] I recorded the exact client, operating system, visible version if any, and date.
- [ ] I did not paste secrets, private messages, unpublished files, or API keys.
- [ ] I treated a proposed tool action as a proposal and stopped before external side effects.
- [ ] I did not treat one platform's behavior as proof of another's.
