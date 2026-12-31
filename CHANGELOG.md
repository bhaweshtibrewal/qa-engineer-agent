# Changelog

All notable changes to QA engineer are listed here. Versions follow semantic versioning.

## v0.5.1

- Fixed: `page_check.mjs` looked for covered buttons in the first screen only and did not say so. A cookie bar over the only Buy button at the end of a page passed. It scrolls to each button, link and field now and says when one cannot be scrolled free. **A page that passed before can fail now.**
- Said now: a control that is out of sight inside a box with its own scroll bar is not tried.

## v0.5.0

- New: `scripts/page_check.mjs` opens a page seven ways (phone, narrow, small laptop, no script, ad blocker, less motion, data calls failing) and lists what is cut off, covered, dead, unlabelled or never shown, with boxed pictures. It needs Playwright, never installs it and never clicks. Tests and a sample page included. The browser tests say SKIPPED where Playwright is missing.
- New: `references/what-each-line-means.md` with cause, fix and order of repair. It takes the place of `references/real-browser-checks.md`.
- Changed: a founder alone is the default. The agent plans, runs and judges. It gives a first result before it asks anything.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `qa-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
