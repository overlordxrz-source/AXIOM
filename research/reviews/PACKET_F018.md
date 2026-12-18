# Review packet · F018 (maps between problems, n = 4 exhaustive)

**Claim** ([report](../experiment_reports/F018.md)). In the F015/F017 model at n = 4:
* relabelling and module restriction carry A* exactly;
* p ↦ p² keeps A*(root) in 70.6% of problems, against 37.4% for redrawn prices;
* a quotient lifts (V*_P = V*_Q) in 73.9% of pairs;
* among failed lifts, 80.9% admit an optimal P-tree with exactly one class-splitting node.

Protocol stamped 00:09:24 GMT ([protocol](../preregistrations/F018.md), receipts research/stamps/F018).

|Step|File|Replay|Expected|
|---|---|---|---|
|Stamp|research/stamps/F018|`sh scripts/verify_stamp.sh research/preregistrations/F018.md research/stamps/F018`|four Verification: OK|
|Code hash|experiments/f018.py|shasum -a 256|matches protocol|
|Run|experiments/f018.py|`PYTHONPATH=. .venv/bin/python -m experiments.f018 SCRATCH/run.json` (about 10 min)|identical to results/F018/main/run.json|

**Attack points.**
1. Quotient construction: Q keeps tests constant on classes, weights = class sizes. Is V*_Q computed correctly (weighted promises)? Is "lift" correctly V*_P = V*_Q? Is V*_P ≤ V*_Q always (it should be)? Check for any pair with V*_P > V*_Q.
2. The skip rule `if len(qfam) == len(set(fam)) and ... : continue` for "P has no extra test": is it correct? Does it miscount pairs?
3. nsplit: the least number of class-splitting nodes over optimal trees. Is it right? In failures it must be ≥ 1 (0 would mean a Q-tree is optimal in P, i.e. the lift holds). Check the distribution 1/2/3.
4. A random baseline for K4: how often would "exactly one splitting node" occur for some optimal tree in a random comparable setting? Does 80.9% mean anything at n = 4 (at most 3 internal nodes)?
5. Recompute the quotient numbers for a random sample of 500 problems with independent code.
6. Wording: "repairs" and "CEGAR pattern". Is anything overclaimed?
