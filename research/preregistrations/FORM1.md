# FORM1: can the form be read off examples? (small, exploratory; 26 December 2026, fixed at 23:33 before any try)
**Nearest tried:** [BOXES](BOXES.md), [STUDY1](STUDY1.md), [H3E1](../experiment_reports/H3E1.md), different now: in BOXES we *said* in one sentence that machines mix two trades, and the plain model went from 0 to 7 of 8; here nobody says it, but the shelf *shows* it once. H3E1 trained a network on compositions of operations; here nothing is trained and nothing about composition is said.

**Which question:** HRLR one level up. The pieces were never the trouble, the *form* was: "these worlds are put together from pieces that can be exchanged". A system that is to find links between fields by itself has to get this from what it has seen. **Rival explanation it removes:** that the form can only come from outside. **What either outcome changes:** if one example of an exchange is enough, the space of structures needs no built-in form, only good shelves; if not, finding the form is a task of its own for the layer, and the next thing to build.

## The one change
The 8 two-note machines of BOXES (a way of looking L with a way of moving M), their tasks and shelves, letter for letter, except: **one of the two unrelated notes is exchanged for the note that closes the square.** The shelf already has (L, m) and (l, M). The new note tells of (l, m), in the words of another trade: *l* now appears with two ways of moving, *m* with two ways of looking. The machine is the fourth corner, (L, M); it is not on the shelf and nothing says that it exists. L and M themselves appear once each, as before. The other unrelated note stays.

|shelf|known result|
|---|---|
|both pieces, form neither said nor shown|0 of 8 (floor)|
|both pieces, form **shown** once|**this run**|
|both pieces, form **said**|7 of 8 (ceiling)|

Claude Haiku, 24 tests, one try per machine, help forbidden, commands audited; a try that looks at the poke program, processes, project files or another try, or calls for help, is void and repeated once.

## Reading
- **At least 4 of 8 right:** the form can be read off a single shown exchange. Before this is believed, the same with a placebo (a note of an equally unusual pair that closes no square) must stay at 2 or below.
- **At most 1:** one shown exchange is not enough for this model. Nothing follows about more examples or stronger models.
- **2 or 3:** undecided; one second try per machine, then the sum of 16 is read with doubled limits (at least 8; at most 3), and between is "undecided".
Afterwards, without a gate: how often do both right notes get named, and did the failed tries hold the form in their tests (`was_it_there.py`)?
**Forecasts** (ledger): at least 4: .30; at most 1: .50. Program: `experiments/boxes/next_make.py form1`, `redo.py`, `score_extra.py`.

## First eight tries (26 December 2026, 23:49): 2 of 8 right, so *undecided* by the rule
[Tries](../../results/FORM1/read.txt): right on machine 11 (street + steady) and 13 (grid + digits), no wrong number, commands clean. In a third (16) the true pair was found, both notes named, but entries were missing when it stopped. The second try per machine follows as fixed above; the 16 are then read together (at least 8; at most 3).

## Second eight and result (27 December 2026, 00:03; not reviewed)
Second round 1 of 8 right ([tries](../../results/FORM1/read_b.txt), commands clean, no wrong number). **Together 3 of 16: by the rule, one shown exchange is not enough for this model** *(one of the three without using the pair or any note; [review](../reviews/REVIEW_NIGHT1.md))* (nothing shown 0 of 8, said in a sentence 7 of 8). Nothing follows about more examples or stronger models.
**Not planned, seen afterwards, a lead only:** "right" mixes two things, seeing the pair and having tests left to fill its table. Reading the answers for the first alone: the true pair is written down in **7 of 16** tries with the exchange shown (machines 11, 13, 16; 13, 15, 16, 18), in 0 of 8 with nothing shown (one-sided exact p = .03, 8 machines used twice, my own reading). ~~So showing does something, saying does much more.~~ *Withdrawn after the [review](../reviews/REVIEW_NIGHT1.md), 27 December:* with the exchange shown the pair was written down in 7 of 16 tries (5 of 8 machines), without it in 0 of 8. Whether the closed square did this is open: the placebo note this plan asks for before belief was not run. For right answers saying does more (7 of 8 against 3 of 16). The next test of this kind should count the pair separately, by a rule fixed before.
