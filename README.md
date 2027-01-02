<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Customer Success Lead Agent: See what is due today, which law sets the date and which reply time you can promise. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Customer Success Lead: make support promises you can keep

AI agent skill for any AI assistant or agent.

<h3>See what is due today, which law sets the date and which reply time you can promise.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/customer-success-lead-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of due.py: six deadlines in order, each with the promise or the law behind it, then how often each reply time was kept." width="100%"></picture></p>

</div>

**Customer Success Lead Agent** is a free, open-source AI agent skill. It counts what is due when in a support queue, from the law's own clocks and your working hours, says which reply time you can promise and keeps the first-week answers ready. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Promise what you can keep</h3>

<img align="right" src="assets/row-1.svg" alt="Promise what you can keep: quoted from the worked example" width="470">

It counts how often you kept each reply time before you put one on the contact page.

<br clear="all">

<h3>What fell off the list</h3>

<img align="right" src="assets/row-2.svg" alt="What fell off the list: quoted from the worked example" width="470">

A friendly first answer does not stop the clock of a request that is still open.

<br clear="all">

<h3>A draft for each one due today</h3>

<img align="right" src="assets/row-3.svg" alt="A draft for each one due today: quoted from the worked example" width="470">

It writes the reply with a time in it. You change what you like and send it yourself.

<br clear="all">

**What it won't do:** which customer to write to, account health, trials or renewals (use the [Customer Success Manager Agent](https://github.com/bhaweshtibrewal/customer-success-manager-agent)) or answering the customer yourself (use the [Customer Support Agent](https://github.com/bhaweshtibrewal/customer-support-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**What is due today, and says who?** Point it at your inbox. It writes one row per request and runs one file:

```text
$ python3 scripts/due.py scripts/tickets.csv --now "2026-11-02T09:00"
27 tickets read, 7 deadlines open, 0 late. Now: Mon 2 Nov 09:00

TODAY  T-126  blocked, first reply by Mon 2 Nov 18:00: say when you will write again. [your own promise]
SOON   T-127  unsubscribe, done by Tue 3 Nov: no more marketing mail to them. [15 USC 7704(a)(4)]
SOON   T-122  data-request, done by Thu 5 Nov: do it or write why not. [...] [GDPR Art. 12(3)]

PROMISE  22 first replies. Half came within 1.0 working hours (5.3 hours on the clock)
  4 working hours  kept 18 of 22
  1 working day    kept 21 of 22
  Put this on your contact page: "We answer within 1 working day." You kept it 19 times in 20 or better
```

Shortened. It counts from the arrival, across weekends, holidays and short months. Each legal clock in `clocks.csv` has its
source and the day it was read. It does not know which law binds you, and it says when it has no clock for a place. Run it
inside `skills/customer-success-lead-agent/`.

The agent keeps the clocks of a support queue for a founder who does support alone. It:

1. Reads the messages in any language. Writes one row per request with ids and no names.
2. Prints what is late, due today and due soon, with the rule and its source.
3. Says which reply time you kept 19 times in 20, so the promise on your site is true.
4. Shows whether the pile grows, from what came in and what was solved in 28 days.
5. Gives you 13 first-week support answers to fill and the first reply for each hard case.
6. Reviews reply drafts against their source and writes a weekly feedback digest.

It never sends replies, runs production scripts or promises fixes, dates or refunds. The legal clocks are general
information: a lawyer says which ones apply to you.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/customer-success-lead-agent
cd customer-success-lead-agent/skills/customer-success-lead-agent
python3 scripts/due.py scripts/tickets.csv --now "2026-11-02T09:00" | grep -v LATER | head -14
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/customer-success-lead-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only customer-success-lead-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/customer-success-lead-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. They are the promised first reply time, your own legal deadlines and your working hours. Skip any question, or say "reconfigure" later. No secrets are stored, only
environment variable names.

## How it works

1. The skill is one folder: `skills/customer-success-lead-agent/SKILL.md` plus 5 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers, quotes or product behaviour. Every answer has a source.
- Never send anything. Every reply is a draft for a person to read and send.
- Never promise a refund, a discount, a feature, a fix or a delivery date the founder has not decided.
- Never run a script against production or change customer data. Prepare the steps for a person to run.
- Never look inside a customer's private workspace unless the customer asked in writing.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Sign-up opens next week. Get support ready."
- "Which reply time can I promise on my contact page?"
- "A deletion request and an abuse report came in overnight."
- "Review this week's support replies before they go out."
- "Write the weekly feedback digest for the product team."
- "Set up the response deadlines for our support queue."

## Example prompts

```text
We open sign-up next week. Build the deadlines table from our privacy policy and terms, then list what support needs to be ready.

Review these five support reply drafts against our answer bank and tell me which can go out.

Write this week's feedback digest and service numbers from the tickets in support/tickets.csv.

Read my support inbox of the last month. What is due first, and which reply time can I promise?
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Customer Success Lead Agent is one folder in the open Agent Skills format (`skills/customer-success-lead-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/customer-success-lead-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install customer-success-lead-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/customer-success-lead-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only customer-success-lead-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/customer-success-lead-agent
mkdir -p ~/.agents/skills && cp -R customer-success-lead-agent/skills/customer-success-lead-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Customer Success Lead Agent?

Customer Success Lead Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It counts what is due when in a support queue, from the law's own clocks and your working hours, says which reply time you can promise and keeps the first-week answers ready.

### Does Customer Success Lead Agent work with my AI assistant?

Yes. Customer Success Lead Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Customer Success Lead Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Customer Success Lead Agent installed?

Run `npx skills add bhaweshtibrewal/customer-success-lead-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Customer Success Lead Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install customer-success-lead-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/customer-success-lead-agent
/plugin install customer-success-lead-agent@customer-success-lead-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/customer-success-lead-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/customer-success-lead-agent
cp -R customer-success-lead-agent/skills/customer-success-lead-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/customer-success-lead-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/customer-success-lead-agent/SKILL.md          the workflow (Agent Skills format)
skills/customer-success-lead-agent/references/       playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
skills/customer-success-lead-agent/scripts/   the script the skill runs, with sample data beside it
tests/                            plain-assert tests (python3 tests/run_all.py)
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
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/customer-success-lead-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/customer-success-lead-agent/issues/new?template=agent-got-it-wrong.yml&agent=Customer%20Success%20Lead%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/customer-success-lead-agent/edit/main/skills/customer-success-lead-agent/SKILL.md), change it and press the green button. GitHub makes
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

Customer Success Lead Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
