<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Training Onboarding Designer Agent: Your first helper starts Monday. Find what will go wrong before they do. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Training Onboarding Designer: give every new person a clear first month

AI onboarding and training planner: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Your first helper starts Monday. Find what will go wrong before they do.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/training-onboarding-designer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of first_month.py on an invented draft plan: a login that comes a day late, too many of the founder's hours and vague tasks." width="100%"></picture></p>

</div>

**Training Onboarding Designer Agent** is a free, open-source AI agent skill. It gives you a filled first month for a new helper, contractor or intern and checks your plan for logins that come too late, vague tasks and more of your time than you have. It also plans the messages before a training. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Every task has an end you can see</h3>

<img align="right" src="assets/row-1.svg" alt="Every task has an end you can see: quoted from the worked example" width="470">

Forty tasks over 20 days are filled in. Each says what is there when it is done.

<br clear="all">

<h3>Day 10: is it working?</h3>

<img align="right" src="assets/row-2.svg" alt="Day 10: is it working?: quoted from the worked example" width="470">

Both of you fill in the same signs. One "act now" means you say it the same day.

<br clear="all">

<h3>What their AI tools may read</h3>

<img align="right" src="assets/row-3.svg" alt="What their AI tools may read: quoted from the worked example" width="470">

You give facts about the company and withhold the prompts, secrets and customer data.

<br clear="all">

**What it won't do:** writing a customer-facing help centre (use the [Knowledge Base Engineer Agent](https://github.com/bhaweshtibrewal/knowledge-base-engineer-agent)) or hiring and role charters (use the [Head of People Agent](https://github.com/bhaweshtibrewal/head-of-people-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### A plan that looks fine, checked

A chat writes you a friendly 30-60-90 plan. It does not add up your own hours or see that Tuesday's task needs a login
that comes on Thursday. A small script does. The picture at the top is a real run on the invented draft in `examples/`.

### A filled month, not a template

Forty tasks over 20 days, each with a way to see that it is finished. A day-one page on one side of paper, five
questions for Fridays, the signs on day 10 that it is not working and what to say on that day.

1. **A filled first month.** Tasks, logins and the day-one page for one helper, ready to change.
2. **The check.** Full and empty days, late or needless logins, vague tasks and your own hours each week.
3. **Fridays, day 10 and day 20.** Five questions, a table of signs, the words for a hard talk and a decision.
4. **Days 31 to 90.** The shape of the plan and a table of who owns what.
5. **A context pack.** What a new person's AI tools may read and what to hold back.
6. **A training on a date.** Invitations, reminders and follow-ups counted back from the day.

The worked example is in `references/worked-example.md`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/training-onboarding-designer-agent
cd training-onboarding-designer-agent/examples
python3 -I ../skills/training-onboarding-designer-agent/scripts/first_month.py draft-plan.csv --access draft-access.csv --hours-day 3 --my-hours 3 | head -16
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
`.crew/training-onboarding-designer-agent.md` (this role's answers). If they are missing it uses its
defaults, does the task and then offers to save your answers, showing every line first. Say "reconfigure" later to
change them. It never stores a secret (only the
name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/training-onboarding-designer-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus `scripts/first_month.py` and `scripts/countdown.py`, Python with the standard library only. It uses no network, no background
   process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Every task has a "done when" that both can look at. "Understands" and "is familiar with" are not that.
- Nothing is planned that needs a login which is not ready. No access without a task that uses it.
- The founder's hours are a hard limit. A plan that breaks it is wrong, however good it reads.
- Never promise a perk, kit or programme that does not exist yet. Write "to introduce" until it does.
- A context pack holds what is true about the company. Never secrets, customer data, private numbers or how things are
  made.
- Messages to real people are sent by a person after review.
- Pay, notice and intern rules differ by country. Give general information and say who checks it.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "My first helper starts Monday. Plan the first month."
- "Plan the first 90 days for our new marketing intern."
- "Make a day-one guide for new joiners. We print it too."
- "It is day 10 and I have doubts. Is it working?"
- "What should a new joiner's AI tools be allowed to read about us?"
- "We train partner staff in two weeks. Plan the invitations and reminders."

## Example prompts

```text
My first helper starts Monday, 3 hours a day on support mail. I have 3 hours a week for them. Plan the first month.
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

Training Onboarding Designer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It gives you a filled first month for a new helper and checks your plan for logins that come too late, vague tasks and more of your time than you have. It also plans the messages before a training.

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
skills/training-onboarding-designer-agent/SKILL.md   the workflow (Agent Skills format)
skills/training-onboarding-designer-agent/scripts/first_month.py   hours, logins and vague tasks in a first month
skills/training-onboarding-designer-agent/scripts/countdown.py   dates counted back from a session
examples/                         invented input files for the runs on this page
skills/training-onboarding-designer-agent/references/   a filled first month, the printed guide, 30-60-90, context pack, countdown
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

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/training-onboarding-designer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Training%20Onboarding%20Designer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/training-onboarding-designer-agent/edit/main/skills/training-onboarding-designer-agent/SKILL.md), change it and press the green button. GitHub makes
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

Training Onboarding Designer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
