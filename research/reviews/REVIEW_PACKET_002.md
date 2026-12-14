# Review packet 002: E002 (learned blind route selection, H1-R2)

## Claim (exact scope)
On the AXIOM universe u0.1.0 test split (1116 instances, 10 strata, equal count per (stratum, size) cell, budget 5e6
ops), with the frozen route library {csp.direct, csp.2sat_scc, csp.xor_gauss, graph.direct, graph.hops_sat}:
1. The learned selector M costs 0.174× always-direct (A0b), arithmetic ratio of means in ops, CI [0.114, 0.233];
   CPU 0.145×; ex-parse 0.157×; zero verified wrong answers; it answers 1112 vs A0b's 1077.
2. The saving is carried entirely by tseitin_odd: without that stratum M/A0b = 1.092 [1.061, 1.163] ops.
3. M vs the best static order S*: 1.098 [1.065, 1.178] ops but 0.975 [0.950, 0.984] CPU (no robust direction).
4. M/A2 (oracle) = 1.123 [1.082, 1.221] ops, so H1-R2(a) is NOT met at the preregistered epsilon = 0.15.
5. M and M- (no group features) choose identically on all 1116 instances; M-/M = 0.953 in ops.
6. Prediction score 8/13 as written in the registry.

## Dependency chain
| step | file | claims | replay | expected |
|---|---|---|---|---|
| 1 | `experiments/registry.json` (E002) at commits 7f90b26, 2fb0809 | preregistration and amendments precede data | `git log --format='%h %ci %s' -- experiments/registry.json results/E002` | registry commits before results commit 53448d0 |
| 2 | `results/E002/meta_*.json` | data produced at commit 2fb0809, clean tree | `cat results/E002/meta_train.json` | commit 2fb0809, dirty false |
| 3 | `experiments/e002_route_selection.py analyse` | summary.json reproduces from raw | copy results/E002 to scratch, run analyse on the copy | identical numbers to claims 1-5 |
| 4 | `axiom/selection/features.py`, `tree.py` | features charged, no canonical access | `.venv/bin/python -m pytest -q` | 39 passed |
| 5 | raw_test.jsonl verdicts | correctness counts | count `verdict.correct == false` among answered routes | 0 |

## Premises not proved here
- The oracle verifiers are correct (reviewed in REVIEW_001 for E001/E001b; not re-reviewed for csp_3sat/tseitin_flip/graph_widest).
- Op unit comparability across algorithms (charter); route op charging was audited in REVIEW_001/001b.
- Bootstrap stratified by cell is an adequate CI for ratio-of-means with heavy-tailed censored costs.

## Attack points
1. **Arm composition** (`compose`, `walk_cost`, `shared`, `xp`): is any arm undercharged or overcharged? Especially
   (a) the parse shared correctly, (b) detection cost (failed CSP parse on graph texts) charged to all blind arms,
   (c) fallback cost on refusal, (d) ns metric composed from `ns - ns_stages_last.parse` (median ns vs last-run stage ns).
2. **Leave-one-encoding-out**: does any test instance get scored by a model that saw its encoding, or its seed?
   Are train and test seeds disjoint (`e002-train` vs `e002-test`)?
3. **A2 is not a true lower bound** for blind arms (skips detection); does that inflate M/A2 and change the (a) verdict?
4. **Censoring**: 35 tseitin_odd + 4 tseitin_flip direct runs censored. Does treating censored cost as ops-at-budget
   bias M/A0b? Are censored-route answers ever counted as answered?
5. **Feature cost charging**: is 33% median overhead an artefact of over-charging (e.g. group features charged w²
   per clause) and is the no-harm failure robust if only generic features are charged (arm M-)?
6. **Prediction scoring**: are Q4, Q5, Q8 scored as written? Are post-pilot amendments (tau tightened, Q12/Q13)
   genuinely before confirmatory data (timestamps)?
7. **Wording**: does the report or ledger claim more than the numbers support (e.g. "learning pays" or "discovery")?
