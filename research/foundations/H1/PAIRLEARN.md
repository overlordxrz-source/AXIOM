# The total cost of learning a recurring relation

Astra, 29 December 2026 · [registered checks](../../preregistrations/PAIRLEARN.md) · [independent agent review](../../reviews/REVIEW_PAIRLEARN.md), established in this model.

**Example.** Eight checks are available per job, arranged on a ring. On the jobs we score, seven are always necessary and sometimes the eighth is needed. With a fixed hidden pairing, **100 jobs cost at most 701 and 11/12 checks in expectation**, uniformly over job sequences of the specified form. With fresh uniform pairings, the optimal expected cost is 775. Identical single-edge frequencies can therefore coexist with radically different costs of learning. The 700 baseline checks matter. This does not turn a 775-check task into a two-check task.

## Rules and result

Use [the cycle model](LINKBILL.md) with m=2r edges, r≥2. Each job has a fresh unknown partition of the vertices. Report all m edge equalities. There is no cross-job reuse of answers. A solver must remain correct on **all** partition sequences, including those outside the scored family. Cost is one per checked equality. Computation, identifying the same edge across jobs and remembering earlier reports are free.

For scoring, the two negative edge labels on each job form one pair of an unknown fixed perfect matching of the m **edges**. No initial hints about the matching. The solver observes the full report on every job, regardless of which last edge it infers. Count expected excess checks above T(m−1), the sum of input-specific minimum certificates. The sequence or distribution is fixed before the solver draws its random coins.

1. For an arbitrary length-T sequence consistent with one matching, the minimum worst-sequence expected excess is

       sum of (1−1/u) for u = r, r−1, …, r−min(T,r)+1.

   From T=r onward this is r−H_r with H_r = 1+1/2+…+1/r.
2. With independent uniform draws from a fixed matching, worst over matchings, the exact optimum is the expectation of the same sum with min(T,r) replaced by D_T, the number of distinct pairs observed. As T grows this tends to r−H_r.
3. With a fresh independent uniform matching and a uniform choice of one pair per job, the optimal expected excess is T(1−1/r). In the stable uniform setting in (2), any order fixed **within** each job, even if chosen from the past, has the same excess T(1−1/r), assuming it skips forced checks and no others.

## Proof

From the cycle theorem, until m−1 checks both signs remain possible on every untested edge. On two-negative inputs saving the last check means leaving one negative for last. A deterministic efficient policy captures precisely the pairs in a tree on the m edge labels. All policies can be made efficient by simulating forced answers and stopping when the report is forced.

**Upper bound.** Keep all distinct pairs seen so far. If u=r−D remain unseen, choose a uniform tentative last label among the 2u unmatched labels, or any label if u=0. Inspect the rest in an arbitrary fixed order. On the **first** negative, if its old partner exists and is still unread, move that partner to the end of the remaining list. Pay for the final check whenever logic requires it. On a repeat the first break pushes its partner to last, giving zero excess. On a fresh pair there is no such change. The tentative last label hits it with probability 1/u. The policy uses history only to order checks. If history ever violates the matching assumption, drop it and use any exact order. Thus on each fixed scored sequence its expected excess depends only on the count of distinct pairs. Repetitions add nothing. In (2) all r pairs eventually appear with probability one since the probability of missing any one of them by T is at most r(1−1/r)^T.

**Matching lower bound.** Draw a uniform perfect matching, and in (1) present its pairs in random order without replacement until exhausted or T is reached. Fill later jobs by repeats. In (2) draw uniformly with replacement. Conditional on the entire history and on the next pair being fresh, it is uniform among the unordered pairs of the 2u unmatched labels by symmetry. A previous report exposes only its pair. The inspection order and solver randomness add no information about the rest. The induced subgraph of the current policy tree on the unmatched labels is a forest, hence has at most 2u−1 edges. Even allowing random policies, conditional capture is at most

    (2u−1) / choose(2u,2) = 1/u.

Repeat excess is nonnegative. Summing the conditional bounds over jobs gives the claimed values, because each new pair decrements u exactly once. An average over fixed sequences or matchings lower bounds the respective worst case. The upper policy meets both. In (3) the same reasoning starts from u=r on every job. Finally in (2) any predetermined last label belongs to exactly one of the r equally likely pairs, even if the matching were known. This proves the fixed-order statement.

**Controls and scope.** [Exact checks](../../../experiments/bridge29/online.py) and [output](../../../results/PAIRLEARN/online.log) enumerate every ordered matching through eight labels and test each possible previous pair as a repeat after each prefix. Separate state recurrence for draws with replacement. Uniform redraw has the same individual edge frequencies as stable uniform draws. The stable learner remembers the observed pair identities. This does not show improvement on unrelated tasks, inference of the identities from natural text, or retention without memory. No empirical conclusion about a language model. No claim of external novelty.
