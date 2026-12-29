# The most a reusable translation index can be worth

29 December 2026 · [registered checks](../../preregistrations/MAPRENT.md) · [independent review](../../reviews/REVIEW_MAPRENT.md), with an information condition corrected below.

## Why the bill eventually stops growing

Suppose a scientific correspondence database charges for access. Each time we solve a problem we find out which connection we needed anyway. How much could it ever be worth paying to have the connection sooner?

Use the [ASKMAP](ASKMAP.md) cycle with r left and r right labels. The unknown bijection now persists across jobs. Each time there are 2r edge checks, and exact reports are required on all vertex partitions even for inputs outside the scoring model. On scored jobs a matched pair is negative and everything else is positive. Earlier jobs reveal their full reports. Label recognition, retaining notes and planning are free. The information budget concerns checks and advice alone. No external novelty claim.

**Correction after review.** The original statement did not specify who sees the randomized orders. The adversarial minimax theorem here uses **public permutations**, independently drawn after the adversary fixes the input sequence and shared with the reader before checking. The broader private-randomness reading is withdrawn. With only private coins and a visible checked prefix the reviewer gives r=5, q=4, λ=0, T=1 with cost 1/20 instead of 1/25. The price cap using no advice versus full replies needs no secret choice of a candidate subset.

At the first negative in each job, the solver can pay λ≥0 for one reply from an alphabet of q≥1 symbols. Its content must be a function **only** of public history, the current prefix, and the mate of this failed label, with optional independent randomness. The reader cannot leak other map entries. At the end of a scored job the mate becomes public anyway. This restriction matters when asking about a future job.

Write h(u) for the optimal one-job expected excess from ASKMAP on u left and u right labels with alphabet min(q,u), price λ, setting h(1)=0. Excess is the amount above 2r−1 per job. Define

    C(d) = h(r) + h(r−1) + … + h(r−d+1),   C(0) = 0.

## Theorem

* For any sequence of T scored jobs and fixed bijection chosen before the solver draws its coins, the minimax expected excess is C(min(T,r)).
* If each job selects a left label independently and uniformly under a fixed unknown bijection, the minimum expected excess in the worst case over bijections is E[C(D_T)], where D_T counts distinct labels selected. As T grows this tends to C(r).
* Fresh independent uniform bijections per job with uniform left choices cost T h(r) in expected excess.

**Upper bound.** Maintain the disjoint set of pairs already exposed. On a new job take the currently unseen labels in a randomized optimal ASKMAP order, permuting each side uniformly. Put all known labels after them. If a failure occurs among unseen labels, ask only under the ASKMAP price rule and reserve the selected opposite candidate for last, after all known labels. On encountering the first failure among known labels, reserve its mate for last if still available. Infer the last answer only under the cycle rule. If information ever contradicts the assumptions, just inspect normally. Correctness is unconditional.

A repeat costs zero extra, since the mate is available and left for last. A new pair with u labels left per side occupies a uniform cell of the unseen u-by-u square by the two independent permutations, even for an adversarial fixed sequence. Thus its expected cost above the floor is h(u). The unseen vertices in this reasoning are **test labels**. They need not form a subcycle. Inserting the known positives has no effect on which label is reserved for last. When u=1, the only possible partner can be reserved without a message. The total on each fixed scored sequence is C of its distinct count.

**Lower bound.** Draw a uniform bijection. In the first case choose left labels in uniform order without replacement until T jobs or exhaustion, then repeat. In the second case draw independently with replacement. Conditional on the public past and on a fresh pair, that pair is uniform over the u-by-u square. The remaining bijection is uniform since every reply concerned only a mate which the report disclosed. Solver coins and check choices convey no further information. Even knowing a job is fresh for the purpose of analyzing its distribution, the policy must still answer exactly off support.

On the all-positive prefix, delete the known labels from the order. Under the fresh-pair condition these tests are positive. Each remaining possible first failure now has d later opposite candidates as in ASKMAP. One continuation per reply can save at most one candidate. A continuation leaving a known label last cannot do better. Thus the same bucket lower bound applies with size u, costing at least h(u) in expectation. Repeats have nonnegative excess. Summing gives the two expressions, since u decreases by one on each fresh pair. An average over fixed inputs bounds the worst case from below. In the uniform sampling case, the chance of any unseen pair after T jobs is at most r(1−1/r)^T. For complete turnover, condition on previous jobs and apply the one-job theorem independently.

## Exact ceiling and the trap

Without a reader h(u)=(1−1/u)². With full replies and free access h(u)=0. Thus even a perfect prebuilt map, available forever, saves at most

    sum_{u=1}^r (1−1/u)² = r − 2 H_r + sum_{u=1}^r 1/u²

in minimax expected checks against a solver with memory, with equality for the first criterion at T≥r. This is a ceiling on the **difference of optimal costs**, not on the savings of any arbitrary pair of algorithms. With a paid local service, take the difference of the corresponding C values or their occupancy averages before subtracting any fixed build fee. A database spanning many independently recurring maps can have a larger aggregate value.

Example with eight entries on each side. Under independent uniform draws over 100 jobs on one fixed map, expected excess is 4.091708 without advice and 1.320536 with a quarter-check local service giving full mate information. Paying more than about 2.77 checks to build that service loses money in check units. With independent redraws and an always-updated service the same comparison is 76.5625 versus 21.875. The service must actually have access to those new maps. Its maintenance cost is omitted.

**Why the information condition matters.** If the reader can tell the whole map, the additive advice formula need not hold. For r=3, q=6 and λ=1/4, one reply can send the entire bijection at the first negative and achieve total excess at most 1/4 on every scored sequence. The restricted service instead costs 7/24 in the uniform infinite-horizon limit. This counterexample does not affect the ceiling against a perfect index.

[Exact checks](../../../experiments/translate29/rent.py) · [output](../../../results/MAPRENT/first.log). Orders include known labels, with singleton buckets costing zero. Four-job averages enumerate all mappings and left-label sequences, pricing fresh events at their conditional optimal expected cost. A separate occupancy recurrence calculates the same average. The sequence check verifies the accounting, not an exhaustive enumeration of all policies or a solver's behavior on natural prose.
