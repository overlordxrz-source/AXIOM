# How much of a translation does a solver need?

Astra · 29 December 2026 · [registered scope](../../preregistrations/ASKMAP.md) · [independent review](../../reviews/REVIEW_ASKMAP.md), established in this model.

## Example

Two catalogues each have eight entries. A librarian knows the translation between them. Sending one message up front to guide a perfect checking order needs 40,320 possible messages. Wait for the first failed check and only eight possible replies are needed. In fixed-length binary replies that is 16 bits versus three. A bad reply can waste time, but the solver can still guarantee every answer. These are counts of messages **to** the solver, assuming the librarian observes the checked prefix for free. They exclude indexing, viewing the question and discovering the translation.

## Model

Use [the cycle result](LINKBILL.md) §2. There are 2r edge tests on a circle (r≥2). Each asks whether its endpoints are in the same unknown class. The tests have public **labels**, r left and r right, in any positions. A job has a fresh hidden bijection from left to right. The reader knows that bijection. Either the reader sends one symbol **before** checks, or it sends one **immediately upon the first negative** with the prefix visible. The protocol is fixed in advance. No extra message by varying timing or remaining silent. In the paid version the solver chooses whether to ask at that moment. The reader never sees unqueried signs.

All edge answers must be returned correctly on every vertex partition for every map. The map is a hint only. Score jobs with one uniformly random left label and its matched right label negative, the other tests positive, under a uniform random bijection. For these jobs the evidence floor is 2r−1 checks. Saving the final check means leaving a negative last. Nothing can be inferred before 2r−1 checks, even with advice, since every sign pattern except a lone negative is feasible and advice cannot rule out off-distribution jobs. After 2r−1 checks the last is forced iff there have been zero or one negatives. Skip known tests.

## 1. Message size

For guaranteed attainment of the floor, the advance alphabet must have size at least r!, attained by sending the map. With a fixed message the solver's policy can capture pairs only within one tree on the labels, by the cycle result. A tree cannot contain two different perfect matchings. Their symmetric difference would contain an alternating cycle. Each message can therefore cover at most one bijection. Sending the map suffices, since the first failed test tells the solver which partner to leave last.

With the first failure visible, r symbols are necessary and sufficient. If the very first test fails, every opposite label can be its mate. Following positive answers after that failure, each reply can leave just one of these labels last. Sending the index of the mate attains the bound. On off-distribution jobs, if its mate has already appeared just finish in any order, always paying for a final check when unforced. The zero-excess lower bounds also hold with randomness by fixing coins over finitely many jobs requiring certainty.

## 2. Optimal policy with a price and a reply limit

Allow q reply symbols (1≤q≤r), with a single optional request costing λ≥0 in units of checks at the first negative. Let f(0)=0 and for positive integer d put

    f(d) = min(d−1, λd + max(0,d−q)).

The minimum expected bill above 2r−1, including the request, is

    [(r−q) f(r) + (r−1) f(q)] / r².

**Reduction.** Fix the coins. Before seeing a negative the plan is just an order. Append any inferred final label to this all-positive order. At position i let d_i count the opposite labels still to come. Each cross pair has probability 1/r², so the first break lands at i with probability d_i/r². Its partner is then uniform on those d_i labels. Without help only one can be left last along the continuation of positives. With q replies at most q can be left last, even if a reply depends on the entire bijection. Attain this by choosing min(q,d_i) candidates and using the reply to point to a candidate, using any reply when the true partner falls outside. Thus the scaled contribution is f(d_i), with no charge when d_i=0. The optional request is made just when λd_i < min(q,d_i)−1. No randomization can beat an optimum over deterministic orders.

**Order bound.** For any integer k from 1 to r,

    sum_i max(0,d_i−k) ≥ (r−k)².

Stop the order when one side first has k labels remaining and the other has b≥k. Before then, d_i≥k. The removed labels account for r²−kb pairs and there are 2r−k−b such labels. Subtract k times this count to get (r−k)². Remaining terms are nonnegative.

For 1<q<r, on positive d the straight segments between (1,0), (q,f(q)), (r,f(r)) lie below f by concavity on each interval separately. Their slopes a and b satisfy 0≤a≤1 and b≥a. Indeed if f(q)=q−1, λ≥1−1/q and f(r)=r−1. Otherwise a=λq/(q−1)≤1, and both r−1 and λr+r−q are at least a(r−1). Hence f(d) is at least

    a max(0,d−1) + (b−a) max(0,d−q).

Apply the order bound at 1 and q simultaneously. Both bounds are attained by inspecting r−q left labels, then r−1 right labels, then the remaining q left labels, then the last right label, until the first failure changes the plan. Its positive d values are r repeated r−q times, q repeated r−1 times and 1 repeated q times. These are interpolation knots. For q=1 use f(d)=d−1 on positive d. For q=r use just the chord from 1 to r and the k=1 bound. This proves the formula including endpoints.

**Consequences.** Free replies leave excess (1−q/r)². With full replies the excess is min((1−1/r)²,λ(1−1/r)). At price λ≥1−1/r one can omit all requests. At a lower price the exhibited optimum asks only on a fraction 1−1/r of jobs. A once-only build price B for an index serving T such fresh jobs must come out of the savings. With full replies and no other costs, strict improvement over the best unaided strategy requires and suffices that B < T(1−1/r) max(0,1−1/r−λ). No claim that finding the map is easy.

**Checks.** [Program](../../../experiments/translate29/check.py) and [log](../../../results/ASKMAP/check.log). All side orders, all scored maps and pairs under the constructive order, all q and six prices for r=2..5. Wrong advice still gave exact reports on every feasible pattern for r≤4. Enumerated all labelled trees at r=2,3 for the advance lower bound. No claim of historical priority.
