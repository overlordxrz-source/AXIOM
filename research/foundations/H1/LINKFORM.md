# Learning a common scale and knowing when to refuse it

30 December 2026 · [Registration](../../preregistrations/LINKFORM.md) · [Data and outcomes](../../../results/LINKFORM/READING.md)

[STARORDER](STARORDER.md) assumed a known comparison rule and showed how to ask fewer questions. Here the representation is uncertain. We give explicit, checkable reasons to rule families out, a test of approximate coverage that can use fewer observations than the table, and a way of measuring the freedom left by a successful fit. The input features are chosen by us. Nothing here establishes a universal representation learner.

## 1. An unknown scale

A record a consists of a known feature vector x_a in R^d, a curve label g_a and an observed response y_a in {0,...,H}. A fit at radius r predicts y_a to within r using

    f_{g_a}(x_a · w),      each f nondecreasing taking values in [0,H].

This permits flat pieces. The coefficients w are shared. Unless otherwise stated there is one curve. The feature vectors and group labels must be available without needing the answer, and are fixed for the class being tested.

**Exact test.** For every same-curve pair with y_a−y_b > 2r require

    (x_a−x_b) · w > 0.

Necessity follows because the intervals of acceptable responses are strictly separated. Conversely, for any w meeting these inequalities define f_g at t as the maximum of 0 and the numbers y_a−r for records of group g with score ≤ t. At b, its own lower bound is included. No included record can have lower bound strictly greater than y_b+r. This also handles ties. Identical scores at disjoint intervals are forbidden. For finitely many strict constraints, dividing w by the smallest positive constrained difference allows a right hand side of 1 in a weak linear inequality. If no pair is forced use w=0. Endpoints that touch do not impose an order.

For a symmetric link with f(−t)=H−f(t), include synthetic records (−x_a,H−y_a) in the same group. Necessity is immediate. A fit f of both copies gives a symmetric nondecreasing fit via (f(t)+H−f(−t))/2, since both terms being averaged are acceptable at every original observation. The synthetic rows do not count as extra queries.

**Lower certificates.** A list of forced differences v_1,...,v_k is impossible precisely when a convex combination of them is zero. Such a combination contradicts strict positivity. Conversely if zero is outside their convex hull, take the hull point z of minimum Euclidean norm. It exists by compactness, and z·v_j ≥ ||z||² > 0 by differentiating along the segment from z toward v_j. Thus w=z works. An empty list is feasible. A cancellation needs at most d+1 terms. In a larger positive combination, the augmented vectors (v_j,1) are dependent. Subtract a multiple of that dependence so that one coefficient reaches zero while none goes negative. Repeat. For rational features the final independent augmented columns solve a rational linear system and clearing denominators gives an integer witness.

Consequently the optimum radius is half the largest bottleneck gap in a cancellation, where a cancellation's bottleneck is its smallest contributing observed difference y_a−y_b. Use only positive differences and define the maximum to be zero if none cancel. At equality the inequalities with exactly the bottleneck gap disappear. This proves an exact finite minimum. With integer observations, the radius is on a half-unit grid. At most 2(d+1) original records suffice to witness a positive optimum from below, even if a search for the witness reads the entire table.

[The solver](../../../experiments/LINKFORM/solve.py) adds violated inequalities in batches. For each curve it sorts by increasing score and then decreasing y, comparing to the running highest y. A violation anywhere at or before this score produces one such cut. It never needs a previously imposed cut again. It binary searches the doubled radius. Exact integer checking of the upper and lower evidence is separate from finding it. No statement about the runtime of the linear feasibility search is intended.

## 2. Can we test a family without reading the whole table?

**Worst case.** On an unrestricted directed table and symmetric score-difference model, exact membership is impossible to decide with even one missing entry in the worst case. On an all-H/2 transcript (even H > 0), change the unqueried entry to H. It conflicts with its reverse, which stays H/2. This also defeats a tolerance r < H/4 since the two predicted reverse entries must sum to H. The transcripts agree along any deterministic choice of queries. This witness changes a single record.

**Average error.** Here is an alternative with a different guarantee. Fix the features, groups, H, and a half-integral r ≥ 0 independently of the sample. Let N be the number of records and G the number of curves. Sample k < N records uniformly without replacement. There is a deterministic fitting rule, given below, for which

    Pr(sample fits AND a uniformly chosen remaining record misses by more than r)
        ≤ min(1, (D+1)/(k+1)),     D = d + 2HG.

Both sample selection and the fresh record are random. For a table on which every admissible fit at this radius misses at least an η fraction of all entries, the probability of accepting the sample is at most (D+1)/((k+1)η). Indeed, all errors are outside the training sample, so conditional on acceptance the fresh-record error in that case is at least η. More generally the probability of returning a fit with population failure fraction ≥η is at most the same bound, counting refusal as neither a fit nor an error. This gives a one-sided test against such alternatives. A table admitting a common fit is never refused. For a fixed finite menu of candidate classes, a union bound can sum these failure bounds. It does not cover unregistered searches over arbitrary new features.

**Fitting rule.** Without loss for feasibility the outputs can be chosen on the half-unit grid by the running-maximum construction. Introduce 2H ordered real thresholds per curve. For each observed acceptable doubled-integer interval [l,u], clipped to [0,2H], require score ≥ threshold l plus 1 if l>0 and score ≤ threshold u+1 minus 1 if u<2H. Predict half the number of thresholds at or below the score. Ordered thresholds may coincide. The inequalities suffice, and conversely thresholds separating consecutive output levels can be placed strictly between the finite score sets below and above each level. Empty sides permit thresholds beyond the extreme score. One common positive rescaling attains the unit margins. An unused group needs only ordered thresholds. For symmetry, give both copies of a sampled record together and symmetrize after prediction. A failure of the symmetrized prediction implies at least one of the two margin systems was violated. The symmetrized output itself may be off the half grid.

If feasible choose the unique minimum squared-norm parameter vector in these D coordinates. Existence follows by intersecting the closed feasible set with a ball through any feasible point. Strict convexity gives uniqueness. Otherwise refuse. This rule is for the theorem. The exact table solver in section 1 does not implement this sample selection rule.

**Proof of the bound.** Take k+1 records, then leave out a uniformly chosen one. The following two observations bound how many omissions can produce a fit that fails on the deleted record.

* If the full system is infeasible, the first section supplies an inconsistent subsystem of at most d+1 forced differences. To obtain a bound directly in the threshold coordinates, use the following elementary intersection argument. In R^D any finite family of convex sets with empty intersection has a subfamily of at most D+1 with empty intersection. Otherwise in a minimal failing family pick for each set a point belonging to all the others. If more than D+1, an affine dependence among the points gives two disjoint nonempty subcollections with intersecting convex hulls, by splitting positive from negative coefficients and normalizing. Their common point belongs to every set since each set contains at least one entire subcollection, a contradiction. Regard all constraints for a record, including its mirror if applicable, as one convex set, and the ordering constraints as a fixed extra set. Only records in that small failing family can restore feasibility upon deletion.
* If feasible with minimum norm b > 0, append the open ball of radius b. The intersection is now empty, and a small failing subfamily must contain the ball. Thus at most D records already enforce the same minimum norm with the fixed constraints. Dropping any other record leaves the same unique optimum, which fits the dropped record. For b=0 no deletion changes the optimizer.

The ordered sample and test record have the same distribution as this uniform deletion, proving the bound. It concerns a fresh random record, not the event that **any** unseen record fails. The guarantee may be vacuous on small tables, including the 17-player example at H=100. A fixed independent validation sample is a simpler rival once a predictor is already frozen: if its error fraction is at least η, the chance of no failures in b uniform draws with replacement is at most (1−η)^b. That test does not construct the predictor.

## 3. When one order fails

For row i with its own monotone curve, let the score depend only on the column j. An observation y_ij forces column j to precede k if y_ik−y_ij > 2r. A group of rows can share an order exactly when the union of these directed constraints is acyclic. A topological order supplies scores, then section 1 supplies the curves. A cycle makes strict scores impossible. Compatibility of pairs of rows alone is insufficient. Three rows can force a<b, b<c, c<a separately.

The least number K of orders is a partition problem. [orders.py](../../../experiments/LINKFORM/orders.py) grows all compatible subsets, pruning a set once a cycle occurs. A partition into at most k groups exists precisely when a compatible group containing the first remaining row leaves a complement partitionable into at most k−1 groups, with the empty case immediate. This is exact and can be exponential. It is not the low-dimensional sampling algorithm.

**Hiding y_ij.** For each possible group of companions of row i whose complement is coverable by k−1 orders, join the companions' constraints to those of i with j hidden. Discard cyclic unions. Let a range over row i's other observed columns. Any completion for the missing **printed value** must obey

    max(0, max over a reaching j of y_ia−2r) ≤ y_ij
        ≤ min(H, min over a reachable from j of y_ia+2r).

An empty inner bound is ignored. Going outside introduces an edge closing a cycle. Conversely, a new cycle must use j. With only one new edge this violates the bound. With two new edges b→j→a, we have y_ia−y_ib > 4r, so b→a was already forced and would already close the return path. Thus each nonempty interval is attainable. Across companion sets use the smallest lower and largest upper endpoint. The union need not be an interval. Dropping a companion can only relax the constraints, so only inclusion-minimal companion sets with coverable complement are needed. They depend on the other rows alone. Reusing the precomputed compatible subsets that **exclude** row i cannot leak its hidden answer.

The midpoint of the two global extremes minimizes the largest possible absolute error on that cell, even if some intermediate values are infeasible. Projecting another estimator onto the interval between the extremes cannot increase its absolute error **if** the truth is inside. This last condition is essential. If the chosen k is too small, the apparent protection can fail.


## Scope and antecedents

The library found [Georgakopoulos and Tyros](https://arxiv.org/abs/1609.05194) on testing the Bradley–Terry condition against alternatives far in L1. The curve in the present question is unknown. We count the fraction of cells outside an explicit tolerance, with fixed features and finite response grid. The sample bound depends on dimension, and does not replace the constant-query result for their problem. Cancellation tests in [measurement theory](https://sites.socsci.uci.edu/~johnsonk/CLASSES/FoundationsOfMeasurement/Chaps9%2610.pdf), convex intersection arguments and constrained fitting have substantial prior art. The presentation gives the proofs needed here and makes no claim to historical priority. The reviewer pointed out that the threshold-coordinate bound D+1 need not be smaller than 2(d+1) for an infeasible sample. The original comparison was withdrawn. Both bounds apply to that case.

[Independent review](../../reviews/REVIEW_LINKFORM.md) · [Experiment record](../../../results/LINKFORM/READING.md).
