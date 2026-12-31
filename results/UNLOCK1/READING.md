# UNLOCK1: can the forgotten A that gets B unstuck be found by reading? (31 December 2026)
**Answer: mostly, on past cases.** Two fresh agents read the list of all finished work once, with 24 obstacles beside it, and named the earlier result that the later work itself cites in **21 and 18 of 24** (three guesses each). The search found 6. The rule fixed beforehand (both at least half, and ahead of the search) is met. [Registered here](../../experiments/UNLOCK1/NOTE.md), [reviewed](../../research/reviews/REVIEW_UNLOCK1.md): the rule stays met on the stricter counts below.

|24 past cases|all|link not obvious from the two list lines (12)|A was not among the last three works (13)|
|---|---|---|---|
|reader 1, three guesses|21|9|10|
|reader 2 (a smaller model)|18|7|9|
|first guess only|17 and 14|7 and 5|9 and 5|
|always naming the last three works|11|4|0|
|`before`, first three / first twelve|6 / 8|2 / 3|4 / 4|
|old lookup, first three / first twelve|9 / 11|4 / 5|4 / 5|

**Stricter, by the reviewer:** in 4 cases A is only the nearest earlier work, not clearly what removed the obstacle (10, 11, 15, 20), and in 7 the obstacle nearly retells A's line (5, 7, 8, 11, 13, 15, 16).
|first three guesses|reader 1|reader 2|`before`|old lookup|last three works|
|---|---|---|---|---|---|
|without the doubtful ones (20)|17|15|4|7|10|
|without both (15)|12|10|4|7|7|
|of those, A not among the last three (8)|5|5|3|3|0|

So in the hard cases a reader finds about five of eight, not nine of ten.

Forecast: readers 70%, search 25% and 45%. The older, simpler lookup does no worse than `before` here: `before` is for repeats, not for getting unstuck.
**Missed by both:** ORDERMAP from INNER4 (its texts used as material), X8 from X1, CHAIN1 from MAPS1. ~~In all three the useful thing was a detail that the list line does not mention.~~ In one the line lacks the detail; in two it was there and both readers missed it (reviewer).

## The open questions of today, read the same way
Two separate readers and I (own guesses [written down before](mine.md)) went through all 264 works against the 12 open questions. After opening the sources, links to five questions held; they stand in `research/MAP.jsonl` under `found`, and `recall.py open` shows them.
|open question|forgotten result|what it changes|found by|
|---|---|---|---|
|FORESEEN_GROUPS (VC)|X18|**its first half can be asked now:** whether natural questions come in groups that can be foreseen (18,765 proof problems with the facts each one uses are on disk; it was waiting for a paper library). What the groups save cannot be asked there: one proof per problem|both readers|
|SECOND_PROBLEM (VC)|SKIP1|a second problem with several winners exists; missing now: the same three prices for both|both readers|
|FORM1_PLACEBO|SEEK1|a general push may also give the pair (1 of 6 clean tries)|both readers|
|LINK_USED (HRLR)|SHELF2, HOLE1|SHELF2: yes in a made-up world; HOLE1: whole loop not settled; open for natural questions|HOLE1 one reader, SHELF2 only I|
|NOTE_NOT_FROM_ANSWER (HRLR)|FAR1, SHELF3|not enough in one made-up world; one natural rule exists, not shown to help|SHELF3 one reader, FAR1 only I|

Dropped at the source: LOST2 as a proved reader for ATTEMPT_FOLLOWED (it cannot tell the answer from its ingredients), METHOD1 (other kind of attempt), TABLES1 for OTHER_KINDS_WIDE (fields hardly differ there). No single reading found everything: use two.

## What was changed
1. A finished experiment can only be saved if its line says which open question it bears on (`helps`), or why none. The question is asked while the result is fresh.
2. `recall.py open` and the whole list show what bears on each open question.
3. Rule: stuck means reading the whole list with the obstacle written down in one sentence, by two readers if it matters.

## Limits
- One agent picked the past cases from links that somebody had written down later. Links that nobody ever noticed cannot be tested this way; the five above are the only sign that those are found too.
- Seven or more cases have A right before B; the last column takes them out.
- Every case had an answer; how often a reader names a wrong unlock when there is none was not tested. Of what the readers proposed for today, about half was dropped or marked weak.
- One case (E003) had an A whose own list position made the search score meaningless (999).
- `helps` checks that something is written, not that it is right.
