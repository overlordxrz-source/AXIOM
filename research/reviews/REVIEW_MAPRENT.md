# MAPRENT independent agent review

**Established with one model caveat** at 8dbdd4a707207b7e2c625248e23fd431ddb37492. Make the independent side permutations public to both solver and reader before testing. They can be drawn from public coins independent of the inputs after the adversary fixes them. The minimax theorem for adversarial sequences requires care here. If “optional independent randomness” means private coins on each side and only the checked prefix is visible, the first theorem is false. No other discrepancy found. I accepted the ASKMAP §2 and circle premises as requested.

## Packet rows

| Row | Verdict | Evidence |
|---|---|---|
| Three online claims and ceiling | PARTIAL | Adversarial case passes with shared permutations. Private counterexample below. Uniform sampling, independent redraws and the perfect map ceiling pass. |
| Orders and occupancy | PASS | Exact replay of all 1,570 bytes, 49 lines. Independent computation matched all 48 data rows, including rounded values. |

## Attacks

1. **PASS, deleted labels.** Removing known labels only projects the order. The original 2r-edge cycle still governs inference. On a fresh event every known label tests positive, so each unseen first failure has exactly the later opposite unseen candidates. If a known label is held last it cannot save on that event. A known pair on a repeat occupies a separate singleton bucket. At u=1 the sole remaining mate is determined, even if its label is spatially isolated.

2. **PARTIAL, history and minimax.** With fixed independent coins and past reports, two consistent residual maps give identical past checks, replies and actions by induction. Thus the residual bijection under the uniform prior stays uniform. In the two lower-bound distributions, conditional on freshness the new left is uniform among the unseen ones and its image uniform among unseen rights. This justifies applying the one-job lower bound even after interspersed repeats. Summing and averaging over inputs bounds the supremum. The first value is a worst case over sequences. The displayed policy costs C(d) on a particular sequence with d distinct pairs. For uniform arrivals a union bound gives the stated limit. Redraws reset both uncertainties independently.

   **The information available to the reader matters at lines 11 and 23–25.** With shared permutations, the reader knows the randomized candidate list and can signal a rank. The claimed symmetrization then works. Under private coins with just the observed prefix, a uniformly random cell need not give a uniformly random chance of belonging to the reply codebook.

   Concrete instance under private coins only, T=1, r=5, q=4, λ=0. The draft gives 1/25. The actual worst-case optimum is **1/20**. Some first test has probability at least 1/10. Conditional on it failing, each reply induces a probability distribution over the last label along the continuation of positives. These distributions are independent of the actual mate given the fixed prefix and reply, in the sense that the solver uses its own private coins. Each can give probability above 1/2 to only one candidate. Among five possible mates one therefore has probability at most 1/2 of being left last under every reply. Declining cannot improve this bound since a no-request guess independent of the mate can be mixed into each decoder with its no-request probability. The adversary fixes that pair and any extending bijection, forcing at least 1/20.

   For equality choose the first label uniformly from all ten. Index left i and right j modulo five. If the first test fails, group two mates into one symbol and give the other three singleton symbols. For a left start group j−i in {0,1}, and for a right start group j−i in {2,3}. Guess uniformly inside a group. At most one endpoint incurs this half-loss. If the first test is positive, test an opposite label next, then every possible first failure has at most four candidates. This achieves 1/20 with the usual unconditional stopping rule.

   The uniform sampling claim also works with private coins. In the ASKMAP order, only the initial u−q left block (when u>q) can have more candidates than symbols. At each position of that block the failing left is marginally uniform over all unseen lefts by randomizing the left order. Its mate is therefore marginally uniform for any fixed map. Use the same public subset of q right labels there regardless of prefix. When declining with more than one candidate, guess uniformly. Later buckets have at most q candidates. The cases q≥u and u=1 need no secret codebook.

3. **PASS, message restriction and off-support.** The preliminary false draft claimed 7/24 for unrestricted messages at r=3, q=6, λ=1/4. The real draft correctly gives a feasible upper bound of 1/4 by transmitting the full map. In fact the unrestricted optimum in the infinite uniform limit is **5/24**. At the first job buy the whole map only for buckets with d≥2. Otherwise the remaining two pairs are unknown, costing 1/8 in expectation on the next fresh job. ASKMAP gives this residual value under a uniform map, since a prior purchase on a repeat would itself cost 1/4, and there is only one consequential fresh job left. For the matching lower bound use a uniform map. Declining at d≥2 already costs at least 1/2 conditionally. At d=1 declining leaves the residual 1/8. At most three of the nine cells lie in singleton buckets. Once a side first reaches one remaining label, at most three pairs are left, and no earlier removal had d=1. The order of two lefts, two rights, one left, one right realizes three singleton cells. Randomizing the left order equalizes this bound over maps. Thus the cost is (2/3)(1/4)+(1/3)(1/8). With restricted messages the draft's 7/24 is correct. Throughout, the map and compatible reply can be held fixed while varying off-support signs. Only the original cycle rule can authorize inference.

4. **PASS, independent cost and price.** Instead of enumerating permutations or using the formula for h, minimize over the next side from counts (a,b), with zero at either empty side. Removing a left costs b−max(1,min(b,q)−λb) plus the optimum at (a−1,b), and symmetrically for a right. Divide by u² at (u,u). Independently count sequences with d distinct labels as binom(r,d) times the inclusion-exclusion sum of (−1)^(d−i) binom(d,i) i^T over i=0..d. Weight the first d costs by those counts divided by r^T.

   At r=8 and T=100 the resulting excesses are approximately 4.091707766437664 and 1.320535714284592. The latter already includes the per-request cost. The break-even fixed fee is about 2.771172052153073. The unaided finite value lies about 2.24504 × 10⁻¹² below its limit despite identical six-place rounding. Independent redraws give 1225/16 and 175/8. The perfect-map cap follows by expanding the unaided sum. It compares optimal expected bills with free memory. For full replies, as for no replies, the symmetrization needs no shared randomness.

5. **PASS, code and scope.** The script minimizes the conditional one-job bucket bill over labeled orders including known pairs at r=2..4. Singleton contributions vanish. The four-job loop counts distinct pairs for every map and sequence and uses precomputed optimal costs. This checks accounting only. It cannot detect the private-coin issue. The larger cases use the formula and occupancy recurrence. No corpus, map acquisition, timing, maintenance, or novelty result follows.

## Replay

From the repository root, `python3 -B experiments/translate29/rent.py` reproduced `results/MAPRENT/first.log` byte for byte. Changing 4.091708 to 4.091709 in memory broke equality. The independent check is `python3 -B scratch/translate29/rent/ref/check.py`. Free full service cost zero, unit-price service equaled unaided, and replacing the map strictly increased both eight-label bills. Both target programs exited zero with zero stderr bytes, errors and warnings. The scratch forecast hit. No tracked input was changed. Exact replay follows.

```
r q price iid4 stable-limit redraw4
2 1 0 1/4 1/4 1
2 1 1/4 1/4 1/4 1
2 1 2/3 1/4 1/4 1
2 1 1 1/4 1/4 1
2 2 0 0 0 0
2 2 1/4 1/8 1/8 1/2
2 2 2/3 1/4 1/4 1
2 2 1 1/4 1/4 1
3 1 0 37/54 25/36 16/9
3 1 1/4 37/54 25/36 16/9
3 1 2/3 37/54 25/36 16/9
3 1 1 37/54 25/36 16/9
3 2 0 1/9 1/9 4/9
3 2 1/4 23/54 31/72 11/9
3 2 2/3 37/54 25/36 16/9
3 2 1 37/54 25/36 16/9
3 3 0 0 0 0
3 3 1/4 31/108 7/24 2/3
3 3 2/3 37/54 25/36 16/9
3 3 1 37/54 25/36 16/9
4 1 0 149/128 181/144 9/4
4 1 1/4 149/128 181/144 9/4
4 1 2/3 149/128 181/144 9/4
4 1 1 149/128 181/144 9/4
4 2 0 23/64 13/36 1
4 2 1/4 109/128 259/288 15/8
4 2 2/3 149/128 181/144 9/4
4 2 1 149/128 181/144 9/4
4 3 0 1/16 1/16 1/4
4 3 1/4 131/256 107/192 17/16
4 3 2/3 149/128 181/144 9/4
4 3 1 149/128 181/144 9/4
4 4 0 0 0 0
4 4 1/4 111/256 23/48 3/4
4 4 2/3 141/128 43/36 2
4 4 1 149/128 181/144 9/4
r 4 perfect value ceiling 1.256944
jobs 1 unaided 0.5625 with quarter 0.1875 build ceiling 0.375
jobs 10 unaided 1.25548 with quarter 0.478435 build ceiling 0.777045
jobs 100 unaided 1.256944 with quarter 0.479167 build ceiling 0.777778
r 8 perfect value ceiling 4.091708
jobs 1 unaided 0.765625 with quarter 0.21875 build ceiling 0.546875
jobs 10 unaided 3.72706 with quarter 1.161762 build ceiling 2.565298
jobs 100 unaided 4.091708 with quarter 1.320536 build ceiling 2.771172
r 42 perfect value ceiling 34.96792
jobs 1 unaided 0.952948 with quarter 0.244048 build ceiling 0.7089
jobs 10 unaided 8.523988 with quarter 2.188937 build ceiling 6.335051
jobs 100 unaided 33.728654 with quarter 8.961839 build ceiling 24.766815
```
