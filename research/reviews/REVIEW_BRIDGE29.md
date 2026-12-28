# BRIDGE29 independent review · 29 December 2026

**Established with caveats.** The product theorem, equality examples, and the three registered decisions below hold in their stated settings. Several secondary matching scores depend on tie resolution. This covers FREE_DEADLINE, BRIDGE29 sections 1–4, match.py, ding.py and free.py only. No external novelty check, model run, new blind test or verification of when the registration was written. Earlier THREE1 and LOST2 decisions are unchanged.

## Proof audit

- **PASS, two tasks.** On a fixed input x, an inspected-coordinate transcript defines a subproduct. If a reduced first tree spends A, all children of the final test are leaves and at least one gives an answer different from the one at x. Substitute that child's value in x alone. A joint tree skipping this coordinate on x would have the same transcript on that changed input. Thus the union of the two sets of inspections has size at most A+C−1, also immediate for a shorter first path. Independently E≤A+B by concatenation. For C≥A+1 the latter gives E−C≤B−1, and for C=A the joint tree meets the first deadline itself. This uses integral unit costs, A,B≥1 and uniquely determined answers.
- **PASS, many tasks.** Restricting to the previous transcript only fixes coordinates. Simulate an original optimal tree, skipping known tests, to see that each new price is ≤r_i. Every phase spending r_i contributes a distinct mandatory coordinate of the original joint computation, by the same one-coordinate substitution. If h phases attain r_i, the first phases pay at most Σ(r_i−1)+h and replay of the joint tree costs at most C−h, input by input. Conditional optimal continuation is no worse on that transcript in worst case. Constants must be removed before taking the sum. This is a strategy guarantee for reduced trees, with no arbitrary padding.
- **PASS, equality.** The indicated all-selectors-on input forces n selector inspections and b. Every strategy meeting the deadline spends its entire budget on these on this path. If b preceded the last selector on this path, flipping that selector alone would leave c unknown at the deadline. The all-ones input therefore follows the same path through b, where both c and all extras are still mandatory for G. The G lower bound from all ones and the joint upper bound by endpoint comparison coincide at n+2. With disjoint copies, induction along the all-ones path leaves each next block untouched. Fix all other blocks to ones in the current phase. The same exhaustion argument precludes *any* inspection outside the current block there. The final AND needs the remaining endpoint and n extras per block. Joint cost follows from sensitivity of the AND at all ones. Equality is for that order with unequal individual prices.
- **PASS, independent checks.** For n=1, on reading b first and seeing 1, the remaining F is s OR c, which still needs two reads in the worst case. Analogous for c. Reading an extra first leaves F unchanged. Thus s must be first, and with s=1, b second. G still needs c and the extra bit in the worst case. A separate exact enumeration on the 256 inputs with k=3,n=1 gave `F1 F2 G joint min-seq max-seq [2, 2, 6, 6, 8, 8]`. It minimized and maximized over first-phase policies meeting each conditional price, stopping on determined outputs. The blind preliminary false argument was rejected before opening the packet.
- **PASS, exact replay.** free.py returned `Duplicate and constrained controls passed` and rows `1 2 3 3 4`, `2 3 4 4 6`, `3 4 5 5 8`, `4 5 6 6 10` in n,A,B,C,E order. The recursion splits only nonconstant coordinates. The sentinel exceeds the largest depth here. Constrained control (x,y,x AND y) has A=1,B=C=2,E=3. The last coordinate cannot be changed in isolation. Duplicate control has all costs 2.

## Saved matching analysis

**PASS, primary results.** The state array (114,4,3072) matched the original THREE1 file byte for byte. experiments/reader/three1.py orders near, filled, far by far-note keys and steps 0,8,15,29. The twelve sorted kinds split cyclically into batches of 12,13,13 cases, both views kept together. Candidate order was shuffled with seed 29. Each batch builds its own label-free scores. Training uses only the other eight kinds. Kind is used to construct the split, rotate wrong labels within kind, and aggregate. Version aligns records. Neither enters the scoring features. Batch centering, scaling and shared TF-IDF vocabulary require the whole batch. Assignment also assumes each candidate is correct exactly once. No label leakage found in these steps. The within-kind rotation retains topic information and need not be near chance.

I independently rebuilt scores in original column order, solved augmented least squares for the ridge coefficients and used NetworkX general maximum-weight matching with integer weights rounded after scaling by 10^10. Each hit got weight 1/(12 × kind size) per view. Rechecking each saved optimum in floating point with one chosen edge forbidden exposed the ties below. Permuted identity and cyclic false labels produced all and zero hits.

| Held method | Independent mean | Joint A | Joint B | Joint mean |
|---|---:|---:|---:|---:|
| Fusion | .354167 | .513889 | .423611 | .468750 |
| Step 29 | .430556 | .395833 | .638889 | .517361 |
| Lexical mean | .239583 | .291667 | .187500 | .239583 |
| All-feature learner | .434028 | .381944 | .611111 | .496528 |
| Lexical learner | .229167 | .201389 | .270833 | .236111 |
| Hidden-only learner | .434028 | .444444 | .694444 | .569444 |
| Wrong training | .368056 | .312500 | .583333 | .447917 |

- **Assignment gate passes.** Fusion gains 11.4583 points with both views positive (independent A .402778, B .305556). Full 38-way fusion .225694 → .347222. Changing from independent to joint can help here. Step 29 alone is stronger than fusion on average.
- **Learning gate fails.** The primary learner loses 2.0833 points against the strongest fixed joint rival, step 29. Hidden-only gains 5.2083 points against that rival with both views positive. It is secondary, with no corresponding hidden-only wrong-pair learner in this comparison. The row/column contrasts are redundant for joint selection given fixed weights, since adding row or column constants preserves assignment sums. They may change fitting.
- **PARTIAL, uniqueness of secondary scores.** Seeded replays reproduce the recorded scores. On B the fund versions at zero-based indices 15 and 20 interchange “won” and “lost” in otherwise identical phrases. Their character and step-0 rows are identical. Switching equally optimal assignments changes held B character .256944 → .215278, held B step 0 .312500 → .291667, full B character .159722 → .201389 and full B step 0 .187500 → .166667. A held A word tie leaves accuracy unchanged. No other ties were found within 10^−10 in total score when individually excluding each chosen edge. No gate depends on these ties. The two views of the same kinds are paired, with no independent-sample inference.

## Saved reader analysis

**PASS, controls and negative decision.** ask.py and inside.py agree on step order. I independently checked the top-digit subset and row ordering against results/LOST2/run.jsonl, y, W, grouped folds with no split group, normalized finite probabilities, and reconstructed the null labels from real A with the original seed. Null, transient and sustained modes share those labels. Transient and sustained agree on middle probabilities. Transient and null agree after step 39. In the generator, outer held-out answers are excluded from same-kind fitting and model selection. No model or reader was refitted.

An independent per-example vote count, steps 22,29,33,36,39 against 44, gave the following. Gains and losses compare to 44.

| Kind | n | Fire | Changed | Gained | Lost |
|---|---:|---:|---:|---:|---:|
| ratio | 2500 | 2300 | 30 | 20 | 9 |
| rest | 2492 | 1587 | 188 | 46 | 47 |
| digit | 2477 | 1567 | 47 | 21 | 13 |
| count | 2496 | 1704 | 86 | 42 | 34 |

Equal-kind mean gains in percentage points over last and A were +0.260839 and +3.830532. Three kinds improved on both. The >1 point requirement over last fails. Null, transient, sustained versus last were −0.010177, +2.750906, +0.049853 points, passing the control rule. Three-vote sensitivity gave +0.311104 and +3.880796 points, also below the requirement over last. The controls compare to last. Sustained beats A by 2.321 points. Both same-kind readers use output-derived features, so this analysis demonstrates neither early stopping nor internal belief. The score replay uses local scratch/lost2/read/*.npz, not just the published-in-repo text logs.

## Reproduction and limits

From repo root, with numerical libraries limited to one thread, ran `python3 -B experiments/bridge29/free.py`, similarly ding.py and `python3 -B -c "import experiments.bridge29.match as m; r=m.evaluate()"` with an additional equality assertion against matches.json. All three stdout logs matched byte for byte, all predictions matched, zero stderr bytes each. The independent scripts and logs are in `scratch/bridge29-review/mine/` (local only). Run `python3 -B scratch/bridge29-review/mine/<name>.py` for gaps, ding_four or seq. All three completed with zero stderr bytes. The local source hashes are in sources.sha256.

Two earlier diagnostic failures are preserved. rebuild.py stopped on one assertion after finding three alternative assignments, all explained by the fund ties. gaps.py checks those exceptions and tests all selected edges. ding_rebuild.py reproduced the four requested kinds then looked for an unrequested fifth kind (real_diff.npz) and raised FileNotFoundError. ding_four.py limits the loop to the four registered kinds. No registered input was missing. These are secondary analyses on reused cases, with no claim of solver savings, transfer to fresh data or novelty.
