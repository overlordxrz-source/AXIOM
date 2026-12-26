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
