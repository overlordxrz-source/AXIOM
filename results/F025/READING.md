# F025 reading: real versus shuffled fakes (prereg stamped 23:51:30 GMT; NOT reviewed)

Code `experiments/f025_fakes.py`, summary `summary.txt`: 12 real cells, each with 20 fakes (per-input losses permuted
among inputs). Stderr empty.

## Forecasts, scored as worded
|#|p|outcome|
|---|---|---|
|R1 real F010: ρ = 1 in all 8|.95|yes|
|R2 fakes: A = M in < 50% of fakes with M < N|.65|**no** (56/103 = 54%)|
|R3 fakes: mean ρ < .7|.60|yes (.611)|
|R4 every real cell's ρ ≥ its fakes' 90th percentile|.55|**no** (10/12; the CAP fakes have no gap at all, so ρ is undefined)|
|R5 fakes have M < N in ≥ 80% of draws|.60|**no** (103/240 = 43%)|
Brier .25; 2 of 5.

## What the numbers say
- **Fully shuffled fakes usually lose the gap altogether** (a saddle appears). F010 K = 2: fakes have a gap in 8/80,
  the real cells in 4/4. CAP: fakes 0/40, real 2/2. SUM: fakes 10/40, real 2/2.
- **When a fake keeps a gap, it usually still reaches the one-input bound.** In F010 fakes, A = M in 55 of the 64
  draws with M < N (86%).
- **The two shortest-path couplings differ.** SUM fakes: A = M in 1/39. And the real SUM cell at g = 8 does not reach
  the bound either (ρ = .5).

## What it means (corrections to my own framing, before review)
1. **"A = M" is not a distinctive property of F010's logic.** It is mostly carried by F010's *observation geometry*
   (ordered inputs and their fibres): shuffled losses on the same geometry reach the bound 86% of the time when a
   gap exists. Reading (c) did its job here: the fake removed a candidate.
2. **"Real problems have gaps, fakes do not" is largely by construction.** A full shuffle makes observations
   uninformative about losses, so adaptive and fixed readers both fail equally and a saddle appears. Two further
   effects:
   - the real cells were *selected* as gap cells (preregistered as such), so their fakes regress;
   - the unselected rate in F010 is 18/20 real cells with a gap (F024), against 59/160 fakes (g = 8 cells only).
3. **Improving the fake** (the owner's "then improving that"): the null must keep observations informative and
   destroy only structure beyond some scale. Next, F026: shuffle losses only within blocks of nearby inputs, sweep
   the block size, and find the scale at which the gap and A = M break. This is reading (b) (differences by
   distance) combined with (c).

## Review corrections (2026-12-19; [REVIEW_F024_F027](../../research/reviews/REVIEW_F024_F027.md): established with caveats)
- **"Fully shuffled fakes usually lose the gap (a saddle appears)" is scoped.** Saddles appear in 137/240 = 57%
  pooled: CAP 40/40, F010 K = 2 68/80, F010 K = 3 28/80, SUM **1/40**. SUM fakes lose the gap *without* a saddle
  (29/39 have M < N), so the stated mechanism is wrong for SUM.
- **"A = M carried by observation geometry (86%)" is scoped by K:** 48/52 at K = 3, but only 7/12 at K = 2. The
  K = 2 evidence is thin.
- Header date: the prereg says 2026-12-19, but it was stamped 2026-12-18 23:51 GMT.
