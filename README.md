<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="QA Engineer Agent: Run a proof plan step by step with evidence anyone can check. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# QA Engineer Agent: AI QA testing agent

<h3>Check your new feature on staging and get a record anyone can verify.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.3.0" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/qa-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: defects found on a new invite form, then a test that fails on the old code and a cleanup that leaves nothing behind." width="100%"></picture></p>

</div>

**QA Engineer Agent** is a free, open-source AI agent skill. It runs a proof plan step by step against a real environment, keeps evidence lines anyone can verify, writes regression tests and verifies cleanup. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A plan when none is given</h3>

<img align="right" src="assets/row-1.svg" alt="A plan when none is given: quoted from the worked example" width="470">

With no plan it writes a short one, lists the data it will create and shows it to you before it runs anything.

<br clear="all">

<h3>Real pages at phone width</h3>

<img align="right" src="assets/row-2.svg" alt="Real pages at phone width: quoted from the worked example" width="470">

It loads each page cold at a phone width and boxes the problem on a screenshot, such as a clipped button.

<br clear="all">

<h3>Twenty minutes of exploring</h3>

<img align="right" src="assets/row-3.svg" alt="Twenty minutes of exploring: quoted from the worked example" width="470">

A timed exploratory pass works from a written charter and logs what it found as numbered bugs.

<br clear="all">

<h3>A test that fails first</h3>

<img align="right" src="assets/row-4.svg" alt="A test that fails first: quoted from the worked example" width="470">

The regression test is shown failing on the old commit before anyone fixes the code.

<br clear="all">

**What it won't do:** judging whether a release is ready (use the [QA Lead Agent](https://github.com/bhaweshtibrewal/qa-lead-agent)) or fixing the product code (use the [Backend Engineer Agent](https://github.com/bhaweshtibrewal/backend-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The skill gives the agent a QA engineer's run discipline:

1. **Pre-flight.** Every check true before anything is written, or stop.
2. **Run.** Steps in order, UTC times, one evidence line per result, headless shots.
3. **Clean up.** Run cleanup and prove created data is gone and kept data is unchanged.
4. **Record.** One section per step anyone can verify.
5. **Regression tests.** Fail first, then pass, with counts.
6. **Triage.** Rerun a full-suite failure alone before judging it.
7. **No plan given.** Writes a minimal plan, shows it, then runs it.
8. **Real-browser checks.** Cold load, a forced script error and two phone widths, with boxed screenshots.
9. **Exploratory and accessibility passes.** A 20-minute charter session and a keyboard-only walk.
10. **Browser and timing traps.** Ready signals instead of network idle, clipboard-read copy tests, device emulation
    for phones and a pinned clock.
11. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/qa-engineer-agent.md`, detects what it can and
    asks at most 5 questions with defaults (never a secret, never over your edits).

The `references/` folder holds the run checklist with a filled record, a guide to writing regression tests, real-browser
checks, the exploratory and accessibility passes and one worked example.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/qa-engineer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add qa-engineer -- npx -y bhaweshtibrewal-crew --only qa-engineer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/qa-engineer-agent.md` (this role's answers). If they are missing it detects what it can from your project, asks
at most 5 short questions with a default for each and shows what it will save before saving it. Say "skip" to use the
defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a secret (only the
name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/qa-engineer-agent/SKILL.md` plus 5 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the plan is clear, go ahead and say what you assumed.
- Never invent facts, numbers or quotes. Write what happened, including what failed.
- Run the plan as written. If a step cannot run, stop and report. Do not improvise a different step.
- Use only test accounts on a test domain you own. Never email or message a real person.
- Never turn off bot protection, password rules or other safeguards in production to make a test pass.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Run this proof plan against staging and write the record."
- "Take headless screenshots of each step for the record."
- "Write a regression test for this bug."
- "The full suite has two failures. Triage them."
- "Check that the cleanup removed everything the run created."

## Example prompts

```text
Run the proof plan in plans/invite-flow.md against staging. Write the record and prove cleanup.
```

```text
Users can submit the signup form twice and get two accounts. Write a regression test that fails today.
```

```text
The full suite failed on two tests in the last run. Triage them and tell me which are real.
```

```text
We shipped the new settings page to staging. There is no plan. Check it on phones too.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

QA Engineer Agent is one folder in the open Agent Skills format (`skills/qa-engineer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install qa-engineer-agent@bhaweshtibrewal` or copy `skills/qa-engineer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/qa-engineer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/qa-engineer-agent
mkdir -p ~/.agents/skills && cp -R qa-engineer-agent/skills/qa-engineer-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is QA Engineer Agent?

QA Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It runs a proof plan step by step against a real environment, keeps evidence lines anyone can verify, writes regression tests and verifies cleanup.

### Is QA Engineer Agent a Claude skill?

Yes. QA Engineer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does QA Engineer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does QA Engineer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/qa-engineer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can QA Engineer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is QA Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/qa-engineer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is QA Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install qa-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/qa-engineer-agent
/plugin install qa-engineer-agent@qa-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/qa-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/qa-engineer-agent
cp -R qa-engineer-agent/skills/qa-engineer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/qa-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/qa-engineer-agent/SKILL.md          the workflow (Agent Skills format)
skills/qa-engineer-agent/references/       playbooks, templates and checklists
skills/qa-engineer-agent/references/browser-and-timing-traps.md   reference
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/qa-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

QA Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
