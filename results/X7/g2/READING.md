# X7 G2 reading (counted seed 7720; protocol research/preregistrations/X7_G2.md, timestamped 03:38:41 GMT before the run)

Exit 0, stderr empty, 70 records, about 4,361 s of solver time in all, one process.

## (a) Uniqueness by z3, untold ("it is a group"), against G1 deduction on the same givens (group O, 10 draws per f)
|f|z3 unique|z3 multiple|z3 timeout (240 s)|deduction complete|mean secs|
|---|---|---|---|---|---|
|.04|0|0|**10**|0|240|
|.05|4|2|4|2|165|
|.06|8|2|0|3|21|
|.075|10|0|0|8|1.4|
|.10|10|0|0|10|0.2|

Every returned table was checked independently: it is Latin, associative and agrees with the givens, and every
"unique" table equals T. There were no unsat results and no bugs. "Multiple" at .05 and .06 means that other group
tables, possibly of other groups, fit the givens, so no tool can complete "a group" there.

## (b) Repair (sample-and-complete), O at 40% givens
|wrong|recovered|wrong accepted|failed|median samples|
|---|---|---|---|---|
|10%|10/10|0|0|107.5 (corrected from 121, review correction 6)|
|20%|0/10|0|**10/10**|1,500 (budget)|

## Forecasts, scored as worded
|id|prob.|outcome|hit?|
|---|---|---|---|
|S1 soundness|.97|all checks pass|yes|
|S2 f=.10 unique ≥ 9/10|.85|10/10|yes|
|S3 f=.075 unique ≥ 9/10|.60|10/10|yes|
|S4 f=.05 unique ≥ 5/10|.35|4/10|no|
|S5 f=.04 timeout ≥ 5/10|.60|10/10|yes|
|S6 at .075, #unique − #deduction-complete ≥ 2|.55|10 − 8 = 2|yes (at the bar)|
|R1 10% wrong recovered ≥ 18/20|.90|10/10 (see deviation 1)|~~yes, on the proportion~~ **not scorable as worded** (review correction 6)|
|R2 20% wrong recovered ≥ 10/20|.10|0/10|no (as expected)|
|R3 no accepted wrong table|.93|0|yes|

~~Brier .077. 7 of 9 statements true.~~ Brier .085 without R1 (6 of 8 true); .077 with R1 counted on the proportion.

## Deviations and disclosures
1. **Repair draws: the protocol says 20 per wrong level, but the code ran 10** (the shared `draws` variable). R1
   and R2 are scored on 10 draws. R1 meets its 90% proportion (10/10); R2's outcome does not change.
2. **`experiments/x7_smt.py` was appended to during the run** (the X7 G3 told functions). G2 had already imported
   the registered version, SHA 82a591db…df571 (`git show f8ad8e5:experiments/x7_smt.py`), and `solve()` is
   byte-identical in the later file.
3. **Concurrent activity during the run** (cost accounting; z3's timeout is wall-clock):
   - z3 "told" probes (niced, about 10 min, one core);
   - the exact told counter probe and the X7 G3 runs (niced, one core, about 40 min including an aborted run);
   - web fetches;
   - Lean and LaTeX compiles (seconds).
   The machine has 10 cores and G2 used one. Timeouts at .04 to .05 may be slightly inflated by contention; this is
   not measured.

## Reading
* **Search is ahead of deduction, but not far.** Exact uniqueness as a group (z3) is reached at f ≈ .06 to .075
  (8/10, then 10/10), and deduction at about .075 to .10. Below .05, z3 cannot decide within 240 s.
* **"Multiple" is real at .05 to .06.** In 4 of 20 instances other group tables fit, so no tool can answer, and
  any "learned" answer there is a guess about *which* group.
* **Repair:** 10% wrong entries are fully recovered by simple sample-and-complete. **20% wrong is not** (0/10
  within 1,500 samples), because clean subsets become too rare. That is a candidate X7 target, but only after a
  stronger repair baseline (z3 with soft givens, MaxSMT) has been tried.
* See [X7 G3](../g3/READING.md) for the told ceiling on the same givens.

## After independent review (2026-12-18, [REVIEW_X7_G2_G3](../../../research/reviews/REVIEW_X7_G2_G3.md)): established with caveats
- **Undisclosed design detail (correction 5):** the 240 s timeout is a **shared budget across both z3 solves**
  (find a table, then block it and solve again), not 240 s each. The contention concern was tested: z3 run
  completely alone still times out on .04 instances (2/2). So the timeouts come from the budget, not the load.
- **Terminology (correction 3):** ".06–.075" is z3's *decision* threshold. The actual uniqueness rates equal G3's
  told rates (see the G3 reading's review section), and the reviewer's classification solver decides every
  instance in ≤ 1.3 s.
- **Repair at 20% (correction 8):** P(a 43-cell sample is clean) = 0.8^43 ≈ 2.2e-5, so 0/10 is what sample size
  alone predicts. **It is no evidence that the problem is hard.** Run MaxSMT before calling it a target.
- Optional hardening (correction 9) is not applied yet: `solve()` should classify the second solve only as sat,
  unsat or timeout/error.
