# Worked example (invented)

A founder alone sells a booking tool to fitness studios. 60 paying accounts. Every number below is invented.

## Monday, 2 November: who to write to

The founder exports the 8 accounts she is unsure about (`scripts/accounts.csv`) and runs the check:

```text
$ python3 scripts/health.py scripts/accounts.csv --today 2026-11-02
WRITE TO THESE, IN THIS ORDER
  1. STUDIO-C  RED  1 severe ticket open, 1 past the deadline; your contact left; used on 0 of 14 days
     do: fix or date the ticket first, then note 1. renews in 45 days
  2. STUDIO-F  RED  2 of 6 setup steps; used on 0 of 14 days
     do: note 3 for the first open step. renews in 120 days
  ...
8 accounts scored: 2 red, 3 amber, 3 green.
Red accounts pay 180 of 500 a month (36%).
```

An eye going down the list stops at Studio F, because a setup of 2 out of 6 looks worst. Studio C has all its steps done
and looks finished. It is the account that pays most, its contact is gone and it renews in 45 days.


## Service numbers, week 22

| Metric | This week | Last week |
|---|---|---|
| First response time (median) | 38 min | 55 min |
| Time to resolution (median) | 9 h | 14 h |
| Backlog over 3 days | 2 | 5 |
| Reopen rate | 3 of 41 | 6 of 38 |
| Deadline misses | 1 (high severity, waited on a fix) | 0 |
| Satisfaction | not measured (no survey yet) | not measured |

## Health table (extract)

| Account | Setup | Use, 14 days | Severe tickets | Champion | Colour |
|---|---|---|---|---|---|
| Studio A | all | 12 days | none | yes | green |
| Studio B | half | 3 days | none | yes | amber |
| Studio C | all | 0 days | one past deadline | left | red |

Studio B: note 3 on the missing calendar sync step. Studio C: first the ticket, then the notes. Recovery note drafted for
the sender with the fix date for the open ticket and an offer to walk the new manager through setup.

## Renewals in the next 60 days

Four accounts. Three green. Studio C is red at day 45: the renewal note waits until the ticket is solved.

## Churned account

Studio D left. Exit reason in their words: "We moved to a tool that also takes payments." It goes to the feedback
digest and to the Core Product Manager Agent as one backlog item.
