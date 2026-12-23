# X18, reading (23 December 2026; not yet independently reviewed)
**In one sentence:** on a natural record of 18,765 proof problems the *look* of a memory told almost nothing about whether its relationships would help or hurt; keeping score of recent outcomes told a little; and simply running memory beside other orders captured a real gain without any foresight.

**Status of the main question: not read, because the positive control failed.** The [registration](../../research/preregistrations/X18.md) says that then the instrument is broken and question 2 has no answer. What follows is the registered description plus a diagnosis made afterwards. It cannot be turned into "X18 showed that foresight is impossible".

## 0. Control: failed
In half of the files the remembered links were replaced by those of random problems. That cost the best track record 8.2% (.114 doublings). The recogniser won back −8% of it, that is, nothing. ([output](badmem_noise.txt)) The hard case, links that agree with each other but on the wrong facts, cost 9.5%; won back −10%. ([output](badmem_coh.txt))
**What did notice the bad memory was the plain track record:** the shares that did best on the last 30 problems gave L .105 where neighbours came from bad files and .240 elsewhere, before any signal was used.

## 1. Do relationships help or hurt here? Both, strongly
|L alone against the better of C and S|all|numbers|sequences|maps|
|---|---|---|---|---|
|at least 3 times cheaper|**12%**|11%|15%|11%|
|at least 3 times dearer|**44%**|40%|42%|48%|

**But beside the others L helps:** the best running mixture needs 134.8 tries typically with L and 173.8 without it, 22% fewer. So "hurts when trusted alone" and "helps when run beside" are true of the same memory. Hindsight per problem would give 72; how much of that is luck cannot be said from this record (in the planted coin world hindsight looks just as good and nothing can be foreseen).

## 2. Little experience was worse than none, much was better
Last third of the problems, same candidate facts, L built from a random part of the earlier proofs:
|L built from|L alone, typical tries|running mixture|
|---|---|---|
|nothing (then L is C)|2,347|–|
|1/16|**3,254**|237|
|1/4|2,620|226|
|all|**2,008**|205|

Trusted alone, a small stock of relationships makes problems dearer, and only a large one pays. Run beside the others, more was better at each step. One record, one random draw of the parts, no interval: a description.

## 3. Why the control failed (after the fact)
How many doublings L is dearer than the better of C and S, predicted by regression on parts of the record not used for fitting ([output](diag2.txt)):
|explained variance|planted world with a real signal|planted world decided by a coin|this record, new files|this record, new families|
|---|---|---|---|---|
|(a) the problem alone|.00|.01|.01|−.01|
|(b) a small look into memory|.62|.01|.02|.00|
|(c) everything seen before the first try|**.89**|.00|**.03**|**−.03**|
|outcomes of the last 30 problems|.00|.00|**.11**|–|

So the tool can see such a signal when there is one. Here my seventeen signals contain almost none. Agreement among neighbours, my favourite, included. Even a rule fitted *and* judged on the same problems gained .006 of .9 doublings ([output](diag.txt)).
**Which kind of negative is this?** Not a mathematical limit and not a limit of compute. It is a limit of *these signals on this record with these three stores*. Other signals could do better; outcomes on *similar* earlier problems are the obvious candidate, since outcomes are the only thing that told anything. By the stop rule they may not be tried on this record without a new registration.

## Forecasts
|forecast|result|
|---|---|
|control passes (.7)|**missed**|
|L at least 3 times cheaper on 30% or more (.5)|**missed**, 12%|
|L at least 3 times dearer on 10% or more (.75)|hit, 44%|
|room at least 20% (.9)|hit, 47%, but a weak bar: luck counts as room|
|L gets cheaper at every step (.85)|**missed**: from nothing to 1/16 it got dearer|
|fusion beats the best track record (.5)|**missed**, 124 against 119 tries on the same problems|
|the same-family recogniser would pass (.5)|**missed**, −.011 doublings|
|question 2 with (a) .07, (b) .2, (c) .4; question 3 .25|not read; the printed gains were −.016, −.019, −.031 and −.013 doublings ([table](policies_clean.txt))|

## What it means for the owner's question
1. *Before paying anything*, this system could not tell. The theory note says when it could: when a relationship makes a prediction about something cheap to look at. Links of the form "problems like this needed that" make almost no such prediction here.
2. *After paying a little*, it can: a running score noticed bad memory without being told.
3. The protection against harm is not foresight but running beside, at most three times the best store with three stores.
4. So a loop should **store outcomes, not only links**, and earn trust locally.

## Limits
Which facts a finished human proof used is not what a search would need. Names were hidden, but the shared symbols are human design. One record, one engine-free cost model. No proof was searched for.
