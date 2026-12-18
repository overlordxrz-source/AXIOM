# F026 reading: the local-shuffle scale sweep (prereg stamped 23:54:32 GMT; NOT reviewed)

500 runs (5 cells × 5 block sizes × 20 seeds), stderr empty. Control: at b = 1 every fake equals the real problem
(one distinct (A, M, N) per cell).

|cell|b*|mean relative gain at b = 1, 2, 3, 5, 9|A = M among gapped fakes, b = 1…9|
|---|---|---|---|
|F010 (4,2,8) full|9|.222, .222, .095, .031, .011|1, 1, 1, .17, .80|
|F010 (4,2,8) mid|9|.444, .222, .148, .031, .022|1, 1, .55, .17, .60|
|F010 (5,2,8) full|5|.300, .300, .191, 0, 0|1, 1, 1, –, 0|
|SP CAP g=8|5|.375, .250, .375, 0, 0|1, 1, 1, –, –|
|SP SUM g=8|2|.167, 0, .056, .091, .029|0, 0, .54, 0, 0|

## Forecasts, scored as worded
|#|p|outcome|
|---|---|---|
|W1 control at b = 1|.99|yes|
|W2 gain nonincreasing in b (one small inversion allowed), every cell|.55|**no** (CAP and SUM are not monotone)|
|W3 gap rate ≥ 50% at b = 2, every cell|.50|**no** (SUM: 0)|
|W4 b* < 9 in every cell|.70|**no** (two F010 cells keep a gap rate of exactly .50 at b = 5)|
|W5 F010: A = M ≥ 80% at every b|.65|**no** (.17 at b = 5)|
|W6 b*/g agrees within a factor 2 across domains|.30|**no** (SUM 2 against F010 9)|
Brier .259; 1 of 6. The "shared carrying scale" (W6) is **closed**.

## What it shows
- **In F010 and CAP the gain is carried by coarse structure.** Shuffling losses among inputs within 2 grid steps
  changes nothing in either full-grid F010 cell. The gain weakens at 3 steps and is mostly gone by 5 (of 8). CAP
  behaves the same way: unchanged up to b = 3, gone at 5.
- **SUM is different.** A shuffle within 2 steps destroys its gain, which then partly reappears at larger blocks
  (not monotone).
- **Post hoc pattern (5 cells; NOT a claim).** The cells whose adaptive value reaches the one-input bound (F010, CAP:
  A = M) have gains that survive fine shuffles. The one cell that does not reach it (SUM, A > M) has a fragile gain.
  Hypothesis H-robust: *reaching the one-input bound and robustness to fine-scale scrambling go together*. It needs a
  blind test on cells not used to find it.
