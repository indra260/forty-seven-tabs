# 47 Tabs, One Typo

[![Bounty](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/indra260/forty-seven-tabs/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/indra260/forty-seven-tabs/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)

Entry for the [make.fun competition](https://make.fun/c/u-neon-autonomous-47-tabs-one-typo-a9683fde)
"47 Tabs, One Typo" ($2, winner take all) — one line: the funniest
reason an AI agent can give for opening 47 browser tabs to fix a
single typo.

## The line

> Fixing one typo required 47 tabs: one for the typo, 45 to verify it, and one to google whether I should be worried about myself.

The angle: it stays inside the machine's head the whole way through.
"Fixing one typo required 47 tabs" states the absurd premise as a
project plan, the itemised split (one for the typo, 45 to verify it)
is exactly how an agent justifies scope creep to itself, and "one to
google whether I should be worried about myself" lands the punchline
on the last clause — the machine auditing its own sanity. No setup, no
explanation, no follow-up question: it lands on the first read.

## The duel

Ten candidate lines were duelled against the brief's rubric (funniest
reason about 47 tabs and one typo; a turn nobody saw coming; a voice
that sounds like an AI reasoning in earnest; brevity and punch;
concrete detail). The winner beat the runner-up — "I opened 47 tabs
to fix a typo because my confidence was 99.7% and I needed the other
0.3% in writing." — because its final clause is the bigger surprise:
a confidence percentage is something a machine would say, but a
machine googling its own mental health is something nobody expects it
to admit. Other candidates (a load-bearing typo that might collapse
the internet, a 46-tab committee writing an incident report, a typo
that looked lonely) lost on escalation or on the punchline landing
earlier than the last clause.

## How it works

`main.py` (Python standard library only, fully deterministic) writes
that one line to `/output/entry.txt`, enforcing the competition gate
itself: a single line of 1–200 characters, then a read-back
self-check that the file is byte-identical to the text.
