<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="QA Engineer Agent: Open your page seven ways and see what breaks for a stranger. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# QA Engineer: try your product the way a stranger would

AI QA testing agent: an AI agent skill for any AI assistant or agent.

<h3>Open your page seven ways and see what breaks for a stranger.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/qa-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: a founder says the page looks good on a laptop, then the page check lists what a stranger runs into on a phone and a small laptop." width="100%"></picture></p>

</div>

**QA Engineer Agent** is a free, open-source AI agent skill. It runs a proof plan step by step against a real environment, keeps evidence lines anyone can verify, writes regression tests and verifies cleanup. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The line that costs orders comes first</h3>

<img align="right" src="assets/row-1.svg" alt="The line that costs orders comes first: quoted from the worked example" width="470">

It says what to fix before you launch and what can wait.

<br clear="all">

<h3>A plan when none is given</h3>

<img align="right" src="assets/row-2.svg" alt="A plan when none is given: quoted from the worked example" width="470">

With no plan it writes a short one, lists the data it will create and shows it to you before it runs anything.

<br clear="all">

<h3>Twenty minutes of exploring</h3>

<img align="right" src="assets/row-3.svg" alt="Twenty minutes of exploring: quoted from the worked example" width="470">

A timed exploratory pass works from a written charter and logs what it found as numbered bugs.

<br clear="all">

<h3>A test that fails first</h3>

<img align="right" src="assets/row-4.svg" alt="A test that fails first: quoted from the worked example" width="470">

The regression test is shown failing on the old commit before anyone fixes the code.

<br clear="all">

**What it won't do:** the verdict on a release in a larger team (use the [QA Lead Agent](https://github.com/bhaweshtibrewal/qa-lead-agent)) or a security test (use the [Security Engineer Agent](https://github.com/bhaweshtibrewal/security-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**"Looks good on my laptop."** On a smaller one the cookie bar lies on top of the order button. The page check opens an address
seven ways: phone, narrow, small laptop, no script, ad blocker, less motion and with its data calls failing. Then it lists what
a stranger runs into, with a boxed picture of each:

```text
$ node scripts/page_check.mjs http://127.0.0.1:8797/ --shots shots-today
  FAIL  phone     page scrolls sideways: div "Large, 36 a month" (490 px on a 390 px screen)
  FAIL  phone     dead links: /a (404); /b (404)
  FAIL  laptop    covered, cannot be pressed: [...] button.buy "Start my box" (under div.cookie "We use cookies.")
  FAIL  no script 158 of 342 characters of text can be read (46%). Hidden: "How it works"
1 page, 12 FAIL, 2 LOOK.
```

Shortened. **It needs [Playwright](https://playwright.dev/docs/intro) in your project** and never installs it. It uses the
network for the addresses you name, never clicks and never sends a form. It does not see Safari, colour contrast or what
happens after a click. To try it, serve `scripts/sample-page` with `python3 -m http.server 8797`.

1. **The page check.** Seven ways to open a page: what is cut off, covered, dead, unlabelled, too small or never shown.
2. **What each line means.** Who runs into it, the usual cause, the fix and what to repair first.
3. **A flow on staging.** A short plan to say yes to, then a run with test accounts and one evidence line for each step.
4. **Three tries nobody planned.** Twice, back in the middle and a very long name.
5. **Clean-up with proof.** Created data is gone, kept data is unchanged.
6. **Tests for bugs.** Fail first, then pass, with counts.
7. **Tests that fail now and then.** Alone or together, and why.

It writes records, pictures and tests. It never writes to a real person.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/qa-engineer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only qa-engineer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/qa-engineer-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: which pages matter most, whether there is a test account and where staging is. Skip any question, or say "reconfigure" later. No secrets are
stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/qa-engineer-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one Node script that needs Playwright, which you install yourself. It uses the network for the addresses you name. No background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. Write what happened, including what failed.
- A step that cannot run is "not tested", never "passed".
- Test accounts and addresses the user owns only. Never write to a real person, never pay with a real card.
- Never turn off a safeguard in production to make a test pass.
- No key, password, cookie, token, private link or one-time code in a record or a picture.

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
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

QA Engineer Agent is one folder in the open Agent Skills format (`skills/qa-engineer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/qa-engineer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install qa-engineer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/qa-engineer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only qa-engineer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/qa-engineer-agent
mkdir -p ~/.agents/skills && cp -R qa-engineer-agent/skills/qa-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is QA Engineer Agent?

QA Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It runs a proof plan step by step against a real environment, keeps evidence lines anyone can verify, writes regression tests and verifies cleanup.

### Does QA Engineer Agent work with my AI assistant?

Yes. QA Engineer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can QA Engineer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is QA Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/qa-engineer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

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
cp -R qa-engineer-agent/skills/qa-engineer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/qa-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/qa-engineer-agent/SKILL.md          the workflow (Agent Skills format)
skills/qa-engineer-agent/references/       tables, templates and the worked example
skills/qa-engineer-agent/scripts/          the scripts the skill runs
tests/                            plain-assert tests (python3 tests/run_all.py)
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
python3 tests/run_all.py   # browser tests need Playwright, else they say SKIPPED
pip install skills-ref && agentskills validate skills/qa-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/qa-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=QA%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/qa-engineer-agent/edit/main/skills/qa-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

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
