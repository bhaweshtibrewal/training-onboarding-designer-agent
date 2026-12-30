<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Training Onboarding Designer Agent: Builds onboarding and training for new joiners, interns and partner staff. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Training Onboarding Designer Agent: AI onboarding and training planner

<h3>Plan a new joiner's first 90 days and set what their AI tools may read.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.0" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/training-onboarding-designer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of countdown.py: invitees and registrants each get their own reminders counted back from the session day." width="100%"></picture></p>

</div>

**Training Onboarding Designer Agent** is a free, open-source AI agent skill. It builds onboarding and training for new joiners, interns and partner staff: a day-one guide, a 30-60-90 plan with clear delegation lines, a give-and-withhold list for context packs and partner training run on a countdown from the session day. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Weekends are skipped for you</h3>

<img align="right" src="assets/row-1.svg" alt="Weekends are skipped for you: a captured run" width="470">

A reminder that falls on a Saturday moves to the working day before.

<br clear="all">

<h3>One review a week for the manager</h3>

<img align="right" src="assets/row-2.svg" alt="One review a week for the manager: quoted from the worked example" width="470">

The new joiner keeps a private daily log and the manager gets only the weekly review.

<br clear="all">

<h3>What their AI tools may read</h3>

<img align="right" src="assets/row-3.svg" alt="What their AI tools may read: quoted from the worked example" width="470">

You give facts about the company and withhold the prompts, secrets and customer data.

<br clear="all">

<h3>One guide, three formats</h3>

<img align="right" src="assets/row-4.svg" alt="One guide, three formats: quoted from the worked example" width="470">

A web page, a one-page printed sheet and a longer print version all come from one source.

<br clear="all">

**What it won't do:** writing a customer-facing help centre (use the [Knowledge Base Engineer Agent](https://github.com/bhaweshtibrewal/knowledge-base-engineer-agent)) or hiring and role charters (use the [Head of People Agent](https://github.com/bhaweshtibrewal/head-of-people-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. Builds a day-one guide for the screen, a single printed sheet and a longer print version.
2. Writes a 30-60-90 plan with pillars, monthly ships, one update rhythm and a delegation table.
3. Draws the give-and-withhold line for any context pack a new person or their AI tools receive.
4. Builds a partner training countdown (`scripts/countdown.py`) with an invitee track, a registrant track, day-of nudges, recordings and feedback.
5. Drafts every message for a person to send.
6. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/training-onboarding-designer-agent.md`, detects what it can and asks at most 4 questions with defaults (never a secret, never over your edits).

The script uses only the Python standard library. It plans and never sends. Run the tests with `python3 tests/run_all.py`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/training-onboarding-designer-agent
cd training-onboarding-designer-agent
python3 skills/training-onboarding-designer-agent/scripts/countdown.py --session 2026-03-18 --launch 2026-03-02 --skip-weekends
python3 skills/training-onboarding-designer-agent/scripts/countdown.py --session 2026-03-16 --launch 2026-03-02 --skip-weekends | tail -6
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/training-onboarding-designer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add training-onboarding-designer -- npx -y bhaweshtibrewal-crew --only training-onboarding-designer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/training-onboarding-designer-agent.md` (this role's answers). If they are missing it detects what it can from your project, asks at most
4 short questions with a default for each and shows what it will save before saving it. Say "skip" to use the
defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a secret (only the
name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/training-onboarding-designer-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.
- Draw delegation lines in writing. Say what the person owns, what they only watch and what is someone else's.
- Never promise a perk, kit or programme that does not exist yet. Write "to introduce" until it does.
- A context pack for a new person holds what is true about the company. It never holds how things are made, secrets, customer data or private numbers.
- Do not teach from assumptions. Hold a training module back until real examples or evidence exist.
- One update rhythm agreed up front. No daily status reports unless the manager asks.
- Messages to real people are sent by a person after review.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Plan the first 90 days for our new marketing intern."
- "Make a day-one guide for new joiners. We print it too."
- "We train partner staff in two weeks. Plan the invitations and reminders."
- "What should a new joiner's AI tools be allowed to read about us?"
- "Turn our onboarding into a simple programme with check-ins."

## Example prompts

```text
Plan the first 90 days for a part-time marketing intern. They must not touch our CRM or outreach tools.

We train 80 partner staff on 2027-03-17 and start inviting on 2027-03-03. Build the countdown and draft every message.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Training Onboarding Designer Agent is one folder in the open Agent Skills format (`skills/training-onboarding-designer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install training-onboarding-designer-agent@bhaweshtibrewal` or copy `skills/training-onboarding-designer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/training-onboarding-designer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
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
git clone https://github.com/bhaweshtibrewal/training-onboarding-designer-agent
mkdir -p ~/.agents/skills && cp -R training-onboarding-designer-agent/skills/training-onboarding-designer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Training Onboarding Designer Agent?

Training Onboarding Designer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It builds onboarding and training for new joiners, interns and partner staff: a day-one guide, a 30-60-90 plan with clear delegation lines, a give-and-withhold list for context packs and partner training run on a countdown from the session day.

### Is Training Onboarding Designer Agent a Claude skill?

Yes. Training Onboarding Designer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Training Onboarding Designer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Training Onboarding Designer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/training-onboarding-designer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Training Onboarding Designer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Training Onboarding Designer Agent installed?

Run `npx skills add bhaweshtibrewal/training-onboarding-designer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Training Onboarding Designer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install training-onboarding-designer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/training-onboarding-designer-agent
/plugin install training-onboarding-designer-agent@training-onboarding-designer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/training-onboarding-designer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/training-onboarding-designer-agent
cp -R training-onboarding-designer-agent/skills/training-onboarding-designer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/training-onboarding-designer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/training-onboarding-designer-agent/SKILL.mdthe workflow (Agent Skills format)
skills/training-onboarding-designer-agent/scripts/countdown.py
skills/training-onboarding-designer-agent/references/day-one guide, 30-60-90, context pack, countdown
tests/                            offline tests: python3 tests/run_all.py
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
pip install skills-ref && agentskills validate skills/training-onboarding-designer-agent   # the skills-ref package installs agentskills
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

Training Onboarding Designer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
