# X3b · Trying nine mechanisms briefly and keeping the best reached 97% where an average one reached 76% — numeric, review pending

**All five forecasts hit.** Nine valid bodies (one of ten failed the 99% gate at 91.3%) were each aligned to eight new targets for 500 steps at 30% of the table. Only the one with the best validation accuracy was finished. The chosen body reached a mean held accuracy of **97.1%** (lowest 94.7%), against 76.4% for the average body and 97.3% for the best body in hindsight.

[Signed protocol, with code hashes](../preregistrations/X3b.md) · [runner and frozen scorer](../../experiments/x3b_run.py) · [score](../../results/X3b/main/score.json) · [recount](../../results/X3b/audit.stdout). Transformer only; not HRLR. Successive halving and early stopping are standard; no novelty claim.

|Forecast|Result|
|---|---|
|V1 (.75) trial predicts outcome, ρ ≥ .7 on both tables|hit, .889 and .900|
|V2 (.65) selected mean ≥ .90|hit, .971|
|V3 (.70) within .05 of hindsight best|hit, gap .002|
|V4 (.85) at least 10 points above average|hit, 20.7 points|
|V5 (.55) stable body differences explain < 1/3 of variance|hit, 17%; target 0%; the rest is body × target and noise|

## What it says

* **Propose, test, reject works here without recognising anything in advance.** The rule used no look inside the bodies and no extra target examples. It cost 4,531 steps per target, against 1,694 for a single body (2.7 times).
* **Looking inside failed again.** The X3 readout Q had rank correlation .02 and .30 with body averages (nine bodies).
* Post hoc, by resampling: a library of 1, 2, 3, 5, 9 bodies gave a selected mean of .77, .87, .91, .94, .97. A 250-step trial was too short (.916).

## The main rival, not tested

**The gain may come from making many attempts, not from having many mechanisms.** Each body got one embedding initialisation per target. Restarting *one* body nine times with different initialisations might do as well. The 83% of variance that is not a stable body effect is compatible with that. Against it, two bodies (3410 and 3403) won all eight targets, which nine equally good bodies would rarely do; but the 17% estimate from nine bodies is imprecise. Until restarts are compared at equal cost, **this is evidence for selection, not for a library.**

## Limits

* All nine mechanisms are copies of the same skill, addition mod 48. Nothing here chooses between *different* mechanisms, and nothing was rejected as a false analogy.
* Training the ten bodies took 30,000 steps on 1,152 examples each and is excluded from the step counts above.
* Eight targets from two groups, one budget. Targets and bodies are crossed, so the 72 fits are not independent.
* The correlation is partly built in, since the trial is the start of the same fit; 8 of 72 fits had already stopped by step 500. The selection result does not depend on that.
