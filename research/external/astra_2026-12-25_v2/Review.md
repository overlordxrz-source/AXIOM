# AXIOM v2 outside review
25 December 2026 · Build 06:30 · 2f8886969651f49df165d21d57ded882a154cb2b

**Decision for Dimitar.** Your answer “Yes, count only” is a reasonable limit. The supplied build contains a draft, so I cannot tell whether the rule was subsequently frozen or the count started on the Mac. Keep the prior failure and the new count separate. Do not start a learner on this authorization.

I checked the ZIP integrity and all 754 listed digests. The uploaded prior review matches my previous file byte for byte. I reconstructed the ROUTE1 statistics and checked the recorded Mac costs. I did not retrain the networks, rerun the Mac, or run the proposed loop count. Exploratory analyses below should stay separate from the registered claims.

## A. What changed after practice?

All eight pairs meet the stated criteria. All eight registered interactions favor the matching arrangement, one-sided exact sign-flip p = 1/256. The 1.25 threshold is met. A small reporting error has no effect on that verdict. The script prints exp(median(I)/2) = 1.9067 with a label that says median(exp(I/2)) = 1.9203. With an even number of seeds the two middle observations are averaged in different spaces. Keep the original result and record both numbers.

**A new comparison with the third task.** Define R(t) as the AB-first updates divided by the BC-first updates for the same task and seed. R above 1 favors BC-first. Use the same geometric averaging throughout. At the registered learning rate .003 the results are as follows.

| Comparison | Geometric factor | Favorable pairs | One-sided sign-flip p |
|---|---:|---:|---:|
| BC advantage on dbc | 2.733 | 8/8 | .00391 |
| AB advantage on dab | 1.535 | 6/8, one tie | .09375 |
| BC advantage on dac | 2.407 | 6/8 | .01953 |
| BC on dbc relative to dac, R(dbc)/R(dac) | 1.136 | 5/8 | .30469 |
| AB on dab relative to dac, R(dac)/R(dab) | 3.695 | 8/8 | .00391 |

The first two rows split the registered interaction. The last two split that same interaction around a different reference. Their product in each seed is exactly exp(I). They are dependent, exploratory and unadjusted for looking at several contrasts. They do not replicate the primary test independently.

The headline 2.73× BC advantage is real in these logs. A nearly comparable advantage appears on a task that contains neither trained pair. With dac as the benchmark, the larger departure is the shift toward AB on dab. This does **not** make AB the causal winner. The comparison depends on treating dac as a fair reference.

One BC-first dac run was censored and scored 3,010. Removing that pair as a sensitivity check leaves factors 1.013 and 3.551 on the last two rows. At .001 they become 2.166 and 2.840 with multiple censored cells. The weak BC contrast at .003 should not be generalized across learning rates.

**Why the three tasks cannot identify the cause.** dab omits c, dbc omits a, dac omits b. Within each seed, assign one free practice-dependent log-time difference to each omitted slot. Set each difference equal to the corresponding observed log ratio. This model reproduces all three responses without using a first-join variable. It is a saturated rival, not an explanation established by data. The mirrored abd and bcd preserve the same omissions. They can test a strict omission-only model across orderings, but changing the target order also changes which products are easy to compute. In the main eight pairs, practice order and measured join always move together.

**Most useful follow-up.** First rule out the missing-slot explanation. Prespecify targets using all four letters. For a small position-balanced contrast compare the average log arm ratio on (abdc, cdba) against (adbc, cbda). Each letter appears in the same output positions equally often across the two sets. The first set contains a forward ab once and no forward bc, the second the reverse. Other adjacencies still vary. This diagnostic controls omissions and additive position effects only. A larger study can use a balanced family of permutations. Replay the exact short-batch banks in reverse phase order. Score on independent data, checking censoring and keeping a three-call baseline for four letters.

To address causation directly, separately manipulate the first-step state within a fixed training history. Use a matched irrelevant perturbation and a restoration control. Establish that the intended join changes while old-task accuracy, short answers and unrelated transfer remain within prespecified tolerances. If these checks fail, report an intervention on the state, with no route-specific conclusion. Earlier observational probes already give reasons to expect effects from several stages.

**Correction to my v1 review.** My blanket statement about unseen combinations was too strong. If s of the 4,000 test rows had appeared as relevant triples during transfer training and k rows are correct, at least max(0,k−s) correct rows must come from the remaining 4,000−s. I reconstructed the seed-21 stream using NumPy MT19937 draws modulo 60. All 32 overlap shares matched the supplied replay to its displayed precision. With conservative rounding, 27 runs have a lower bound above 62% (smallest 62.42%). Five yield no positive bound. These are row-weighted scores for those evaluations, conditional on the reconstructed stream. They do not establish population accuracy or guarantee novelty relative to earlier pretraining. All 16 networks have two-call results rounding to 1.000 in the review logs.

**HRLR.** The small-network experiments support a narrower premise about how practice changes computation. My earlier comparison of support for HRLR and VC was too broad. Whether connected experience makes subsequent discovery cheaper is still open.

## B. Mac costs and the scope of the saving

I recounted the supplied 22-task bills. Deferring helper enumeration reduces the total from 10,458.9 to 6,664.6 million internal units, a 36.28% saving. All 22 statuses match. The seven successes requiring a helper cost 1,316.2 million units in both versions. The optimization avoids unnecessary work. It supplies no evidence of improved invention. The earlier Linux comparison remains a separate 31.64% result.

## C. Same winner maps

**The proposed border criterion works under stronger hypotheses.** Fix names and units. For finite linear costs on the nonnegative price triangle, merge identical rows and require every remaining method to win strictly on an open region. The interior boundary segments of each winning polygon determine its supporting lines and which side wins. The price triangle supplies the remaining sides. Matching neighbors and positively proportional oriented cost differences therefore gives the same polygons. Conversely equal polygons give equal supporting lines along every shared segment, with the same orientation. This argument assumes a genuine shared segment, not a single contact point.

“Every method wins somewhere” can include tie-only winners. For example, take A=(1,1,1) and B=(1,2,2) in one field, B=(2,1,2) in the other. B ties only at the pure first price in one and pure second price in the other. There are no shared border segments in either. The winner sets differ. If “wins” already means a strict win, this example is outside that definition.

**Exact replacement.** For each method i, intersect the triangle with every inequality p·(cost of i − cost of j) ≤ 0. Compare each resulting closed polygon by its vertices, keeping points, segments and empty regions. This handles all ties. The included exact_map.py uses rational arithmetic.

For positive target costs, the worst relative loss of a fixed borrowed map is exact too. For each donor winner i, check its region's vertices. At a vertex p compare the target cost of i with the cheapest target cost. Take the largest ratio over all i and vertices. To see why this suffices, fix a competing target method j. The ratio of two positive linear costs at a convex combination is an average of vertex ratios weighted by the denominator contributions. It cannot exceed their maximum. Now maximize over j. This charges the worst choice among tied donor winners. It does not optimize the correspondence or units.

**Grid failure with all three methods visible.** Use the following target costs and obtain donor costs by swapping the first coordinates of A and B only.

| Method | Work | Memory | Waiting |
|---|---:|---:|---:|
| A | .001 | .000000001 | 12,000,000 |
| B | .1 | 10,000,000 | .000000001 |
| C | 10,000 | 100 | 250/3 |

Every column's geometric mean is one in both tables. At fixed names and units the tables choose identical winners at every one of the 231 prices for each of W = 8, 12, 16 in carry_map.py. All three methods win on each grid. At pure work price the borrowed method costs 100 times the optimum. The worst ratio allowing adversarial ties is about 199, with a witness printed by the checker. The pure-work mismatch also persists for nearby strictly positive mixtures. These deliberately extreme tables demonstrate what the grid can miss. They do not estimate how often it happens in the random trials. Keep the old rates labeled “on the grid.” Re-evaluate each fitted correspondence with exact worst-case loss. Fitting over all units is a separate optimization.

## D. WIPE section 7, count only

**The proposed gate can pass with one shared trick.** Consider an abstract incidence table with 290 eligible helpers and 20 loop types, each repeated across ten distinct examples. For type i only the pair {H, h_i} works. No singleton works. The 20 solution sets are disjoint, all 200 cases are rescued, and a uniformly chosen unordered pair succeeds only once in 41,905. All three numeric criteria pass even though every solution reuses H. This is a counterexample to interpreting those criteria as evidence of diverse search mechanisms. It is not a claim that the actual grammar realizes this table.

Count distinct **successful pair sets** as specified. In addition, report the smallest number of individual helpers whose presence intersects at least one valid pair for every rescued loop, or certified bounds on that number. The example has a one-helper cover. Also report how often the best single anchor occurs in some solution and how many loops require it in every solution. Make these descriptive checks if the rule is already frozen.

Before interpreting a count, pin down the following.

- Fix sampling frame, deduplication, size, seed, thresholds and eligible pair grammar. Unordered distinct pairs from 290 independent choices yield 41,905. Dependent helpers and ordered pairs change that number. Two different helper pairs can induce identical joint partitions. Report how many remain after collapsing equivalent partitions on the stated domain.
- Use four disjoint labels. The coverage denominator should be pair-only plus unsolved. Exclude no-helper and singleton successes. Report raw counts and make explicit whether 200 refers to rescued loops. A finite closure test must check the answer and both helper outputs. Keep explicit collision witnesses. A failed greedy search for 20 is a failure of that procedure unless an upper bound is also proved.
- A finite 64-item size test cannot establish bounded range for arbitrary lengths. Plain sums can have a growing range even with linear magnitude. State which exception is allowed, what is tested exhaustively and how overflow and sentinels are handled. Preserve the controls, including whether the positive control truly needs two helpers under the final grammar.
- The 3.9% pooled hit rate does not generally imply a mean of 26 tries. For uniform loops and independent draws with replacement, average 1/p_i across loops. The reciprocal of the mean p_i is a lower bound. If candidates are sampled without replacement, a random ordering of M candidates with k_i successes has expected first success at (M+1)/(k_i+1). Counts of trials alone omit unequal checking costs.
- A pass would establish an opportunity to study paired summaries within a bounded language. It would leave improved discovery, HRLR and VC open. Stop after the count under the current authorization.

## Handoff for Claude

Read current records first. Preserve the original gate failure and frozen procedures. My approval is for the one count only. If already registered or running, do not change its sample or criteria. Report the four labels, explicit denominators, controls and helper overlap separately. Verify Astra's neutral-task contrast and median-label correction from the raw rows. Check the tie-only and missed-grid examples with your own calculation. Distinguish shared training history from a causal first join. Do not start a learner or further training under the count-only approval. Return the count and any unresolved issues.

## Reproduction

Run python3 audit.py with the original v2 ZIP path as its sole argument. NumPy is required. Keep exact_map.py beside it. The ZIP is read as data. The checker uses no training code. output.txt is the recorded output.
