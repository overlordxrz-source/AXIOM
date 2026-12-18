# F022 reading: the zoom test (prereg stamped 21:09:13 GMT, 2026-12-18; NOT reviewed)

Tests reading (a) of the owner's idea I-1: zoom in, and the best reasoning should settle into one limit shape.
Code `experiments/f022_zoom.py`; raw `run.jsonl` (20 cells, all finished, ≤ 0.8 s each). The control holds: the zoom
code reproduces F021's A and N exactly at (3,2,8), (4,2,8) and (4,2,4).

|cell|grid|θ at g = 2, 4, 8, 16, 32|continuum c|A/F at g=32|N/limit at g=32|
|---|---|---|---|---|---|
|(3,2)|full|0, 0, 1/8, 3/16, **3/16**|1/5 = .200|.977|1.000|
|(3,2)|mid|0, 0, 1/4, 3/16, **3/16**|1/5|.977|.969|
|(4,2)|full|0, 0, 1/8, 3/16, **7/32**|3/13 ≈ .231|.965|.990|
|(4,2)|mid|0, 0, 1/4, 1/4, **1/4**|3/13|.948|.977|

θ is the largest x2 value up to which skipping x1 is strictly better on that branch (branch-local comparison).

## Forecasts, scored as worded
|#|p|outcome|
|---|---|---|
|Z1 first read x2 in every gap cell|.85|yes (x1 ties x2 only in the two no-gap cells)|
|Z2 full grid, g=32: θ within 1/32 of c|.55|yes (.0125 and .012)|
|Z3 mid grid, g=32: θ within 1/32 of c|.50|yes (.0125 and .019)|
|Z4 grids agree within 1/16 at g=32|.70|yes (0 and 1/32)|
|Z5 full: A nondecreasing from g=4; A(32) within 5% of F for (4,2)|.45|yes (3.5%)|
|Z6 N(32) within 3% of its limit, both cells and grids|.70|**no** ((3,2) mid is 3.125% off)|
Brier .226; 5 of 6. Kill criteria not met: θ is stable and the grids agree.

~~**Post hoc observation (not predicted).** On the full grid, θ(g) = ⌊c·g⌋/g **exactly in all 10 cells**: the discrete optimum is the continuum threshold rounded down to the grid. The midpoint grid overshoots by at most one step.~~ *[WITHDRAWN after review: not a law. For (3,2) it is automatic (the branch losses are exact on the full grid). For (4,2) it fails at g = 9 (θ = 1/9, not 2/9), g = 13 and g = 22 (θ = 2/11, not 5/22), with a tie at the crossing (author's check: `rounding_check_after_review.txt`). At g = 2 and 4 the result is forced.]*

## What it means
- **In the owner's language:** the circle does look like the parabola. At fine zoom the computer's best strategy is
  the theorem's strategy, rounded to the grid. ~~On the full grid it matches cell for cell; with coarser queries it is
  off by one step.~~ *[Review: it settles near c, within a step or two; there is no exact rounding law.]* The "enough is known, move on" cutoff is a real limit object (3/13 for (4,2), 1/5 for (3,2)), and
  it was reached from below by refining alone.
- **Exactly:** NUMERIC/EXACT on 20 discretised cells. For K = 2 the branch-local skip threshold of the discrete
  optimum equals ⌊c g⌋/g (full t grid), where c = 8y/(1+8y) is the parity reader's constant. As a side effect, this
  ~~independently confirms the manuscript's threshold c in two cells~~ *[withdrawn after review]*.
- **What it does not show:** universality (reading d). Converging to the manuscript's own reader is what a faithful
  discretisation should do; the preregistration said so. What it buys is a **validated zoom procedure**: refine a
  problem, track the cutoff, check it settles. That procedure can now be applied to a second domain whose limit
  nobody has computed, which is reading (d), and is where a non-constructed invariant could appear.

## After independent review (2026-12-18, [REVIEW_F022_F023](../../research/reviews/REVIEW_F022_F023.md)): established with caveats
The replay matches (20 of 20 cells). The reviewer's own code agrees at (4,2), g = 8 and 16. The constant c is
derived correctly, and the branch-local crossing is the unique minimax threshold. **What stands:** the cutoff
settles near c as the grid refines (Z1–Z5 as scored). **Withdrawn:** the post hoc rounding law and "independently
confirms c" (see above). The kill criteria were not met.
