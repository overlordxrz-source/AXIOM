# F002 independent review · 5fb15c4

## Replay

1. PASS · Reliability. Series forces both component paths through the junction. A simple parallel path cannot change branches at an internal vertex. Thus every completion has the same answer in both representations. Full support forces the same stopping predicate. With k unread bits each query has the same price, branch weights and by induction child optima including ties. Pairing complete families of child trees gives the same reduced deterministic trees. At k=0 both have only the leaf. Under independence an irrelevant query can be fixed to the cheaper continuation, still correct everywhere, saving its price.
2. PASS · Scan. Ran experiments.f002 as __main__ via .venv/bin/python runpy with stdout redirected to scratch/review_f002/run.jsonl. Byte equality with results/F002/run.jsonl passed. Both built-in controls ran before printing (AND total 6 with roots 0,1 and series vs parallel different at assignment 1). Prediction .95 hit. Zero computation errors or warnings, 1.00 s wall and peak RSS 18,661,376 bytes including independent calculation. Two initial read-only shell probes rejected memory ulimits and gtimeout was absent. Actual computation used a 60 s alarm and sampled RSS every 10 ms CPU, no overrun.

```
{"n": 1, "trees": 1, "gaps": 0, "alternating": 1, "alt_gaps": 0}
{"n": 2, "trees": 2, "gaps": 0, "alternating": 2, "alt_gaps": 0}
{"n": 3, "trees": 8, "gaps": 0, "alternating": 4, "alt_gaps": 0}
{"n": 4, "trees": 40, "gaps": 0, "alternating": 10, "alt_gaps": 0}
{"n": 5, "trees": 224, "gaps": 0, "alternating": 28, "alt_gaps": 0}
{"n": 6, "trees": 1344, "gaps": 40, "alternating": 84, "alt_gaps": 0, "first": {"tree": ["|", ["&", 0, 1], ["|", 2, ["&", 3, ["&", 4, 5]]]], "total": 154, "depth": 162, "denom": 64, "roots": [2]}}

(2,) ['3/2']
(1, 1) ['3/2', '3/2']
(2, 1, 3) ['93/32', '77/32', '97/32']
```

3. PASS · Witness. Independent exact Fraction recursion on tuples of surviving parallel route lengths. Value zero if tuple empty or contains zero. For each route i, remove it to get R and charge 1 plus half the sum of V(R) and V(R extended by length_i minus one). Minimize over i. Edges within each route are exchangeable. Lines above show costs per first route, recovering the unique singleton c and excluding 81/32 as unrestricted optimum. Finishing the right subtree first costs 15/8 plus (7/16)(3/2), giving 81/32. Left first costs 3/2 plus (3/4)(15/8), giving 93/32.
4. PASS · Approximation. For action a the matched portion of successor mass contributes at most (1−r)E[k], residual at most rk. With immediate deviation δ, maximize at r=η since E[k]≤k. Uniform bounds survive minimization. The deficit k−E[k] starts at zero and updates to 1−δ plus (1−η) times itself, yielding the geometric sum. Bounding each stage contribution by δ+jη gives the coarse bound. Two adverse action errors consume at most twice the uniform bound.

## Attacks

1. PASS · Support and relevance. Perfectly anticorrelated x,y make AND known false despite a nonconstant restriction. Full support excludes this. Under product laws fixing an irrelevant answer changes no other bit law.
2. PASS · Correlation. For x OR y with independent fair inputs add an irrelevant z copying x with 99% accuracy, price .1 versus unit prices. Query z then try x if z=1, y otherwise. Cost 1.355 beats 1.5. This can arise by restricting (x OR y) OR (w AND z) to w=0. The quotient needs the conditional information structure. The matched-history theorem retains it.
3. PASS · Syntax. Regrouping to (c OR A) OR B admits the unrestricted witness depth-first. No function-level obstruction follows.
4. PASS · Enumeration and DP. Every ordered parse uniquely determines its left size, gate and children. Counts are Catalan(n−1) times 2^(n−1), alternating twice Catalan except singleton. Totals 1619 and 129. World masks split precisely on unread bits. Child world sums add directly. Depth-first costs multiply by sibling world counts for first child and nondecisive counts for second. No alternating loss through six only.
5. PASS · Classes and sharpness. Matching only representatives could hide successors with costs 0 versus 1 at identical labels. All cross-pairs prevent this. The proposed absorbing bad example gives survival (1−η)^j and stage difference 1−(1−δ)(1−η)^j even at η=0 or 1. The one-stage tie meets the gap threshold exactly.
6. PASS · Transfer scope. A constant encoder can merge states with reversed optimal actions while both values are zero. No actual HRLR action guarantee is asserted.

**Overall — established as stated.** Assumes exact queries, public information, free reasoning and deterministic reduced policies, and for the stability result a Markov state or sufficient history with uniform actionwise bounds. No evidence here establishes those assumptions for learned workspaces. Literature attributions outside review.
