# Independent review of F004 at 525b130

**Established as stated** for the finite deterministic exact decision problem. No priority assessment. Prior art checked against the protocol and correction history. Scratch prediction (.90 for roots and thresholds) hit.

## Dependency replay

1. Fair witness PASS. Independent scratch/review_f004/check.py enumerates all reduced policies by partial assignment. Monotonicity allows testing constancy by just the two extreme completions. Keep every distinct (expected fixed cost, probability d queried, root), averaging the two child pairs and adding the root charge. Evaluate each line at 4 in eighths. The first two checks are a forced one-bit cost and an OR where starting with the expensive bit loses. Remaining lines alternate standalone and combined results for each instance.
2. Threshold PASS. Intersect the best d-first line with every smaller-slope combined policy line and take the earliest intersection. No prefix solver used. Exact independent output follows.

~~~
[Fraction(32, 1)]
[Fraction(36, 1), Fraction(24, 1)]
[Fraction(30, 1), Fraction(34, 1), Fraction(82, 1)]
[Fraction(45, 1), Fraction(47, 1), Fraction(102, 1), Fraction(47, 1)]
threshold 3
[Fraction(30, 1), Fraction(42, 1), Fraction(54, 1)]
[Fraction(49, 1), Fraction(59, 1), Fraction(73, 1), Fraction(47, 1)]
threshold 5
~~~

3. Grid PASS. .venv/bin/python -m experiments.f004 to scratch/review_f004/experiments.f004.log, cmp results/F004/run.jsonl exit 0. Both successful Python commands exited 0 with zero errors or warnings, 0.52 and 0.04 s respectively for grid and independent check. Neither approached 512 MiB. Exact grid output follows.

~~~
{"boundary": [[960, 8], [26880, 0]]}
{"cost": [1, 1, 9], "base_64": 240, "yes_64": 24, "base_roots": [0], "opt_256": 1440, "whole_256": 1504, "roots": [0], "threshold": "3", "profiles": 38}
{"cost": [1, 3, 5], "base_64": 240, "yes_64": 24, "base_roots": [0], "opt_256": 1504, "whole_256": 1504, "roots": [3], "threshold": "5", "profiles": 48}
{"cases": 1296, "gaps": 320, "disjoint": 99, "disjoint_unequal": 95}
~~~

## Attacks

1. Terminals PASS. Replayed 6db3673 from scratch, exit 1, line 80, one expected error "ValueError: mapping control", zero stdout bytes. The old x alone hit vertex 1. After the swap x reaches 2 and needs y or z to reach 1. The d-only world now connects exclusively in the combined network. All 16 truth comparisons ran.
2. Scaling PASS. World weights sum to 4^n by distributivity. Summing child totals requires no further probabilities. In units of 1/256, pausing contributes (4−q_integer)e_64, probing d contributes 4(64−r_64)c. The two fair truths each have mass 24/64.
3. Continuation PASS. At the first d node a false answer preserves the conditional A law by independence from the entire input. Its remaining cost therefore averages to (1−q)e across all histories. With dependent d this fails, e.g. d=x=A would decide A outright. Completing each pause optimally gives a+e≥V. Replaying a standalone optimum on each input skipping observed bits costs at most its original path cost, hence e≤V after averaging. A nonempty prefix with r=0 loses by at least qa>0. Every other A-first line minus the empty-prefix line equals a−(1−q)(V−e)−rc. Finitely many positive-r constraints give a closed upper bound on c with a binding competitor at equality and strict uniqueness of d below. Their affine bounds have slopes (V−e)/r≥0, so their minimum is concave, nondecreasing and piecewise linear.
4. Whole-child comparison PASS. Finishing A first costs 15/4+5·4/8=50/8, d first 47/8. Only 45/8 strictly beats both. Grid strict gap fraction 320/1296. The second tie concerns the restricted and unrestricted optima, not two different roots.
5. Bridge PASS. Unique ordered root splits recursively generate Catalan(n−1) shapes times 2^(n−1)n! labels. Independent obstruction with edges a,b,c,d,e in code order: minimal paths ab,cd,ade,bce and minimal cuts ac,bd,ade,bce. Both co-occurrence graphs are connected, ruling out disjoint-variable OR and AND roots respectively. Without e either order of paths and both internal swaps give eight matches.
6. Interface PASS. Distinct thresholds admit a separating price, but even equal thresholds leave costs undetermined. For instance a single fair bit costing 1 and a bit with success 1/4 costing 1/2 both have threshold 2q and different standalone values. The summary omits individual charges. No claim about arbitrary outside options or efficient recovery follows.

Weak premises are exact stopping, positive prices, full support, and independence of d. Grid checks use independent internal bits too. Historical launch intent and external literature were not independently verified.
