# Independent review of LINKFORM

I began with results/LINKFORM/REVIEW_PACKET.md. The earlier calibration draft failed on equal scores with disjoint intervals and on a sample bound for any unseen failure. Those were tests, outside the main result.

Before replay I expect all four published outputs to agree at the level of objectives and extrema (0.85). A contradictory independent certificate, a nonzero exit or any changed objective stops a pass. Recheck direction, dual signs, projected errors and three-row cycles with exact arithmetic, including altered inputs.

## Evidence and verdict

**Established with caveats** for the finite theorem and the descriptive calculations. The forecast hit. No objective or bound failed replay. This review covers the packet, registration, code, archived inputs, outputs and the mathematical argument in research/foundations/H1/LINKFORM.md. It does not certify external provenance, chronological priority of forecasts, novelty, or performance on new observations.

| Packet row | Replay command from AXIOM | Result |
|---|---|---|
| Fit | `python3 -B experiments/LINKFORM/run.py` | PASS. All 3 lines identical to replay.jsonl, including upper and lower certificates. |
| Check | `python3 -B experiments/LINKFORM/check.py` | PASS. All 8 lines identical to check.log. |
| Cover | `python3 -B experiments/LINKFORM/orders.py` | PASS. All 3 lines identical to orders.jsonl, all 290 ranges independently checked. |
| Errors | `python3 -B experiments/LINKFORM/predict.py` | PASS. All 20 lines identical to project.log. First 8 equal predict.log. |

All four exit codes were 0, with 0 stderr lines and 0 warnings or errors. Replay stdout and stderr were redirected separately to scratch/linkform_review/{run,check,orders,predict}.{out,err}. The original first.err records a genuine Z3 Boolean-expression failure in assert_and_track, consistent with the earlier zero feature difference. The explicit Boolean cast in the reviewed version covers that case. No results taken from the failed run.

Exact check.log lines 1–8 follow.

```
competition [('constant', 50.0), ('reciprocal', 35.0), ('difference', 23.5), ('roles', 21.5), ('opponent', 18.5)] abstain
scholarship [('constant', 30.0), ('reciprocal', 25.0), ('difference', 25.0), ('roles', 25.0), ('opponent', 25.0)] abstain
vacation [('constant', 20.0), ('reciprocal', 5.0), ('difference', 5.0), ('roles', 5.0), ('opponent', 0.0)] reciprocal
3 labels positive, reverse mismatch, 3 rejected certificate mutations
4 labels positive, reverse mismatch, 3 rejected certificate mutations
17 labels positive, reverse mismatch, 3 rejected certificate mutations
no pairwise conflict, 3-row cycle requires 2 orders
PASS nonlinear calibration
```

Exact project.log lines 1–20 follow.

```
competition Counter({3: 272})
midpoint MAE 3463/272 12.7316 max 43 within10 126
flat MAE 3415/136 25.1103 max 50 within10 56
row MAE 42247/2040 20.7093 max 352/5 within10 68
column MAE 2661/170 15.6529 max 839/15 within10 116
add MAE 9578227/1105680 8.6627 max 178814/4065 within10 177
reverse MAE 817/68 12.0147 max 63 within10 176
blend MAE 1155619/130080 8.8839 max 167774/4065 within10 182
midpoint projected MAE 3463/272 12.73162 improved 0 worse 0 max 43 within10 126
flat projected MAE 5947/272 21.86397 improved 68 worse 0 max 50 within10 60
largest gain 26 bounds, row, column (0, 24, 16, 0)
row projected MAE 16259/816 19.92525 improved 42 worse 0 max 352/5 within10 70
largest gain 138/5 bounds, row, column (0, 29, 9, 2)
column projected MAE 20381/1360 14.98603 improved 21 worse 0 max 839/15 within10 121
largest gain 419/15 bounds, row, column (75, 100, 0, 8)
add projected MAE 9578227/1105680 8.66275 improved 0 worse 0 max 178814/4065 within10 177
reverse projected MAE 3135/272 11.52574 improved 17 worse 0 max 56 within10 177
largest gain 20 bounds, row, column (21, 63, 13, 6)
blend projected MAE 19602613/2211360 8.86451 improved 1 worse 0 max 167774/4065 within10 183
largest gain 4291/813 bounds, row, column (21, 63, 13, 6)
```

### Independent attacks

**PASS — source and direction.** Read the three decompressed spans in the local database directly. In 693323 the caption explicitly gives row-player wins on Open maps. The 17 column labels in order equal the row labels. With diagonals and Overall dropped, (0,1) and (1,0) give 53 and 51. The extreme reverse discrepancy is 63 points for (13,9) and (9,13), with 77 and 86. These percentages do not imply complementary reverse outcomes. The first schedules of 95716 and 95714 give 5 DACB, 5 ACBD, 6 CBDA, 4 BDAC and 1 AOH, 3 AHO, 3 OHA, 3 HAO, respectively. Counting individual votes gives upper triangles AB 50, AC 70, AD 25, BC 20, BD 75, CD 55 and AH 40, AO 70, HO 60. Reverses on the ballots are complementary. Conclusions concern the archive only.

**PASS — independent certificates.** My script `python3 -B scratch/linkform_review/gaps.py` imports no project code and no solver. It exited 0 with empty stderr. I rebuilt sparse signed features and evaluated every same-curve pair with nonincreasing score, including ties. Largest observed inversions in the stored solutions are [100,70,47,43,37], [60,50,50,50,50], [40,10,10,10,0]. Halving gives exactly check.log lines 1–3. Each positive optimum has a positive integer combination of within-group differences at least that large summing to zero in every coordinate. I checked the mirrored envelope directly on every score, including monotonicity and a sum of 400 in quarter-point units at opposite scores. I also recomputed the first acceptable family, since check.py prints the stored selection. Transposing the competition makes the first constant lower witness compare 0 against 88 instead of 100 against 0. It was rejected. Raising the reciprocal lower witness's second weight from 2 to 3 was also rejected. The clean and broken controls at 3, 4, 17 labels, three-row cycle and nonlinear check all passed. A pairwise-only compatibility method would incorrectly give one order instead of two on the cycle.

**PASS — no smaller cover.** For each row pair below, in zero-based indices, the columns force strictly opposite orders at radius 10.

| Rows | Columns | First row | Second row |
|---|---|---|---|
| 0,4 | 11,12 | 78,100 | 94,66 |
| 0,5 | 7,6 | 64,95 | 88,41 |
| 4,5 | 7,10 | 44,69 | 88,63 |
| 7,9 | 3,1 | 26,50 | 43,9 |
| 7,10 | 5,0 | 13,40 | 44,13 |
| 9,10 | 11,12 | 57,81 | 75,49 |

This gives disjoint conflict triangles {0,4,5} and {7,9,10}. Even deleting one whole observation row while retaining the columns leaves a triangle. Thus three groups are necessary after every single-cell deletion. The three compatible masks 129869, 1042, 160 partition all rows and prove sufficiency. Separately I used source removal on directed graphs for subsets and took the downward closure of all pairwise unions of maximal compatible groups. There are 13079 nonempty compatible subsets, seven maximal ones and 83200 subsets coverable by at most two orders including the empty set. Scholarship yields 8 compatible, 4 maximal, K=2. Vacation yields 7 compatible, 1 maximal, K=1.

**PASS — cell deletion and leakage.** For each omitted row and each group budget I used the independently computed coverable complements to find minimal companion sets, 55 total for the competition at K=3. Removing a redundant companion cannot create a cycle. Once a strict subset can cover its complement, any intermediate subset within the original group can too, by restriction of that cover. Only sets excluding the target row enter these tests, and the target row's retained edges omit the target column. I substituted every integer from 0 to 100 and tested acyclicity directly, bypassing the formula for bounds. All stored extrema agree. K remains 3, 2 and 1 on all 272, 12 and 6 deletions, respectively. Competition widths sum to 16928, median 64, range 24–100, and 17 have both extreme endpoints 0 and 100. Exactly three convex hulls have missing integers.

| Cell | Hull | Infeasible inside hull | Truth |
|---|---|---|---|
| 0,5 | 0–100 | 74 | 93 |
| 10,5 | 0–64 | 34,35 | 44 |
| 11,5 | 0–63 | 32–35 | 56 |

**PASS — losses.** Independently subtracting the held-out value from row, column and global totals and dividing by 15, 15 and 271 gives exactly the printed raw and clipped MAEs, maxima, within-10 counts and improvement and worsening counts for all seven estimators. Truth is inside each hull here, so changed forecasts equal strict improvements. Projection can return a value between components. The clipped additive rival's MAE stays 9578227/1105680. The comparison is adaptive and descriptive. The reverse entry remains visible. This does not measure future performance.

For the supplementary partial.py review I expect exact agreement on row and column counts and all five seeded totals (0.9). Stop a pass on divergence or a failed clean or broken control.

**PASS — partial table rejection.** Forecast hit. `python3 -B experiments/LINKFORM/partial.py` exited 0 with 0 stderr lines, errors or warnings. All 21 lines matched results/LINKFORM/partial.log byte for byte including PASS after the clean and crossed controls. Independently, `python3 -B scratch/linkform_review/subsets.py` with 0 errors or warnings scored row unions using sorted pairs and topological sorting, and induced column subsets by dynamic programming (an acyclic subset is empty or admits removal of a sink leaving an acyclic subset). It rebuilt every one of the 10000 shuffled prefixes from sorted keys, using the same seeds 0 through 1999. All totals match. The exact complete row and column counts use 16k observations for k chosen rows or columns, since each lacks its diagonal. With complete columns, every forcing row for a comparison of retained columns remains present. The scattered estimates use nested prefixes, so counts at successive budgets are dependent. These are descriptive detection rates for failure of one common opponent order at radius 10 on this table. An observed cycle rejects globally. Absence of one establishes only compatibility of the observed subtable.

```
k subsets row_reject col_reject
0 1 0 0
1 17 0 0
2 136 21 8
3 680 231 111
4 2380 1216 706
5 6188 4057 2734
6 12376 9540 7220
7 19448 16668 13798
8 24310 22299 19757
9 24310 23248 21641
10 19448 19050 18340
11 12376 12276 12067
12 6188 6173 6136
13 2380 2379 2376
14 680 680 680
15 136 136 136
16 17 17 17
17 1 1 1
scattered of 2000, budgets 32 to 160 by 32 [13, 178, 662, 1301, 1755]
PASS
```

### Proof review

**PASS — strict order, exact minimax and mirror.** Assume finite records and r nonnegative. At any attained score the greatest required lower endpoint up to and including that score is permissible precisely because a larger lower endpoint than the current upper endpoint forces a strictly greater score. All ties are handled together. At a gap of exactly 2r the common endpoint is allowed. A fit at the reflected records gives two increasing-in-the-weak-sense predictions inside each interval after complementing the second. Averaging imposes symmetry, including H/2 at zero. Strict feasibility fails precisely when the difference hull contains zero, by projection of zero onto the compact hull when separated. Eliminating affine dependencies until the augmented columns are independent preserves the sum and nonnegativity and yields the rational certificate for rational inputs. In a finite list only finitely many bottleneck values exist. Every cancellation with all gaps strictly greater than 2r obstructs a fit and every infeasibility supplies one. At half the largest bottleneck no obstruction remains. Each new solver cut excludes the current trial, and previously imposed cuts cannot recur after scaling to integers.

**PASS — worst case and threshold coordinates.** On the even-H all-midpoint transcript, changing one hidden directed entry to H forces an error at least H/4 on that reverse pair by the triangle inequality. For half-integral r, take the feasible half-grid response before any symmetrization. For each doubled level q from 1 through 2H, the scores with responses below q lie strictly below the scores at or above q. A midpoint of these bounding scores is ordered in q, with empty classes handled by external thresholds or arbitrary ordered thresholds for an empty group. Finitely many active strict margins can be scaled simultaneously, including mirrored records. Conversely the lower and upper margins force the threshold count into [l,u]. If both copies pass, their symmetrized average passes, even if it is off grid.

**PASS — uniform leave-one-out.** Each sampled record, with its reflection when applicable, gives one convex set in the stated D coordinates. The ordering constraints are fixed. In the infeasible case the finite convex intersection proof applies to the whole family. Only deletion of a record represented in a failing subsystem can restore feasibility, giving at most D+1 possible bad deletions. The initial text called this bound sharper. With d=17,H=100,G=1 it gives 218 compared to 36 records from 2(d+1), so that comparison was false. I reported this and confirmed the correction in §2. No change to the probability bound. In the feasible case the open ball below the optimum must occur in every infeasible subsystem after adding it. At most D records therefore suffice to force the same optimum norm. Any deletion outside them leaves the original optimizer feasible and still optimal, hence unique by strict convexity. At zero norm it cannot change. Open balls are allowed because the finite intersection proof needs only convexity. Choosing a uniform (k+1)-subset and a uniform deletion gives each training subset and remaining test record the same probability. A returned fit missing at least ηN records fails on at least ηN/(N−k) of the remaining population. This proves the claimed joint bound and the stated implication for η>0. It does not bound conditional failure given acceptance alone or simultaneous accuracy on all unseen records. This is a proof about a specified minimum-norm learner. It is separate from the implemented finite solver and the post hoc sampling experiment.

**PASS — missing values.** A forced arc is exactly a comparison of disjoint ordered response intervals. A topological order admits the running maximum fit separately on every row. At a hidden cell each new arc is incident to its column. A simple cycle with one new arc violates one of the path bounds. With two new arcs its predecessor and successor already have a gap greater than 4r in the retained row, forcing a shortcut that would already make a cycle. Thus the bounds suffice within each companion set. Extreme values determine the minimax real-valued absolute-error point even for a disconnected set. Clipping is safe only when the true response lies within the global bounds. The row conflict triangles and constructive fit establish this condition here.
