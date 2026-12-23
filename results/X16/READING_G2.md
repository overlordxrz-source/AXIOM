# X16, gate 2: practice on the changed populations does not bring the matching back
*23 December 2026. [Registration](../../research/preregistrations/X16_G2.md), [scores](gate2/score.txt), [deviations](gate2/DEVIATIONS.md). Raw results were committed (ee58615) before scoring; code hashes match the registration. **Not yet independently reviewed.** Unfamiliar families are spent, so nothing here is a fresh confirmation.*

## The registered questions
|#|question|result|verdict by the fixed rule|
|---|---|---|---|
|1|Does practice on a changed population recover the loss?|+1.2 [−1.6, +3.7] of about 14 points; 8% recovered|**PIPELINE CANNOT LEARN IT**|
|2|Does varied practice help on never-seen populations?|+0.3 [−2.7, +3.2]|unresolved; *not interpreted*, because question 1 failed|
|3|Is there a price at home?|matching +11.2 [8.5, 13.7]; near rules on the other surface +10.7 [7.2, 14.3]|a price, both times|
|4|Was practice too short?|three times the steps: +0.7 [−0.2, +1.5]|not by 2 points or more|
|5|Pairs, or only variety?|+2.2 [+0.7, +3.6]|unresolved|

**What the verdict's name means.** "Cannot" is the registered label. What was shown: this network, trained this way for 16,000 steps (48,000 in the varied arm), did not learn it on three changed populations. It is not a statement about other networks, other training, or what is possible. By the registered table the cause lies in implementation, architecture or optimisation, and nothing follows about habit.

## What I take from it
1. **The leading explanation from gate 0 is not supported.** I expected that the loss was mainly unfamiliarity (.55). A network that practised exactly there does no better there than one that never saw it.
2. **After the fact, not registered: practising with pairs pays off in one population only.** On unfamiliar families the pair term is worth +12.3 [9.6, 15.3] points in the population X14 happened to use, +1.8 [0.6, 3.2] in the three others when practised there, and +2.2 [1.0, 3.3] on twelve fresh ones after varied practice ([figures](gate2/after.txt)). *Limit:* for the +1.8, the comparison network without pairs had practised on X14's population, not on the changed ones. For the +2.2 both sides had varied practice.
3. **X14's population is easier even without practice.** A method that learns nothing beforehand (Gromov-Wasserstein) reaches 68 there and 55 to 56 on the three others.
   So part of the "loss on a changed population" is that the other populations are harder for these methods, not that the network is out of its habit. How much, this design cannot say.
4. **Rules on the *same* surface stay good everywhere** (near rules 84 to 86%). What is missing is the match *between* two surfaces.
5. **Missing information does not explain it easily.** The idealised calculation made beforehand gives 95 to 98 for a reader who knows the population. It uses true, unbent attributes, so it is an upper bound for an easier task, not a proof that the network's task allows it.

## Consequence for X14 (closed; its files are not touched)
X14's registered result stands as measured. Its *scope* is narrower than its wording suggests: the gain from pairs was shown in one population and, with the same training, does not appear at that size in three others.

## By the plan made before the result
The [reassessment](../../research/assessments/2026-12-22_REASSESSMENT.md) said for "only part, or cannot be learned": *"this network or its reading of 64 numbers is the limit. Close the testbed."* I follow it: **the testbed of X9 to X16 closes here.** Nothing further is trained on it. A different network might do better, but it would answer a question about this toy world, not whether discovery gets cheaper.

## Forecasts
Happened: G3 (.50; empty, since it is half of almost nothing), G4 (.70), G5 (.55), G11 (.75). Did not happen: G1 (.55), G2 (.60), G6 (.45), G7 (.60), G9 (.50), G10 (.25). The two that carried the idea, G1 and G2, failed. Mean Brier score .214; always saying one half gives .250.
