# CALC1: does the small local model become a usable solver once a calculator does its sums? (27 December 2026)
*Demanded by [WHY1](WHY1.md)'s rule (5 problems to 0, limit 4). Fixed by the commit that adds this file, before any try with a calculator.*
**Nearest tried:** [ROOM1](ROOM1.md) (same 24 problems, no calculator: 1 usable, too hard) and [WHY1](WHY1.md) (sorting of its wrong tries: method wrong in 36 of 63 told). **Different now:** a calculator in *both* arms, called in the model's own form; the model has to write the right expression itself, so this measures set-up and use together.
**Which question:** a tool question for HRLR: is there a cheap solver on this Mac that fails alone and succeeds with the right rule? Only such a solver can show whether a *far relative* helps. It says nothing about HRLR itself. **Rival explanation it tests:** "ROOM1 failed only because of sums done by hand."
**What the outcome changes:** *room* → the near-relative pilot of [T1, step 1](../assessments/hrlr/ASSESSMENT.md) with this form. *Costly* → the cost goes on paper, the owner sees it first. *Else* → this model is given up as solver for good, with and without calculator, and the search goes to another kind of world.

**Run.** Model, 24 problems, wording and 2% rule of ROOM1. Added: a system text (do every calculation with the tool) and one tool, `calculator`, that computes one expression exactly. At most 3,000 written words and 20 calls a try; seeds shifted by 70. [Program](../../experiments/solver/calc.py).
**Order (cheaper than ROOM1, same rule for "usable"):** *told* first, 8 tries, a problem is left as soon as it cannot reach 5; then *alone* only where told reached it. Usable: told at least 5 of 8 and at least 3 more than alone, unanswered tries alone counted as right. The run ends early once fewer than 6 problems can still count.
|reading|limit|
|---|---|
|room|10 or more usable|
|room, but costly|6 to 9|
|no verdict: dropped too|fewer than 6, but 6 with the open ones|
|no room|else|
On solvers made up by lot (60 runs each): rule useless, .5 in both arms: "costly" in 3, never "room"; 5 good problems: "no room" in 59; 8: "costly" in 60; 12: "room" in 60.
**Trial first, uncounted:** the six spare problems, both arms, 2 tries each. The run is made only if at least 20 of 24 tries end with an answer, at least 18 make a call, at most a quarter of the calls are answered by an error, and the first result is taken up in the later text in at least three quarters. If not, wording or limits may be repaired **once**; if it fails again, CALC1 is not run and that is the result.
**What it cannot show.** A stronger model may use the rule. The system text changes the form a little, so a gain over ROOM1 is calculator *and* form together.
**Forecasts** (ledger): room .04; costly .22; no room or no verdict .62; trial fails twice .12. Usable problems, best guess 4.
