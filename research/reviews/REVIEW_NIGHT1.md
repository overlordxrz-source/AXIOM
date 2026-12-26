# Review of FORM1, the text rival of STUDY1 and CHAIN1 (27 December 2026, independent reviewer)
**Verdict.** Every count replays, and separate code gives the same numbers. All three rules were read correctly. What does not hold are some explanations: "told all the layer has built in" is not true; "thorough searching" is right for most failed tries but not for all; "showing does something" has no control behind it; the count that stopped the long shelves is right for its case, but its general sentence is false.

|claim|overall|
|---|---|
|1 FORM1: one shown exchange is not enough (3 of 16)|**established with caveats**: this model, 8 machines used twice; only 2 of the 3 right answers used the pair. The lead "7 of 16 against 0 of 8" is a correct count, but **its cause is not established** (no placebo)|
|2 STUDY1's rival: 8 against 2 and 3; the lead is in what to ask next|**established with caveats**: one pair, one try per machine and arm; holds only once the sentence is given|
|3 CHAIN1 A: chains with exchanged stretches are enough|**established with caveats**, and firmer than the author says: the true rate of wrong numbers on broken machines is 0.5 to 0.7%, below the limit. Wrong numbers also occur on *true* stacked machines (0.4%)|
|4 CHAIN1 B: 8 against 0 and 1|**counts established; "told everything" not established**: the rival was not told three things the layer has|

"Own code" imports nothing from the repository: `enum.py`, `sim.c`, `held.py`, `pairs.py`, `rival_tests.py`, `kr_check.py`, `shelf.c` in `/private/tmp/claude-501/s/723110316957/scratchpad/review_night1/` (temporary). I changed no other file in the project.

## 1. Replays
|row|verdict|output|
|---|---|---|
|1 FORM1|PASS|`{'square': {'UNKNOWN': 6, 'right': 2}}`, `{'square': {'right': 1, 'UNKNOWN': 7}}`; line by line identical to read.txt and read_b.txt|
|2 rival|PASS|`{'finds+form': {'UNKNOWN': 5, 'right': 3}, 'finds': {'UNKNOWN': 6, 'right': 2}}`, identical; layer with `study_read.accept`: `{'right': 480}` in 60 seeds, 8 of 8 each time|
|3 cells, 20 per cell|PASS|one 19 right 1 UNKNOWN; two 20 right; in-out 19 right 1 UNKNOWN; stacked 19 right 1 UNKNOWN; a piece lacking 20 and 20 UNKNOWN; broken two 19 UNKNOWN **1 WRONG**, in-out 20 UNKNOWN, stacked 19 UNKNOWN **1 WRONG**; lawless 20 UNKNOWN; v0 right on 0 of 20 in-out and 1 of 20 stacked; `candidates per shelf, mean 1871`|
|4 same8|PASS|`{'right': 8}`, identical to same8.txt|
|order of events|PASS|each rule was committed before its run began: FORM1 23:33:13, first try 23:33:41; second round 23:49:10 and 23:49:19; chains 23:47:31, told tries 23:48:07; stronger rival 00:12:01 and 00:12:10. All tries are claude-haiku-5-5|

## 2. Own recomputation
|claim|number|result|
|---|---|---|
|1, 2|right answers and pairs written down|the same: 3 of 16; 2 and 3 of 8; pairs 7 of 16, 0 of 8, 3 of 8, 8 of 8|
|2|answers after 1,000,000 strokes by repeated doubling|equal to the key for all 8 machines|
|3|own machines, own layer, 30,000 per cell (two list orders)|table below|
|4|the 8 machines, 5,000 seeds each|right 83 to 100% per machine (weakest: machine 7, digits), never wrong. "8 of 8" is the usual outcome (about 3 in 4 runs), 7.75 the mean|

|cell (30,000 machines each)|right|wrong|
|---|---|---|
|one / two|97.4 / 97.0%|0 / 0.04%|
|in-out / stacked|90 to 92% / 98.0%|0.01 / **0.39%**|
|a piece lacking: one / two / in-out / stacked|0 / 0.1 / 0 / 0.1%|0 / 0.34 / 0 / 0.31%|
|broken: one / two / in-out / stacked|0|0.71 / 0.50 / 0.71 / 0.67% (each +- 0.1)|
|lawless, all four forms|0|0|

The author did not run "one, broken", "one / two, a piece lacking" or lawless machines of the other forms; they pass too. My layer agrees with the repository's own on 1,956 *one* machines (97.3%), 809 *in-out* (89.4%) and 827 broken *in-out* (2 wrong). The order of the candidate list is arbitrary and moves in-out by about 2 points.

## 3. Attack points
|point|verdict|
|---|---|
|1 "worked out the pair"|**PASS** as a count, **FAIL** as "showing does something"|
|2 is 1 wrong in 100 the true rate|**PASS**, it is lower|
|3 near relatives|**PASS**, rare, and cheaply cured|
|4 leaks|**PASS**, one limit not disclosed|
|5 is the told rival fair|**PARTIAL**|
|6 "thorough searching, not understanding"|**PARTIAL**|
|7 the count on long shelves|**PARTIAL**: the count passes, its general sentence fails|

**1. Pairs.** My rule: the answer names the true numbering *and* gives the move in it by the right entry, as what fits the tests. FORM1: machines 11, 13, 16 and 13, 15, 16, 18, so 7 of 16; BOXES without: 0 of 8. Rival: machines 2, 3, 6 without the sentence, all 8 with it. Wherever amounts are written out (8 rival answers, 96 amounts; FORM1 machine 15, 10 amounts), all are true. Machine 7 with the sentence is borderline: it calls its rule "not determined" but describes the pair. A looser rule ("in the mirrored numbering the shift changes by region") would give 6 of 8 without the sentence, so 3 against 8 depends on where the line is drawn.
*What weakens the FORM1 lead:* the plan demanded a placebo note before belief, and it was not run. First tries alone give 3 of 8 against 0 of 8 (p = .10). The 7 come from 5 machines. The FORM1 tries also used more tests (21 against 18) and ran at another time. In two tries (machine 16 first round, machine 15 second round) a search was sent to the background; by the rule made later for CHAIN1 they would have been repeated. Even if both had become right, 5 of 16 would be "undecided", not "enough".
*One right answer did not use the form:* the second try on machine 11 fitted a formula in pieces and says "none used". A try *without* the shown exchange had found the same three numbers that way and did not hand them in. So 2 of 16 were right through the pair.

**2. Broken machines.** 0.5 to 0.7% wrong, well measured and under the limit of 1%. But the test as registered (100 per cell) would have failed by chance in about 1 of 3 repetitions, so "at the limit" was a matter of luck, not of the layer.

**3. Near relatives.** On 120,000 true machines 132 wrong numbers, 117 of them on stacked machines, all on *steady* ones: about 1.1% of stacked steady machines. The false rule is wrong on about 14% of the dial. **A cheap cure exists:** keep the candidates of all exchange levels alive, spend a test where the surviving ones foretell different results, and answer only if all survivors agree. With the same 24 tests: **0 wrong on 40,000 true machines**, right 99.7 / 99.4 / 95.0 / 99.3%. It does not help when a piece is lacking or the machine is broken (0.3 to 0.75% wrong as before).

**4. Leaks.** The solver touches a machine only through the test function; my version, with a separate random source, gives the same rates. All ten chains by Haiku equal the true maps exactly. The left-out cases hide nothing: put back, the layer answers them *rightly* (two: 12% right, 0.2% wrong). **Not disclosed:** chains are limited to five steps, exactly what the largest form needs. Harmless: with seven steps the list grows by about 15% and the rates stay the same. **Also worth saying:** machines with *digits* are only about 4% of *one*, *two* and *stacked*, because most return to a start too soon; on them v1 is right on 62 to 80%.

**5. The told rival.** Fair in tests, notes, tool and server: no refusal, no time limit reached in the eight tries of the stronger rival. In the first eight, FBKODS lost 12 minutes to waiting and also used two forbidden tools, so by the task's own text it is void; without it 7 against 0 of 7. **Not told, though built into the layer:** (a) exactly one step has unknown amounts; (b) at most two exchanges and five steps; (c) three foretold results are enough to believe a rule. (a) mattered: PRBWXJ, OTHPNM and KRSIWU spent searches on chains with *two* steps of unknown amount. It was also held to one try of 1 to 4 minutes; it stopped by itself.

**6. The name of the lead.** I ran the layer's whole list over the model's own tests. In 12 of the 15 failed told tries the true chain was already the only one that had foretold three results or more. So the data were there and the right combination was not tried: this supports "searching". Three things do not fit:
- **OUNIXH (right) wrote the layer's search itself**, every numbering against every numbering and every move, in one command. So the model can; it mostly does not.
- **KRSIWU searched wider than the layer** (546 numberings, about 298,000 pairs). The truth was in its list of 3,371 hits, but it printed only the first 80 and did not see it. That is a failure to read the result, not to search.
- **In none of the 15 failures did the tests fix the answer**; entries were still missing. The layer also leads in asking for them, as in claim 2.
"Not in understanding" was not measured. Fair name: *going through the whole list and then asking for exactly what is missing; Haiku did both in 1 of 8.*
*Claim 2 in numbers:* the five failures with the sentence had 53% of their tests below 256 and lacked 1 to 8 entries, with at most one test left. Spreading the tests would not be enough: 24 random tests hold all needed entries in only 3% of cases; ten random ones and then only the missing ones always suffice. So the lead is the *asking*, not the spreading.

**7. Long shelves.** The table is right. Own run with random numberings: 1,000 numberings, 4 million links, 0.07 s; 3,000 numberings, 36 million, 0.85 s; after 24 tests only the true link was left each time. For *this* world with one numbering on each side, stopping was right. **The general sentence is wrong**, "nor in any world where one set of data judges all candidates":
- With two numberings on each side the list grows with the fourth power: 10,000 numberings give 5 x 10^16 links, about 19 years at the note's own speed, while about six foretold results would still suffice. The data judge everything at once, yet nobody can try everything.
- A cipher is the plain example: one known text judges all keys, and trying all keys is hopeless.
Computing time per link *is* a cost that links do not share. So long **and deep** shelves remain a possible world for HRLR.

## 4. Sentences to change
FORM1.md
1. "So showing does something, saying does much more." -> "With the exchange shown the pair was written down in 7 of 16 tries (5 of 8 machines), without it in 0 of 8. Whether the closed square did this is open: the placebo was not run. For right answers saying does more (7 of 8 against 3 of 16)."
2. "Together 3 of 16" -> add "one of the three without using the pair or any note".

STUDY1.md, last section
3. "it had spent most of its tests on small numbers" -> "about half (63 of 119 in the five failures)".
4. "So the lead is in what to ask next, not in seeing or joining the structures." -> add "once the sentence is given; without it the pair was worked out in only 3 of 8. Spreading the tests alone would not close the gap (3%, computed)."
5. "8 of 8 (10 of 10 runs with other seeds)" -> no log is committed; cite this review (60 of 60).

CHAIN1.md
6. "This is all the layer has built in, and more (the forms)" and "though this model was told all the layer has built in" -> "told the forms, that amounts are learned anew and how to test; not told that only one step has unknown amounts, nor the limits of the list, nor when to believe a rule".
7. "the model tries some ... and gives up" and "a lead in *thorough searching*, not in understanding" -> "six of the seven failures did not try the right combination, one had it in its own list and overlooked it; in all of them entries were still missing. Understanding was not measured."
8. "A stronger model could write the same search itself; not tried." -> "Haiku wrote it itself in one of eight tries, and was right."
9. "Still supplied: ..." -> add "at most five steps".
10. "At the limit: ... A larger count could land above it." -> "Counted on 30,000 machines per cell: 0.5 to 0.7%, below the limit."
11. "So the danger is not chance but relatives" -> true for true machines only; on broken machines wrong numbers are more frequent and come mostly from damage that the tests missed.
12. The figures "2 of 500", "55 instead of 43 of 60" and "49 instead of 46 of 60" have no committed log. My runs agree in direction (1.1% of stacked steady machines; repository code 46 against 37 and 46 against 39 of 60).
13. Reading B, "can do something the told model cannot" -> "did what the told model did in 0 and 1 of 8 tries".

LONG_SHELVES_COUNT.md
14. "nor in any world where one set of data judges all candidates" -> "nor in worlds of this kind while the list can be gone through; with deeper chains it cannot".

PACKET, claim 3: add "3 wrong numbers on 400 true machines". Claim 4: "told everything" -> "told the forms".

## 5. Uncertainty and what I did not do
- Claim 2: 5 machines differ, all for the layer, p = .06 two-sided. Claim 4: 8 to 0, p = .008; 7 to 0 against the stronger rival, p = .016; 1 of 8 means anything from 0.3 to 53%.
- NOT RUN: new tries with a model (placebo, second tries, a rival told the three missing things). These would settle attack points 1 and 5.
- My simulation copies the layer's rule from its code, so it checks the counts, not whether the rule is a good idea.
- Two Python programs of an earlier session (process numbers 89677 and 95431, running since 22:50 and 23:19) keep both heavy places busy although their shells have ended. I did not stop them. The replay of the cells waited its turn in `heavy.sh`; my other runs (each under two minutes) ran beside them.
