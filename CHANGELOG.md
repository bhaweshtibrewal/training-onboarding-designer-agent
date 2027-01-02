# Changelog

All notable changes to Training and Onboarding Designer Agent are listed here. Versions follow semantic versioning.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Training Onboarding Designer: give every new person a clear first month". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.0

- New: a filled first month for one helper, with a day-one page, 40 tasks as a CSV, the logins, five Friday questions, signs on day 10 with the words for a hard talk and a day 20 decision.
- New: `first_month.py` checks a plan for days that are too full or empty, a login that comes too late, access nobody needs, a task nobody can call finished and a week that takes more of your time than you have. It also lists what to take back on the last day.
- New: `references/worked-example.md`, a plan that looked fine and had twelve problems.
- `SKILL.md` says again how to offer an improvement: you see the exact text and it is sent only after your yes.
- The path for one founder comes first. `SKILL.md` gives a result before it asks questions. The 30-60-90 plan, the printed guide, the context pack and the training countdown stay in `references/`.

## v0.5.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.0

- Fixed `countdown.py`: the T label now matches the date. A short runway printed T-14 for an invitation sent on T-8, and weekend shifts did the same.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `training-onboarding-designer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
