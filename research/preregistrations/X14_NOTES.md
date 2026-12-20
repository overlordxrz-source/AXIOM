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
