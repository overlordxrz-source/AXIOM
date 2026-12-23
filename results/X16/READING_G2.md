# X16, gate 2: 16,000 steps of practice from a random start do not bring the matching back on unfamiliar families
*23 December 2026. [Registration](../../research/preregistrations/X16_G2.md), [scores](gate2/score.txt), [deviations](gate2/DEVIATIONS.md). Raw results were committed (ee58615) before scoring; code hashes match the registration. **[Reviewed](../../research/reviews/REVIEW_X16_G2.md) the same day; numbers and verdicts stand, my interpretation was too strong and is corrected below.** Withdrawn: "practising with pairs pays off in one population only" (wrong for trained kinds), "easier even without practice" (true for the conventional methods, hardly for networks trained without pairs), "the leading explanation is not supported" (it was not tested). Unfamiliar families are spent, so nothing here is a fresh confirmation.*

## The registered questions
|#|question|result|verdict by the fixed rule|
|---|---|---|---|
|1|Does practice on a changed population recover the loss?|+1.2 [−1.6, +3.7] of about 14 points; 8% recovered|**PIPELINE CANNOT LEARN IT**|
|2|Does varied practice help on never-seen populations?|+0.3 [−2.7, +3.2]|unresolved; *not interpreted*, because question 1 failed|
|3|Is there a price at home?|matching +11.2 [8.5, 13.7]; near rules on the other surface +10.7 [7.2, 14.3]|a price, both times|
|4|Was practice too short?|three times the steps: +0.7 [−0.2, +1.5]|not by 2 points or more|
|5|Pairs, or only variety?|+2.2 [+0.7, +3.6]|unresolved|

**What the verdict's name means.** "Cannot" is the registered label. What was shown: from a random start, this network did not recover it in 16,000 steps on unfamiliar families in three changed populations (+1.2; a gain of 3 is not excluded). On trained kinds it recovered 28% (+4.8 [2.2, 7.6]). The 48,000-step arm practised ever-new populations, not these three. A reviewer's short runs from X14's weights did better than `spec` on trained kinds, so the starting point matters. By the registered table the cause lies in implementation, architecture or optimisation, and nothing follows about habit.

## What I take from it
1. **The leading explanation from gate 0 was not tested.** I expected the loss to be mainly unfamiliarity (.55). `spec` barely learned to orient surfaces, even on its own population and trained kinds (a partner in a wrong turn scores 75, the true one 78; review, finding 2), so its failure says little about habit.
2. **After the fact, not registered: on unfamiliar families, practising with pairs pays off strongly only for networks trained and tested on X14's population** (+12.3, against +1.8 [0.5, 3.2] on the changed ones and +2.2 [0.7, 3.6] on fresh ones). **On trained kinds it pays off everywhere** (+12.6 [8.0, 17.1] on the changed populations, +10.5 [6.3, 15.0] on fresh ones; checked from the raw files).
3. **X14's population is easier for the conventional methods** (Gromov-Wasserstein 68 against 55 to 56; X14 had already found the same for Isomap and PCA). Networks trained without pairs barely differ (+2.2 [−0.9, 5.2]). Why is open.
4. **Rules on the *same* surface stay good everywhere for networks that practised pairs** (near rules 84 to 86%; 79 to 80% without). What is missing is the match *between* two surfaces.
5. **Missing information may be part of it.** The idealised calculation gives a reader who knows the population 95 to 98 without bends, 86 to 96 with moderate and 80 to 93 with stronger ones, against 99.8 at home.
6. **The "price at home" is not shown to be a trade-off** between breadth and precision. It is most of what pairs are worth there (11.2 of 12.3 points; 14.0 of 23.6 on trained kinds), and `varied` hardly learned to orient.

## Consequence for X14 (closed; its files are not touched)
X14's registered result stands as measured. Its corrected reading already limits the matching gain to the one practised population. Gate 2 adds that the same training from a random start does not produce a gain of that size on unfamiliar families in three others.

## By the plan made before the result
The [reassessment](../../research/assessments/2026-12-22_REASSESSMENT.md) said for "only part, or cannot be learned": close the testbed. The same section also grants every negative one rescue attempt at its likeliest cause; my first version left that out. A likely cause is training from a random start; how much is optimisation, and how much the objective or the populations, is open. The attempt is [registered](../../research/preregistrations/X16_RESCUE.md) and running (start from X14's networks, with a control for simply more steps). **After it the testbed of X9 to X16 closes, whatever comes out.** *(Done: a quarter recovered from X14's networks, [reading](READING_RESCUE.md). Closed.)* That is a choice of priority: a better network here would answer a question about this toy world, not whether discovery gets cheaper.

## Forecasts
Happened: G3 (.50; empty, since it is half of almost nothing), G4 (.70), G5 (.55), G11 (.75). Did not happen: G1 (.55), G2 (.60), G6 (.45), G7 (.60), G9 (.50), G10 (.25). The two that carried the idea, G1 and G2, failed. Mean Brier score .214; always saying one half gives .250.
