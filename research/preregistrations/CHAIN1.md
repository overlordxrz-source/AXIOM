# CHAIN1: the layer without a built-in form (second build of the HRLR layer, small, exploratory; 26 December 2026, fixed at 23:38)
**Nearest tried:** [BOXES](BOXES.md), [EXTEND1](EXTEND1.md), [MAPS1](MAPS1.md), [X6_reuse](../reviews/REVIEW_X6_reuse.md), different now: the first layer (v0, BOXES) had "a way of looking and a way of moving" built in, and exactly this form was what the plain model lacked. In MAPS1 an editor that changes stored rules piece by piece was the strong rival nobody beat; **this layer is such an editor**, across trades. X6_reuse left correct *pieces* untested.
**Which question:** HRLR as an architecture: how little has to be built in for structures from different fields to be put together and tried? **Rival explanations:** (1) it works only because the world has the form we built in: so there are forms v0 cannot express; (2) a plain model that is told the same form in words does as well: it is told. **What the outcome changes:** if the layer only equals the told model, its use is price and refusal, and the next step is a model *with* the layer; if it leads, we have a first thing the layer can do and the model cannot.

## The layer (v1, `experiments/boxes/chain.py`)
A known solution is a **chain of steps**; a step is fixed (one-to-one on 0 to 4095) or open (holds amounts to be learned). New candidates: **any stretch of one chain replaced by any stretch of another**, at most two such exchanges, exactly one open step (about 2,000 candidates from four notes). 24 tests; a candidate dies at the first contradiction, and counts only if it foretold at least three whole results before seeing them. Fewer exchanges first. The words "looking", "moving", "back" and the tie between the first and the last step are gone.
**Still supplied:** solutions are chains, stretches can be exchanged, at most two exchanges, one open step, the test. **I made both the layer and the forms below**, so a success says that this much is enough *here*.

## Machines
|form|what a stroke does|exchanges needed|can v0 express it?|
|---|---|---|---|
|one|look, move, look back (a build of the notes)|0|yes|
|two|the same, looking and moving from two trades|1|yes|
|**in-out**|look in by one numbering, move, go out by **another**|1 or 2|no|
|**stacked**|two numberings one after the other, move, both back|1 or 2|no|

Shelves of four notes from four builds with every needed piece; false ones: a needed piece lacking (cases left out in which another piece can stand in for it: *steady* is *jump* with equal amounts; *mirror* next to *digits* is *digits* again), broken twins (a quarter of the results dealt anew), lawless. The chains are written by Claude Haiku from the ten notes of BOXES (told: "write what happens to the number as steps one after the other"; not told: looking and moving). A program throws out a chain that contradicts the note's own 16 strokes; no repair by hand.

## Reading, fixed before the chains are written
100 machines per cell.
- **A. The built-in form is not needed here:** right at least 80% in each of the four forms; refused at least 90% in every false cell and wrong numbers at most 1% there; v0 at most 10% on in-out and on stacked.
- **B. The layer can do something the told model cannot:** 8 machines (4 in-out, 4 stacked), same shelves, same 24 tests. Plain Haiku gets the notes and the sentence *"One thing is known about such apparatuses in general: what a stroke does is a chain of steps, and an apparatus may take any stretch of its chain from one workshop and the other stretches from others."* Yes if the layer is right on at least 4 more of the 8. No if the difference is at most 1. Between: undecided.
- Reported without a gate: the layer with all ten notes on the shelf (does more knowledge hurt?), what the failed tries of the model already held, tokens and tests of both.
**Forecasts** (ledger): A .55; B yes .50; plain model right on at least 4 of 8: .35.
**Seen before this was fixed:** a trial of the program with chains written by me, 6 machines per cell: all right except one *two* (UNKNOWN), all false ones refused.

## Results (27 December 2026, 00:12; not reviewed)
Ten chains written by Haiku, all ten accepted by the program without repair ([chains](../../results/CHAIN1/chains.json)); committed before a machine was tried.

**B, by its rule: yes.** Same 8 machines, same shelves, 24 tests: layer **8 of 8**, plain Haiku told the sentence **0 of 8**, no wrong number ([tries](../../results/CHAIN1/told.txt), [layer](../../results/CHAIN1/same8.txt)). **Weak spot, seen in the answers:** several tries put the notes' pieces together *with the notes' own amounts* and rejected them when these did not fit; the layer has it built in that amounts are learned anew. The sentence did not say so. They also used only 6 to 20 of 24 tests. One try (FBKODS) lost its search to a waiting tool and stopped after 6 tests.

**A, by its rule: yes, at the limit** ([cells](../../results/CHAIN1/cells.txt), 1,000 machines; shelf of four notes, about 1,860 candidates):
|cell|right|UNKNOWN|wrong|v0|
|---|---|---|---|---|
|one / two|93 / 94|7 / 5|0 / 1|100 / 100 right|
|**in-out / stacked**|**86 / 98**|14 / 0|0 / 2|0 / 0 right (1 wrong)|
|a piece lacking (in-out / stacked)|0 / 1|100 / 99|0|refused|
|broken twins (two / in-out / stacked)|0|99 / 99 / 99|**1 / 1 / 1**|refused|
|lawless|0|100|0|refused|

- **At the limit:** 1 wrong in 100 is exactly what the rule allows, in all three broken cells. A larger count could land above it.
- **A fault of mine, found afterwards:** v1 is worse than v0 on *digits*. When the program moved on to more exchanges it threw away candidates that were not contradicted but had foretold nothing yet. Kept instead ([chain_v2.py](../../experiments/boxes/chain_v2.py)): 55 instead of 43 of 60 (one, two), 49 instead of 46 of 60 (in-out), same machines. The registered figures stay those of the faulty program.
- **Where wrong answers on true machines come from:** 2 of 500 further *steady* machines; both times a **near relative with fewer exchanges** was taken for the truth (for example mirror with *jump* for mirror and street with *steady*). It foretold everything it was asked and is false elsewhere. So the danger is not chance but relatives, and "simplest first" makes it worse.

### Added after seeing this: the strongest told rival (fixed 00:12, before its tries)
The same 8 machines and shelves, one fresh try each. After the sentence stands: *"Three more things are known. The amounts inside a stretch (a constant, a table) are the apparatus's own and have to be learned from your tests. The numbering in which a stroke ends can be another one than the numbering in which it begins, and two numberings can be applied one after the other. Tests spread at random over the whole dial tell more than tests of small numbers."* This is all the layer has built in, and more (the forms).
At least 5 of 8 right: words are enough and the lead of the layer is withdrawn. At most 2: the lead stands against a model that is told everything; it then lies in carrying out the search. 3 or 4: said as it is.
**Searches cut off by the tool (fixed 00:16, before any of these tries was read):** a try in which a search of its own was refused by the sleep rule, sent to the background, stopped by a time limit or waited for with another tool, and which then answered UNKNOWN, is repeated once with a fresh try; both counts are reported, the first and the one with repeats. The same count is made for the eight tries before (part B there does not change: without FBKODS it is 7 against 0 of 7).

**Result of the strongest told rival (00:22): 1 of 8 right**, 7 UNKNOWN, no wrong number, no search cut off, commands clean ([tries](../../results/CHAIN1/told_all.txt)). By the rule the lead stands: 8 against 1, though this model was told all the layer has built in. **What the lead is:** the layer goes through all of its about 1,860 candidates without a gap; the model tries some, 6 to 12 commands long, and gives up (five of the eight stopped with 8 to 12 tests unused). It is a lead in *thorough searching*, not in understanding, over **this** model (Haiku) at this effort. A stronger model could write the same search itself; not tried.
**What CHAIN1 does not show:** that a link was *seen*. The notes describe the numberings, I wrote the rule of exchange, and the truth lies inside the list that is searched. The fair sentence is: *looking and moving need not be built in; "stretches of known chains can be exchanged" is enough here.*
