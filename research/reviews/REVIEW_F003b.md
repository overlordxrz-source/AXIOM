# Independent agent review of F003b at 835fc80

## Dependency rows

1. PASS — reduction and strategy. Given a partial assignment missing a bit of each block, pair completions by flipping a missing active bit separately in each feasible selector stratum. The conditional law is fair. A full block exhausts the budget and omits the selector. Agreement with its parity is (1+1/2)/2 = 3/4. The binary posterior and uniform input marginal specify the joint law. There are C(2k,k−1) tests through r, exactly one hit unless r is the selector. A hit leaves k+1 ways to omit one complement label. Asking k suffices.
2. PASS — lemma. Degree summation gives v−u ≥ u/k. Pair counting gives v ≥ (k+1)²u/(k+u) as checked below. The first covers u ≥ k², the second covers 1 through k² inclusive. One left set has k+1 neighbors, so the minimum surplus is attained.
3. PASS — lower bound. In the compressed tree, the all-negative leaf has some fixed output s. If U is nonempty its whole neighborhood must have been tested, else an untested edge contradicts correctness. The disjoint query classes thus cost ≥ M−u+v. Otherwise the last left test has rank M+j. For j<k use the positive branch and at least k+1−j candidates, costing ≥ k−j more. For j≥k the rank suffices.
4. PASS — .venv/bin/python -m experiments.f003b > scratch/review_f003b/replay 2> scratch/review_f003b/err. Exit 0, zero stderr bytes, zero errors or warnings, cmp exit 0 against results/F003b/run.jsonl. SHA256 b9d553ee48d0fb2093822d5010e7fd214b606efbf8a3080d2e5c8ecde574cb9d. Prediction .99 hit. Original minimax comparison is enforced by the k=2 guard. Singleton deletion leaves surplus k−1, and all four truncations exhibit ambiguity. Exact stdout follows.

{"k": 2, "tasks": 15, "maximum": 6, "ambiguous_prefixes": 1, "shadow": {"families": 15, "minimum": 2}}
{"k": 3, "tasks": 70, "maximum": 18, "ambiguous_prefixes": 1, "shadow": {"families": 32767, "minimum": 3}}
{"k": 4, "tasks": 315, "maximum": 60, "ambiguous_prefixes": 1, "shadow": null}
{"k": 5, "tasks": 1386, "maximum": 215, "ambiguous_prefixes": 1, "shadow": null}

## Attacks

1. PASS — forced replies. Contracting a forced node preserves the feasible task set at its retained child, including when the forced reply was yes. Thus even a test omitted by contraction need not be imposed separately on candidate edges. Induction gives precisely the edges avoiding the compressed negative prefix. Finite task space and termination suffice for finite reachable depth.
2. PASS — orientation. Reversal changes the function on inputs with unequal parities but preserves all allowed laws and the target. Independently counting by missing label gives 11 C(10,5)/2 = 1386 unordered tasks for k=5. A complete exact execution tree cannot serve both orientations. Full-input flips at zeros and ones recover A and B respectively, outside this model.
3. PASS — chosen s. Partition after fixing the negative leaf. The positive sibling need not output that s. Every surviving partner supplies its own distinct omitted label, since it is the complement of X minus that label.
4. PASS — degrees. Left complements allow any one omission, right complements require retaining s, hence k+1 and k choices. Two distinct left sets leave at most k common available labels, hence at most one common neighbor.
5. PASS — Cauchy–Schwarz. Ordered distinct left pairs give Σ d(d−1) ≤ u(u−1). Thus (Σ d)² ≤ v Σ d² ≤ vu(k+u). The numerator after subtracting u+k is −u²+(k²+1)u−k². Independently for k=2, right pairs on four labels are adjacent if they avoid a chosen other left label. Neighbor counts are 6−3, 6−1, 6, 6 for u=1,2,3,4. Minimum surplus 2, also attained at u=4.
6. PASS — extra information after yes. Testing X is constant. Another block-sized test is informative only if equal to one surviving partner. All shorter tests are constant. Following misses until one remains requires d−1 tests. For k=2 test 12,13,14,15 then 23. Replies no,no,no,yes,no leave partners 24 and 34 with distinct omitted labels. A sixth test resolves them.
7. PASS — nonuniqueness. First tests 12 and 13 for k=2 both split the initial space, and the same holds for any two distinct k-sets through r in general. Reordering preserves the upper bound. No inequivalence modulo permutations follows.

## Verdict

Established as stated for the deterministic exact marginal model. The execution premise uses F003 Theorem 1. A read selector requires all active bits for termination, and an unread selector requires both complete blocks. Thus an inactive first probe costs at least k+2 even if the selector is skipped, since 2k ≥ k+2. This happens with probability half for any data-first choice, while selector-first attains k+1. No weak premise found within scope. No novelty, randomized optimum, sample or runtime inference.

No overruns observed. Two attempts to set native resource limits failed before invoking project commands. Used process-group RSS and time monitoring instead, with sampling unable to exclude brief peaks. Replay additionally checks macOS peak RSS.
