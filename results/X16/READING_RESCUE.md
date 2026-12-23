# X16, the one rescue attempt: another starting point recovers a quarter of the loss. The testbed closes
*23 December 2026. [Registration](../../research/preregistrations/X16_RESCUE.md) (stamped before training), [scores](rescue/score.txt). Raw results were committed (fd7765f) before scoring. The code control holds: `home` and `spec` repeat all their gate 2 scores exactly. The differences were recomputed with separate code of mine and agree; no independent review of this step.*

**The networks:** `home` = X14's, practised on its own population. `spec` = 16,000 steps on the changed population from a random start (gate 2). `warm` = X14's network, then 16,000 steps on the changed population. `cont` = `spec` and 16,000 further steps there, so `cont` and `warm` have equal totals.

## The registered questions
|#|question|unfamiliar families (decides)|trained kinds|verdict by the fixed rule|
|---|---|---|---|---|
|1|`warm` − `home` on the changed population|**+3.5 [+0.9, +5.9]**, 25% of the loss|+10.6 [+7.5, +14.9], 62%|**A PART** (half was needed for "main obstacle")|
|2|`warm` − `cont` there|**+1.9 [+0.5, +3.4]**|+5.0 [+3.0, +7.3]|**the starting point matters**, not only the number of steps|

Matching with 64 readings, chance 50:
|practised|home population|changed population|
|---|---|---|
|`home`|78.2|64.3|
|`spec`|66.0|65.4|
|`cont`|66.6|65.8|
|`warm`|71.3|**67.7**|

`warm` leads `home` in all six seeds (0.8 to 5.0). It pays at home: 71.3 against 78.2.

## The two figures declared in the amendment, no verdict
**Does the network notice a wrong turn?** Trained kinds, changed population, means of six seeds:
|network|true partner|same partner in a wrong turn|share kept above chance|
|---|---|---|---|
|`home`|74.2|67.3|.72|
|`spec`|77.9|75.1|.90|
|`cont`|78.7|75.7|.90|
|`warm`|83.6|73.5|**.70**|

From a random start the network matches surfaces almost without orienting them, and more steps do not change that. From X14's network it keeps the ability it came with. It did not gain any: .70 against .72. The review's short runs had seen it get worse (1,050 steps); after 16,000 it is back where it began.

**Which start reaches the lower training loss?** Same 150 batches for all networks of a seed, no updates, means of six seeds:
|network|answers|pairs|total|
|---|---|---|---|
|`spec`|0.479|2.575|**3.107**|
|`cont`|0.476|2.541|**3.068**|
|`warm`|0.492|2.266|**2.850**|

`warm` stands below `cont` in all six seeds (by 0.07 to 0.34). The training from a random start therefore stopped at a loss that the same network can undercut on the same problems. The gain is all in matching pairs; answers are slightly worse.

## What it means
1. **Part of gate 2's failure was optimisation.** The same network reaches better solutions on the same population when it starts elsewhere. Gate 2's "cannot learn it" was too strong as a statement about the network, as its corrected reading already said.
2. **Three quarters of the loss on unfamiliar families stay.** On trained kinds 38% do. So what is mostly missing is carrying the skill to surfaces never seen, in a population that is not X14's.
3. **Not separated:** whether the rest lies in the objective, the variety of surfaces, the information in 64 readings, or yet longer training. Nothing here shows that it cannot be reached.

## Forecasts
A part (.40): happened; main obstacle .15 and stands .45: did not. Starting point matters (.55): yes. On trained kinds at least 5 points (.70): yes, 10.6.

## The testbed of X9 to X16 closes here
As registered, whatever the result. The families are spent, and a better network in this toy world would answer a question about training, not whether discovery gets cheaper. **What it leaves:** a skill practised with corresponding pairs carries to unseen surfaces *within* the practised population (X14); a changed population breaks most of it; practice there from a random start does not bring it back; from a good start it brings back a quarter. The general lesson for later work: *test transfer on a changed population from the start, and never judge a skill as unlearnable from one starting point.*
*Fault on the way, harmless: the evaluation wrote its files into `results/X16/` instead of `results/X16/rescue/`; they were moved unopened. The loss script used a wrong index for seeds 3 to 5, stopped, and was corrected.*
