# Independent agent review of F003 at dafa59e

Prior art checked against daf8fcb and the F001/F002 distinctions in the note. This review concerns only the mathematical separation and finite checks. Prediction before replay, 95% for identical output and optimum six, stop on mismatch. Both hit.

## Packet rows

* PASS Theorem 1. Terminal cylinders must fix every active bit and either the selector or the entire inactive block with matching parity. Hence minimum depth k+1, and an inactive first test raises that bound by one. Query selector next and finish the active block to attain equality in both cases. Averaging gives k+3/2 versus k+1. Distinct orders within a block are possible.
* PASS Theorem 2. Conditioning on a k-set U gives conditional signed mean of (-1)^Y zero unless U is an entire block C, when it equals (-1)^parity(C)/2. Thus k reveals the root and no orientation. Conditioning also on the selector separates signed mean of magnitude one from zero. Constant value k+1 needs only the family parameter.
* PASS Theorem 3. Treat blocks as vertices with edges between disjoint blocks. Each vertex has k+1 neighbors. Each edge has a unique leftover selector, equally frequent by symmetry. Of Q(k+1)/2 edges at most m(k+1) disappear after m misses. For m below ceil((1−1/n)Q/2), more than a single selector's quota survive. Hence even an adaptive deterministic procedure needs another query on some consistent input. Q calls suffice. Single flips about 0 and 1 give A and B respectively because changing selector alone exchanges equal parities there. Baselines known, 2n calls.
* PASS Finite scan. Ran from AXIOM with PYTHONDONTWRITEBYTECODE=1. Exact output follows.

```
.venv/bin/python -m experiments.f003 > scratch/review_f003/out
replay=0
{"k": 2, "ordered": 30, "unordered": 15, "worlds": 32, "best_total": 96, "other_total": 112, "minimax": 6}
{"k": 3, "ordered": 140, "unordered": 70, "worlds": 128, "best_total": 512, "other_total": 576, "minimax": null}
cmp=0
.venv/bin/python scratch/review_f003/check.py
5 0
witness ('12', '13', '14', '15', '23', '24')
6 1656
check=0
```

cmp against results/F003/run.jsonl. Both runs had zero errors or warnings, no observed time or RSS overruns under 60 s and 512 MiB monitoring. Two preliminary attempts to set RLIMIT_DATA raised ValueError before launching any command. Used process-group RSS sampling instead.

## Attack points

1. PASS Adaptive histories. For any possible transcript, every completion of the observed bits induces exactly that transcript by deterministic induction. Fixing a compatible selector leaves at least one free active bit before k. There is no extra information in stopping.
2. PASS Selector skipping at k=2. Four data bits can certify equal parities, costing four even when the first is inactive. Unequal parities force a fifth query. Neither can beat the lower bound.
3. PASS Randomization. The adversary fixes a least-probable label before the draw. Expected regret is (1−p_s)/2 with optimal continuation. Uniform makes this constant. A selector chosen after seeing the draw would change the game.
4. PASS Orientation and oracles. Swaps agree on every indexed law through k but differ on exactly half of inputs. Even a complete input cannot disambiguate them without feedback. A discovery call returns only the requested law, with no common sample IDs, arbitrary conditioning or aggregation. Full-input oracle results have a separate cost model.
5. PASS Finite enumeration. Counts are 5×6 and 7×20. Every iteration checks all roots against the expected vector before displaying the last. Both orientations, dictator and wrong-root checks are active. The DP charges one per surviving world and branches only on nonconstant coordinates. P1–P4 all hit. The code checks informativeness and distinct targets, leaving full swapped-law equality to the proof.

Independent minimax calculation without the repository DP. For k=2 fix first pair 12 by symmetry. Enumerate every ordered distinct sequence of d pairs along the all-negative branch, padding earlier success if necessary. At query i (one-based), a yes leaves r surviving incident edges with distinct selectors. Each other query isolates at most one of them, so r−1 further calls are necessary and sufficient for r positive. Reject sequences with r>1+d−i. Remove incident edges on no and finally require at most one surviving selector. Zero feasible sequences at d=5 and 1656 at d=6, including the witness above. These are the negative and positive depth controls.

**Overall verdict — established as stated.** Critical premises are independent uniform inputs, exact answers, labeled coordinates, unit query costs and the stated information interfaces. None implies sample efficiency, novelty, or extension to unequal costs. No mathematical gap found. Literature unreviewed.
