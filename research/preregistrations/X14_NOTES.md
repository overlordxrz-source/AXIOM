# X14 working notes (not registered)
**Prediction written 2026-12-20 06:14 GMT, before the X12 review was received and before any direct match was computed.**
X12's saved networks, two *different* blind families of X12 matched directly by their descriptions, no reference surface at test:
- `true` beats `none` in matching percentile by at least 8 points: p = .85; by at least 4: p = .93.
- `true` is at least 70 (chance 50): p = .80.
- the same comparison for networks trained **without** any reference surface (X14's main question): `true` beats `none` by at least 4 points: p = .80.
Stop: if X12's `true` does not beat `none` here, X12's gain was about translating into the known frame, and X14 is rewritten around that.

**Outcome, 2026-12-20 06:24 GMT** ([output](../../results/X14/dev/direct_x12.txt), 3 seeds, 198 pairs of X12's spent families, uncounted): matching `true` 80.0, `none` 65.8, Gromov-Wasserstein 66.6, `same` 51.4, `met` 87.0. Both predictions came true (+14.1). Rule transfer 61.9 against 51.9 and 58.4; the ceiling for this learner is 91.6. The scrambled twin averages 49.3 to 50.3 for every system.
These networks met the reference surface in *training*, so this does not yet answer X14.

**Pilot predictions, written before the runs** (seed 90, 4,000 steps, tested on X12's spent families or new instances of trained kinds):
- part A, trained with no reference surface: `true` matches at least 72: p = .75.
- part B, `direct` (every cross pair trained, with the twist) prefers the twisted partner in at least 75% of choices: p = .60. If below 65 at 4,000 steps, try a simpler twist or more steps before judging composition.

**Own check of the X12 review, 2026-12-20 06:42 GMT.** Prediction (given before the run): on clearly different populations the translation gain falls below half, p = .80. Outcome: from +11.9 to +0.9 ± 4.2. Yes. Direct matching falls from +12.9 to +2.5 ± 3.4; there the networks still beat Gromov-Wasserstein (68.5 and 65.9 against 57.3).
**Consequence for X14:** it changes one thing, the reference surface, and keeps X12's single practised population. New populations enter as a registered side test. Practice on *varied* populations is the natural next experiment, not part of X14.

**Pilot outcome, 2026-12-20 06:45 GMT** (seed 90, 4,000 steps). Part A, no reference surface in training: matching 76.1 on X12's spent families ([output](../../results/X14/dev/pilotA_4k.txt)); prediction (at least 72) came true. X12's fully trained `none` 66.3, Gromov-Wasserstein 68.6. On two new populations it is level with `none` (66.7 and 61.2 against 66.9 and 61.1).
Part B, `direct`: **prediction failed.** Choices between the two twists stay at chance (47 to 51%), although every cross pair was trained. All three partners score about 70, so the network matches by features that no twist changes.
Next, three variants of `direct1`, 4,000 steps. Predictions that the own twist is nearer in at least 75% of choices across the middle: P1 kind label, present twist: .45. P2 kind label, reversals only (two of three attributes reversed, so that natural, twist 1 and twist 2 are equally far apart): .50. P3 no label, reversals only: .25.
Rule: take the simplest variant that passes 75%; if several pass, the one nearest the present design. If none passes, test 16,000 steps once; if that fails too, part B is dropped from X14 and reported as not testable here.
P1's first run was stopped after a few minutes: an edit made the present twist return nothing. Fixed, the tests now cover every kind of twist, P1 restarted. P2 and P3 were not affected. Nothing of P1's first run was evaluated.

**Second pilot outcome, 2026-12-20 07:02 GMT.** P2 and P3 fail (49 to 52% across the middle; needed 75%); P1 below:
```
12 the bridge  direct1    [69.9, 71.3, 71.4, 47.9, 50.8, 51.7, 48.8]
02 two steps   direct1    [73.4, 72.6, 75.1, 50.8, 50.5, 50.3, 49.0]
13 two steps   direct1    [66.8, 67.8, 70.6, 48.2, 49.9, 50.7, 49.6]
03 three steps direct1    [68.7, 69.6, 72.4, 49.0, 50.3, 50.9, 49.9]
```
**Diagnosis** ([output](../../results/X14/dev/orient.txt)). My guess was that networks learn only features no turn changes. Half wrong: the part A pilot network puts the natural partner nearer than an exchanged one in 80% of cases and nearer than a reversed one in 63%; X12's `true` 91% and 74%. So which attribute is which is learned from natural pairs, but not when natural and twisted pairs compete.
**Departure from the rule above, stated openly:** the rule allowed one more test, 16,000 steps. I run that, and also a new variant, because the diagnosis points at a needless difficulty: every draw of a kind was a new instance with a new random turn. For a question about chains, the nodes can be fixed representations, as image, sound and text are. New variant: 16 fixed surfaces per seed, no random turn, kind label; items and unlabelled pools are always new. This narrows question 2: composition across *representations met in training*, for new items.
Predictions (own twist nearer in at least 75% across the middle): P4 fixed surfaces, present twist, 4,000 steps: .70. P5 fixed, exchange only (cycle), 4,000 steps: .75. P6 not fixed, label, present twist, 16,000 steps: .35.
Choice, fixed now: if P6 passes, keep new instances (the stronger claim). Else P4, else P5. If all fail, part B is dropped from X14 and reported as not testable here.

**Third pilot outcome, 2026-12-20 07:15 GMT.** P4 (fixed surfaces, present twist): the own twist is nearer in 99.2% across the middle, and matching is 99.7 for it against 52.0 for the other. P5 (exchange only) 98.8%. Both pass; both predictions came true. So what stopped the network was the new instance and new turn at every draw, not the twist.
P6 (new instances, 16,000 steps) is still running. By the choice fixed above it decides between new instances and fixed surfaces.
**Not run, on purpose:** no `chain` or `cut` network has been trained with fixed surfaces, so the forecasts for questions 2 and 3b are made without having seen any such result.

**Design review received, 2026-12-20 07:49 GMT** ([review](../reviews/REVIEW_X14_DESIGN.md): register after fixes). P6 has not finished; its last logged line: `true 13000 [ 0.79   0.097  0.203  3.82  -0.93 ] 2709 s`.
On the reviewer's advice the bar for choosing P6 is now the verdict's own quantity with room to spare: `direct1` must separate the twists by at least 20 points in matching **and** 8 in rule transfer, at the endpoints, besides the 75%. Otherwise fixed surfaces (P4: 46 and 35 points).

**Last pilot outcome, 2026-12-20 08:05 GMT.** P6 (new instances, 16,000 steps, [output](../../results/X14/dev/twist/P6_eval.txt)): the own twist is nearer in 70 to 75% by link, about 73% across the middle; needed 75%. At the endpoints it separates the twists by 21.5 points in matching and 9.4 in rule transfer, just over the added bar of 20 and 8. The 75% condition fails, so **fixed surfaces (P4) are used, by the rule.** My .35 for passing was right to be low.
Correction to the diagnosis above: new instances do not prevent learning a twist, they make it much slower. At 4,000 steps nothing, at 16,000 partly. Chaining over new instances with longer training is a natural later test, not part of X14.
