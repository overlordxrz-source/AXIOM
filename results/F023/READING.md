# F023 reading: the zoom procedure on shortest paths with probes (NOT reviewed)

Prereg stamped 21:18:47 GMT. Amendment 1 stamped 21:19:53, after the registered run. Amendment 2 stamped
21:21:18, before its run.

## 1. As registered: 3 × 3 lattice, 12 edges, independent weights, K = 2 (`run.jsonl`)
A = N = 3 at every g: **no adaptive gain**. All 8 first probes tie; the "switches" are changes among tied options.
~~This is a design flaw: the 10 unprobed edges fix the worst case whatever is probed.~~ *[WITHDRAWN after review: G1 has only 2 unprobed edges at K = 2 and still no gain, so this diagnosis is refuted. The cause is unknown.]*

|#|p|outcome|
|---|---|---|
|S1 gain at every g ≥ 4|.75|**no**|
|S2 values settle|.75|yes (constant)|
|S3 exactly one switch|.35|**no** (2, among ties)|
|S4 switch points stable|.70|yes|
|S5 A/N differs from .769 by > .05|.80|yes (1.0; trivially)|
|S6 closed form = brute force|.97|yes (150 *sampled* states, 0 mismatches; negative control differs)|
Brier .146; 4 of 6.

## 2. Amendment 1: two-route graph G1 and bridge G2, independent weights, K = 2 and 3 (`amend_run.jsonl`)
A = N in all 20 cells. The code check passes (300 + 300 *sampled* states, 0 mismatches; not all states).
- T1 (gain somewhere at every g ≥ 4, p .85): **no**.
- T3 (switch points stable): yes.
- T5 (code check): yes.
- T2 and T4 are vacuous: there are no gap cells.
Brier .262 on the 3 scorable.

## 3. Amendment 2: coupled weights, brute force, K = 2 (`coupled_run.jsonl`)
|graph|coupling|A/N at g = 2, 4, 8|
|---|---|---|
|G1, G2|BOX (control)|1, 1, 1|
|G1, G2|ORD (nondecreasing along each route)|1, 1, 1|
|G1|SUM (total weight fixed)|A = N = 0 (two probes settle it)|
|**G2**|**SUM**|**1, .667, .833**; exploratory g = 16: **.846** (A = 11/16, N = 13/16)|

|#|p|outcome|
|---|---|---|
|U1 box control A = N|.97|yes|
|U2 ORD gives a gain|.70|**no**|
|U3 SUM gives a gain at every g ≥ 4|.55|yes (G2)|
|U4 a single cutoff|.40|**no** (2 or 3 switches)|
Brier .213; 2 of 4.

Policy in G2 + SUM (g = 16): probe a2 first (or b1, by symmetry). Then probe a1 if 1/16 ≤ a2 < 13/16, and b1 if
a2 ≥ 7/8 (both optimal in between). That is two cutoffs and a three-band policy, unlike F010's single cutoff.

## What it means
1. **Shortest paths with independent weights and worst-case regret show no adaptive gain at all.** This holds in 3
   graphs, at budgets 2 and 3 and at every resolution. In the owner's language: if every road's length is
   unrelated to every other's, the opponent can always answer a probe in a way that teaches nothing usable, so
   planning the probes in advance is just as good. This looks like a known phenomenon in robust optimisation
   (static solutions are optimal under "rectangular" uncertainty: Ben-Tal et al. 2004, cited from memory,
   unchecked). It is not claimed as new.
2. **A gain appears only when observations constrain each other, and not for every kind of constraint.** A fixed
   total weight (a conservation law) creates one; ordering the edges along each route does not. So the
   "stalling-response" hypothesis (a gain needs observations that constrain each other) survives in weakened form:
   coupling is necessary here but not sufficient, and the type of coupling matters.
3. **For reading (d), the zoom comparison has little to compare yet.** The only gap cell (G2 + SUM) is not settled by
   g = 16 (.833 → .846), ~~and its policy shape (two cutoffs) differs from F010's (one)~~ *[review: not on one metric; F010 itself shows 2 switches at g = 32 under F023's switch count]*. ~~The g = 16 ratio is 11/13. That the denominator is 13 (as in F010's 9/13 and 3/13) is noted only as a coincidence to check at g = 32. It is **not** a claim. No shared principle predicts it.~~ *[Deleted after review: the 13 is just N·g at g = 16.]*
4. **The cross-domain lead** is in item 2, not item 3: *which couplings between observations create adaptive value*.
   That question can be compared across domains without numerology. F010 (order in a reading task) has a gain;
   route order in shortest paths has none; a conservation law in shortest paths has one. Next: a single principle
   that predicts these three outcomes *before* computing a fourth.

## After independent review (2026-12-18, [REVIEW_F022_F023](../../research/reviews/REVIEW_F022_F023.md)): established with caveats, for the computed cells only
- All six result files replay exactly; all stamps verify offline. The receipt folders for F023 and its two
  amendments were untracked; they are now committed. There is no closing manifest, so the timing of the runs rests
  on file and commit times.
- The reviewer's own code agrees on G2: A = N = 1 for independent weights at g = 4; fixed total weight A/N = 1/2
  versus 3/4 at g = 4, and 5/8 versus 3/4 at g = 8.
- **Scope, narrowed.** "No gain with independent weights" holds in the computed cells (lattice K = 2; G1 and G2,
  K = 2 and 3; g ≤ 32; also at odd g per the reviewer).
  - It is **not proved in general**. A fixed-answer adversary proves it in some cells but not in G2 K = 3, or in G1
    K = 2 at odd g.
  - About 6,500 random small instances (reviewer) showed no gain, but that search had no positive control.
- **U4** Brier is .213 as scored; .263 if U4 is scored against F023's switch metric applied to F010.
- Withdrawn: the "design flaw" diagnosis, the 11/13 remark, and the one-versus-two cutoff comparison (see above).

**Correction (2026-12-19, from F024's extension check):** "order along each route gives no gain" holds at **K = 2
only**. With K = 3, route order gives a gain on G1 (A < N at g = 2 and 4; `results/F024/extend_check.jsonl`).
