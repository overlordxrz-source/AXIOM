# Review · F018 (maps between problems, n = 4 exhaustive)

Reviewed by an independent agent, 2026-12-17, with no shared context with the author. Packet: [PACKET_F018](PACKET_F018.md). Reviewer scripts and outputs: `/private/tmp/claude-501/s/351255351757/scratchpad/f018review/` (`indep.py`, `sample500.py`, `cmp.py`, `cls35.py`, `full_indep.json`, `sample500.out`, `run.json`). No repository file other than this one was written.

**Verdict: not established as stated.** The headline K4 number (80.9%, "one extra distinguishing question repairs them") comes from a defect in `nsplit` in the stamped code. With the defect fixed, the registered measure is **28,176 / 90,875 = 31.0%**, so K4 is a **miss**. K1, K3 and K5 stand (with caveats below); K2 stands as the recorded miss. Class 3, 4 (lift) and 5 counts were reproduced exactly by independent code. Corrected Brier: **.181** (3 of 5 hit), not .201 (4 of 5).

Caveats on what stands: (a) n = 4 only, prices in {1,2,3}, so ties are frequent and shares are over enumerated (problem, map) pairs, not over a natural distribution; (b) the controls (K1) are Bellman's principle and relabelling invariance, not findings; (c) "lift" compares optimal costs, not optimal tree sets (the report's Limit 3 is correct); (d) the negative control redraws all prices independently, so the "about half of what chance loses" figure for p ↦ p² depends on that particular null.

## The defect (attack point 3)

`nsplit` (experiments/f018.py) accepts a test t at promise S when `frozenset((a, b)) in Astar(S)`, i.e. when the *partition* t induces on S is one of the optimal partitions. It does not check that *t itself* is cost-minimising. A dearer test that induces the same partition of S is accepted, so the minimum runs over some non-optimal trees.

Minimal case (run with the authors' own solver): f = (0,0,0,1), tests {1, 6, 7} (bitmasks), prices {1: 2, 6: 1, 7: 3}, classes {0,1}, {2}, {3}. V*_P = 2 (test 6, then test 1 on {0,3}); V*_Q = 3 (only test 7 is a union of classes). At S = {0,3}, test 1 (price 2) and test 7 (price 3) induce the same partition {{0},{3}}; only test 1 is optimal. `nsplit` returns 1 by using test 7 there, giving a tree that costs 2.5, not 2. The true least number of class-splitting nodes over optimal trees is 2.

Evidence that needs no reviewer code: on a random sample of 500 problems, the authors' `nsplit` returns **0** in 69 of 396 failures (full enumeration: 14,316 of 90,875). A 0 is impossible in a failure: a tree with no class-splitting node uses only tests that are unions of classes, so it is a Q-tree, so its cost is ≥ V*_Q > V*_P and it is not optimal in P.

Reproduction of the reported number: a reviewer mimic of the defective rule ("any test whose partition of S is optimal") gives exactly **73,481** failures with value 1 (plus 14,316 with 0 and 3,078 with 2), equal to the report's 73,481. So the whole 80.9% is explained by this one defect. Replay identity (below) does not validate K4, because the defect is in the stamped code itself.

A minimal patch of the authors' function (require `price[t] + ... == V(S)` per test) agrees with the reviewer's independent code on all 396 sampled failures.

## Replay

|Step|Result|Evidence|
|---|---|---|
|Stamp|**PASS**|`verify_stamp.sh`: four "Verification: OK", time stamps Dec 18 00:09:24 and 00:09:25 GMT (= 19:09:24 EST, the protocol commit 2de9731). Raw output committed 19:21:41 (e652bb8), report 19:22:03 (5219aba).|
|Code hash|**PASS**|`shasum -a 256 experiments/f018.py` = dd6af346…958b28, matches protocol.|
|Run|**PASS**|`PYTHONPATH=. .venv/bin/python -m experiments.f018 SCRATCH/run.json`, 19:26:22 to 19:35:33 EST (about 9 min). `cmp` with results/F018/main/run.json: byte-identical. Exit 0, stderr empty. This shows the committed output is what the stamped code produces; it does not validate K4 (see the defect).|

## Attack points

|#|Point|Verdict|Evidence|
|---|---|---|---|
|1|V*_Q computed correctly; lift = V*_P = V*_Q; V*_P ≤ V*_Q always|**PASS**|Reviewer's own integer code (C(S) = w(S)·V*(S), quotient built from class masks), full enumeration: 113,259 problems, 347,625 pairs, 256,750 lifts, 90,875 failures, all equal to the report. **V*_P > V*_Q in 0 of 347,625 pairs.** Weighted promises checked by a second route: V*_Q equals the optimal cost of P restricted to the kept tests with uniform weights in 347,625 / 347,625 pairs. Per-pair on 500 random problems (1,524 pairs): V*_P and V*_Q agree with the authors' values in every pair.|
|2|Skip rule "P has no extra test"|**PASS**|A kept test is a union of classes, so it determines its quotient mask and vice versa; distinct P-tests give distinct Q-masks, and prices are positive (truthy). The rule therefore reduces to len(kept) = len(fam). Sample: the authors' skip decision equals the reviewer's in 1,783 / 1,783 partitions; full pair count 347,625 equals step 0 (count.json). The redundant `qprice` min-merge never fires.|
|3|nsplit, ≥ 1 in failures, distribution 1/2/3|**FAIL**|See "The defect". Authors' code: 0 / 1 / 2 = 14,316 / 73,481 / 3,078 (0 is impossible). Corrected (global splitting, as registered): **1 / 2 / 3 = 28,176 / 58,790 / 3,909 (31.0% / 64.7% / 4.3%)**, ≥ 1 everywhere as it must be. K4 (≥ 70%) is a **miss**.|
|4|Random baseline for K4|**PARTIAL** (baseline computed; the registered measure is now itself below the baselines' range of interest)|Over the 90,875 failures: optimal trees have 2 internal nodes in 78,914 and 3 in 11,961, so "exactly one" is usually one of two nodes. A uniformly random *optimal* P-tree has exactly one splitting node with mean probability **23.7%**; every optimal tree has exactly one in **16.1%**; a uniformly random reduced tree of P of *any* cost has exactly one in **29.8%** (33.5% among trees with ≥ 1). *Some* tree of any cost with exactly one splitting node exists in **100%** of failures, so the existential form is trivially satisfiable once optimality is dropped. The corrected 31.0% is close to the any-tree rate; there is no evidence here that optimal repairs are unusually local.|
|5|Independent recomputation on 500 random problems|**PASS** for V*, lift, skip; **FAIL** for nsplit|`sample500.py` (seed 20261217): 1,524 pairs, V*_Q agree 1,524, V*_P ≤ V*_Q 1,524, 1,128 lifts / 396 failures (74.0% / 26.0%). nsplit: authors 0/1/2 = 69/317/10; reviewer and patched authors' function 1/2/3 = 122/256/18 (30.8% exactly one). Full enumeration also done (row 1, 3).|
|6|Wording ("repairs", "CEGAR pattern")|**FAIL**|See list below. Beyond the defect, an exploratory reviewer measure argues against the CEGAR reading: in **14,316 failures (15.8%)** some optimal tree's class-splitting tests never separate two worlds of a merged class *at the promise where they act* (local splits = 0); the abstraction loses because a test absent from Q is cheaper, not because a merged class must be distinguished. A real CEGAR step (split one class into two and re-quotient) lifts in 83,984 failures (92.4%), but only 15,764 (17.3%) still drop some test after the split; the rest simply undo the abstraction. Exploratory, not registered.|

## Other rows

|Row|Verdict|Evidence|
|---|---|---|
|K1 controls (relabelling 113,259 / 113,259; module 5,209,914 / 5,209,914; negative control 37.4%)|**PASS** (by replay)|Replay identical. Not independently recomputed (the negative control depends on the seeded RNG stream).|
|K2 p ↦ p² keeps A*(root) 70.6% (miss)|**PASS**|Reviewer's independent integer code (`cls35.py`), full enumeration: 79,947 / 113,259, equal to the report. A*(root) compared as sets of partitions, as registered.|
|K3 quotient lifts 73.9% (hit)|**PASS**|Independent full enumeration, row 1.|
|K5 one test removed, V* unchanged 78.1% (hit)|**PASS**|Reviewer's independent code: 454,490 / 582,201 pairs, equal to the report and to step 0's pair count.|
|Brier .201|**FAIL**|With K4 a miss: (.0001 + .36 + .25 + .2025 + .09)/5 = **.181**, 3 of 5 hit.|

## Overclaiming wording, with replacements

1. Title "when they don't, one extra distinguishing question repairs them 81% of the time". Replace with: "when they don't, the cheapest optimal tree of P needs two or more class-splitting questions in 69% of cases (n = 4, exhaustive; K4 miss after review)".
2. Table row "Class 4 failures: an optimal tree of P uses exactly one class-splitting node 73,481 / 90,875 80.9%". Replace with 28,176 / 90,875 = 31.0%, marked "corrected after review: the original count accepted non-optimal tests inducing an optimal partition".
3. Forecast K4 "hit (80.9%)" → "**miss** (31.0%; 80.9% withdrawn, defect in nsplit)". Brier .201 → .181.
4. "The repair the abstraction needs is usually a single distinguishing question. This is the CEGAR pattern (one counterexample, one refinement) seen in optimal decision trees." Withdraw. Replace with: "Not supported. In 69% of failures every optimal tree uses two or more tests the abstraction lacks, about the rate a random tree of P shows; in 16% the missing tests never split a merged class where they act. A CEGAR-style refinement was not tested as registered."
5. "It is the result most relevant to HRLR's 'propose a correspondence, then refine it by a falsifying question' and to C001." Replace with "It does not support single-question refinement at n = 4."
6. "Exact transfer happens only along exact maps." Narrow to "Exact transfer held along the two exact maps tested; the two inexact maps tested did not transfer exactly." ("only" is not shown by five map classes.)
7. "Lift … Q's optimal tree is then optimal in P" (protocol) is correct; keep Limit 3's caveat that lift compares costs, not tree sets.
8. Limit 1 "Needed next: … the count of failures needing 2 or more" is now answered (64.7% need 2, 4.3% need 3).

## What follows

* Fix `nsplit` (per-test optimality), re-run class 4 into a new results directory, and record the original 80.9% as withdrawn, not overwritten.
* If a "locality of abstraction error" claim is still wanted, preregister it with a baseline (random optimal tree, random tree) and the local/global split distinction before any run.
* `reach` in the same file uses A* as partitions and would have the same issue if it were ever used to enumerate trees; it is not used in any count here.

## Process note

The reviewer's full independent enumeration (about 1 minute, 16 MB) ran while the replay was running. That is two processes of the reviewer at once; the second was short and light, but it is recorded here against the one-heavy-job rule. No job exceeded 25 minutes; none was killed.
