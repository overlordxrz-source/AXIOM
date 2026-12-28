# The cost of discovering links by checking them

29 December 2026. [LINKBILL](../../preregistrations/LINKBILL.md) and [PAIRPLAN](../../preregistrations/PAIRPLAN.md). [Independent agent review](../../reviews/REVIEW_LINKBILL.md) with one wording correction in §2. No literature priority claim.

**Model.** A known finite simple graph on n items lists the pairs we may test and must classify. A test costs one. The answer is whether two endpoints are in the same unknown class. A strategy must be right under every partition, with no bound on class count. Its prior can order checks but cannot rule out any input for correctness. Computation, model scores and memory are free. This is a model of *equivalence* only. Sharing an idea or physical similarity need not be transitive.

## 1. Exact bill on any graph

Given the true answers, form the graph of positive edges, retaining isolated vertices. Let c be its number of components. Let d count distinct unordered pairs of those components with at least one negative edge between them. The smallest number of checked answers that forces the entire report is

    K = n − c + d.

The positive checks must connect every positive component. Otherwise, taking the components of just the positive checks as distinct classes preserves every check yet changes a required answer. Between each of the d pairs at least one negative is necessary, since merging just those two components in the canonical partition otherwise preserves every check. Spanning trees plus a negative witness per pair suffice. The components can split an actual class if the graph has holes.

This certificate is an input-specific floor, not the cost of finding it. Merge on yes, carry forward all known inequalities and skip every implied question. This deduction is complete by the same two partition constructions. Every such complete procedure pays exactly n−c positives. Its excess over K is precisely the number of negative checks beyond the first per *final* component pair. For example, on a square with two negative edges, asking both negatives first costs four. Seeing both positives first costs three. Ordering by perfect truth achieves the floor, charging each check.

**When can a single policy always reach K?** Exactly on forests. In a forest every pattern is possible, so all edges must be asked. Otherwise choose a shortest cycle, hence chordless. Make all outside vertices singleton classes separate from the cycle. Answer no on the first two cycle queries and yes on its remaining edges. This is consistent, and forces a redundant negative between the two eventual components. After just one negative any remaining cycle edge could itself be negative or positive. Tests outside the cycle cannot distinguish these continuations. Thus some input forces excess even adaptively. Randomness cannot give zero expected excess on every input either (finitely many partitions).

## 2. Optimal policy for a cycle

On a cycle of length m ≥ 3 every sign pattern except exactly one negative is realizable. Before m−1 checks neither answer on any untested edge can be excluded. After m−1 the last answer is forced exactly when zero or one negative has appeared. An efficient strategy pays m−1 on all positive, m on three or more negatives, and m−1 or m on two negatives, saving one exactly when a negative is left to last. The certificate on a two-negative input costs m−1.

Index the m edges. Let p_ij be the **unconditional** prior mass that i,j are the only negatives. On the complete graph whose vertices are the m tests, weight pair ij by p_ij. Let W be the weight of a maximum spanning tree, S the largest weighted degree. If p0 is the all-positive mass, then

    optimal expected checks = m − p0 − W
    best fixed order with logical skips = m − p0 − S.

**Proof.** The review caught a missing qualification here. A policy that needlessly asks all three edges of a triangle captures no pairs. Simulate every repeated or determined answer for free and stop when the report is forced. This never increases cost on any input, so it suffices to study efficient policies. Follow any such deterministic policy on its all-positive path and append its inferred last edge. For each of the first m−1 positions i, simulate a first negative there and all subsequent tested answers positive, until one edge j remains. Only the pair i,j can save a check among two-negative outcomes first encountering a negative at i. And this pair does save it. Each i points to one later j. The arrows give a tree since all paths end at the last edge. Conversely, root any tree and order children before parents. Follow that order until the first no. Keep its parent for last and check the rest, respecting all forced answers. This captures every pair in the tree. Randomization averages deterministic costs. A fixed order always leaves the same last edge, hence captures a star. This proves both formulas. For a known distribution the full mass can be captured exactly when the positive-weight pairs form a forest.

**What an individual score misses.** For even m give equal mass to each of m/2 disjoint pairs, or give equal mass to all pairs. Both have individual negative probability 2/m everywhere. With the pairing known, adaptation captures mass one, while under uniform pairs even the best adaptive policy captures only 2/m. On eight edges this gives 7 vs 7.75 expected tests. A fixed order costs 7.75 in both. The single-link scores cannot specify which strategy to use. In fact, a tree cannot contain every possible matching. For unknown pairing, averaging over uniform pairings bounds any one policy's worst capture by 2/m. A uniformly random last edge attains it. Adaptation is useful when it receives the *right* joint information.

**Accumulation.** On a graph with each edge in at most one simple cycle, arbitrary sign choices are feasible exactly when no cycle has a lone negative (a negative inside a positive component would close such a cycle). Thus feasible answers factor by cycles and remaining edges. Under independent cycle priors with independent remaining edges the minimum expected bill adds, by conditioning on the other parts and applying the one-cycle result. Without priors, the minimum worst-input expected excess over K for always-correct randomized solvers is the sum of 1−2/m over cycles. Independent uniform two-negative inputs per cycle give the lower bound. Choosing a uniform last edge on each cycle gives the upper bound. These formulas are not asserted for overlapping cycles.

## 3. Checks and limits

[Exact recursion](../../../experiments/bridge29/cycle.py) minimizes weighted path length over all feasible answers including zero-weight cases. [Log](../../../results/PAIRPLAN/cycle.log) covers m=3 to 8. For fixed orders, rotation considers each possible last edge, sufficient by the proof. [Empirical log](../../../results/LINKBILL/bill.log) tests §1 on overlapping graphs of artificial scientific situations. The labels are supplied by their authors, the checker is idealized, and the graph is given. No estimate here of real labor or learning the pair weights.
