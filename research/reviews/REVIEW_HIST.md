# Review of part 4, "Learning histories" (HIST), 24 December 2026
*Fresh reviewer, no share in the work. Reviewed: part 4 and the last part of [the reading](../../results/DING2/depth/READING.md), `experiments/ding2/hist.py`, `results/DING2/hist/`. All my runs are exploratory, on this machine; scripts and outputs are in the session scratch folder `review_hist/` (not kept in the repository).*

## Result
**The numbers are right. The main conclusion, "the pictures are interchangeable", does not stand.**
1. Every figure of part 4 comes out again from the raw lines.
2. That *different* practice behaves like the *same* practice under the forecast renaming is **forced**: it is the same task with other names. It is not a finding.
3. The swap shows only that the inner states run smoothly along the practised circle, over several waves. **An untrained, hand-made smooth curve passes the same test better: 48 of 48 best renamings as forecast, .86 to .93 right, against .33 for trained donors.**
4. "Tuning wins again" holds for the practice as it was run (step size .001). Of two repaired practices, one (step size .01, no decay) **does** pay when not charged: 155 against 220 updates, faster in 18 of 20 fresh starts. The other (.003) does not. Charged, none came near paying.

## 1. Figures (recomputed with an own reader from `fresh.txt`: 12 networks, 36 transfer lines, 132 swaps, no errors)
|claim|recomputed|
|---|---|
|95 of 96 best renamings as forecast|95 of 96; the miss is 7/14 to 1/12 (.18 for m = 17, .20 for m = 25)|
|.33 different practice / .35 same practice|.335 / .353 (range .18 to .51)|
|no renaming .00, untrained .01, shuffled .01|.007, .010, .013|
|related task 435 against 975, 12 of 12; unrelated 1,130|the same|
|best step size: 230 against 425 and 685, 36 of 36|the same; 35 faster, 1 equal|

Retrained from the seeds, all 12 networks give the same update counts and waves; three swap lines replayed with the author's function agree.
*Not said in the text:* the 12 networks are 4 starts, each used for three practices. The 96 pairs are far from independent. The strongest wave holds only 10 to 15% of the table (even spread: 3.4%), so "the wave" is one of several.

## 2. The renaming: what is forced
- **Arithmetic, checked:** 7 x 17 = 119 = 1 mod 59. Waves 3, 4, 5 go to 8, 9, 26 for steps of 7 and to 11, 5, 21 for steps of 11.
- **Proved:** put c'(u) = c(mu x u). Then "steps of mu on circle c" and "steps of 1 on circle c'" have the same 59 questions with the same answers (also checked by program for 7 and 11). The circle is drawn at random and the starting tables treat all symbols alike. So a network practised on sevens is a draw from the same lottery as one practised on ones.
- **Forced, therefore:** the waves for 7 and 11 *once 3, 4, 5 are known for 1*; .33 being about .35; the best renaming being the ratio of the steps, *once same-practice swaps are known to work*. The corrected rule could have been derived without the four trial networks.
- **Did it have to work for any network that solves the practice? No** (proved by construction). Give every symbol its own direction and let each loop move to the next one: 59 of the 256 inner units do this without error. Between four such networks the swap at the forecast renaming gives .000.
- **Empirical, therefore:** (a) practice in steps of one favours slow waves; (b) trained networks land on a smooth solution, so that a linear map joins them, in part, on symbols it has not seen.
- **Measured, 100 fresh starts each:** strongest wave in units of the practised step 2 / 3 / 4 / 5 in 6 / 39 / 46 / 9 (steps of 1) and 6 / 45 / 40 / 9 (steps of 11). This agrees with the symmetry. "3, 4, 5" is the rule in 94%, not always.

## 3. What the swap shows
Same receivers and ridge map, own code, six rounds with other held-out places than the author's. This gives .318 over all 132 pairs, where the author's has .340.

|donor|right on held-out symbols|
|---|---|
|the receiver itself (ceiling)|.99|
|*no donor:* mean of the receiver's own states at the two neighbouring places|.97|
|**hand-made: random smooth curve along the circle, width 2 / 3 / 4 / 6 places**|**.79 / .88 / .89 / .73**|
|hand-made: waves 1 to 5 / 1 to 8 / 1 to 15 / all 29, equally strong|.60 / .85 / .71 / .01|
|hand-made: the trained donor's own wave strengths, random directions|.53|
|**trained donor after loop 3 (the claim)**|**.32**|
|trained donor after loop 0 / 1 / 2 / 5 / 8|.03 / .06 / .15 / .46 / .48|
|hand-made: a single wave (1, 3, 4 or 5)|.02 to .05|
|random vectors|.01|

- **Memorising is excluded** by the held-out symbols and the shuffled donor. **A smooth curve along the circle is not excluded, and it is enough** if it spans several waves (roughly 5 to 15; one wave or three are too few). No training is needed. The untrained and shuffled donors have no order at all, so they could not reveal this.
- **The swap sees neither the starting point nor the direction.** Shifting the donor by 1 to 40 steps gives .32 to .34. Running the donor's circle *backwards* gives .33. A mirrored match counts as success. The program notes that the sign is free; the reading does not say so.
- **The receiver's loops do not repair.** Read out at once .33; after 1 to 5 more loops .35, .34, .31, .31, .28. Another 37% of the answers are exactly one step off. The map finds the neighbourhood; the loops carry the error along.
- **Kind of map (trained donor / receiver itself):** rank 2 .06 / .11, rank 4 .16 / .43, rank 8 .30 / .95, unrestricted .32 / .99, rotation with one scale .20 / 1.00. About eight directions carry it. A pure rotation loses a third, so the shapes differ.
- **"Causally interchangeable" is not a fair phrase**, nor is "interchangeable". The donor does cause the receiver's answers, but two of three are wrong where the ceiling is .99. Fair: *"the circle order can be read from one network and used by another, in part."*
- **One real finding was missed:** the symbol table before any loop carries almost nothing (.03). The usable order is built up by the loops.

## 4. Symmetry of the swap, and all symbols but one
- The two directions of a pair differ by .08 on average; the worse one averages .30. No kind of practice is a clearly better donor. Symmetrical enough.
- Map fitted on 58 symbols, tested on the one left out: **.35** (own code and author's function). The smooth curve reaches .96. So .33 is **not** mainly due to "ten symbols at a time are new to the map", as the text suggests.

## 5. Transfer (steps of 1, then steps of 2; settings chosen on starts 301 to 304, scored on 305 to 324)
|arm|median updates|against scratch|
|---|---|---|
|from scratch, old settings|975||
|from scratch, chosen (.003, no decay, start x 1.5)|**220**||
|practised as in HIST, old settings|460|slower; *against scratch at the old settings faster in 20 of 20, as claimed*|
|practised as in HIST, chosen (.015, decay .1, weights x .6)|410|faster 0, slower 19 of 20|
|practised at step size .003 without decay, then .015, weights x .6|250|faster 6, slower 13 of 20|
|practised at step size .01 without decay, then .006|**155**|**faster 18, slower 2 of 20**|

- **Was "best step size" fair?** Mostly. .01 was the edge of the grid; .03 is worse, so the edge did no harm. Both sides took the best of three afterwards, which flatters both.
- **Shrinking and stronger decay had not been tried here.** Shrinking helps a little (.6); with decay 1 or 4 no setting had its median within 800 updates; keeping the optimiser's memory does not help (490).
- **The unfair part is the practice itself.** It ran at the step size that is four times too slow for this world. At .01 without decay (also the better one on the tuning starts) practice pays *uncharged*; at .003 not. This arm was added after the first results. Charged it loses: the practice itself costs 225 (checked every 10 updates; 400 by the rule of HIST, every 100), so at least 380 against 220. By the symmetry this is no surprise: practice is as hard as the new task.
- **"Matching helps" is not shown to be the picture.** Half of the related task's answers (2, 4, 6, 8 steps) were already given in practice. At the old settings, steps of -1 (same circle, same waves, no answer seen) are *slower* after practice: 1,535 against 965, 0 of 12 faster; steps of 3 (two answers of eight seen) are faster, 660 against 985, 11 of 12. After practice at .01, steps of -2 gain (165 against 260, 17 of 20) and steps of 14 hardly (195 against 205, 11 of 19). That hints at real reuse of the circle and deserves a registered test.

## 6. The larger sentences
- *Answer Geometry*, **too strong.** The *tasks* are one task under different names; the networks are not shown to be one representation. Networks with the same practice differ in strongest wave (3 or 5), and "optimal" was not tested.
- *HRLR*, **too strong.** Knowing the renaming is not enough: the map also needed the true places of 49 of 59 symbols in *both* networks and the receiver's states there. Finding the best of 29 renamings is the small part, and here it follows from the step sizes.
- *Conjecture:* the disclaimer is right and should stay.

## Corrections needed
1. Withdraw "the pictures are interchangeable"; add the hand-made donors, the ceiling and the reversed circle.
2. Say that the forecast renaming and .33 against .35 follow from the symmetry.
3. Replace "tuning wins again" by: *at the practice's old settings; practice at .01 without decay pays uncharged (18 of 20), at .003 not; charged none does.*
4. Soften the Answer Geometry and HRLR sentences as above. Say "4 starts, 12 networks". Drop the "ten symbols" excuse.

## Limits
Assumed: ridge strength as the author's (3 times larger gives the same, others less). The hand-made curves are noise-free and are given the circle, as the renaming gives it to trained donors. My transfer grids are small, on one task size. For about two minutes two of my processes ran at once, by mistake. Own forecasts: 4 of 8 clearly right (missed: ceiling, table before the loops, all but one; transfer depends on how practice is set).
