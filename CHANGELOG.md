# Changelog

All notable changes to Customer success lead are listed here. Versions follow semantic versioning.

## v0.6.4

- A request from California now also gets the clocks for the whole US, such as 48 hours for an intimate image and 10 business days for an unsubscribe. Before, the script said there was no legal clock.
- A row with a first reply or a solved date after `--now` is now named as not read. Before, a wrong year there closed the request without a word and its legal deadline left the list.

## v0.6.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.2

- The page has a new title: "Customer Success Lead: make support promises you can keep". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.1

- Fixed: a deletion request from the UK or India had no date. `clocks.csv` has rows for both now, read on official pages on 31 December 2026: data requests and data leaks for both and cancelled online orders for the UK. The pages of the ICO and of legislation.gov.uk did not open for us, so the UK rows rest on gov.uk.
- The 90 days for data requests in India may not bind you yet: the 18 months to get ready began on 14 November 2025. The 6 hours for a leak count only when `where` says india.
- Changed: for another place the line says that it is not in the table and that no legal date was counted. "United Kingdom", "GB" and "USA" are understood.

## v0.6.0

- Changed: this agent now owns the clocks of the support queue. Which customer to write to, account health, trials and renewals belong to the Customer Success Manager Agent, which did the same job with other colours. `health.py`, its sample and the six account notes are gone from here.
- New: `scripts/due.py` counts what is due when from the arrival, in working hours for your own promises and in the law's units for legal ones. It says which reply time you kept 19 times in 20 and whether the pile grows. It prints ids only.
- New: `scripts/clocks.csv` with legal clocks for deletion and data requests, unsubscribes, card disputes, data leaks, refunds, takedowns and reported holes, each with its source and the day it was read.
- `references/deadlines-and-severity.md` says which clock applies, what the first reply says and which places are not in the list.

## v0.5.0

- New: `scripts/health.py` reads a CSV of accounts and prints who to write to first, the signal that set the colour, the
  next action, the renewals in 60 days and the share of income in red accounts. Rows it cannot read are listed, never
  skipped in silence. Tests included.
- New: `references/ready-notes.md` has one note per cause. The answer bank now holds 13 first-week answers to fill, where it
  was a list of questions.
- Changed: a founder who does support alone is the default. An unknown contact is amber (it was red). An account in its
  first week is never red for setup.
- `SKILL.md` is shorter and gives a first result before it asks anything.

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
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `customer-success-lead-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
