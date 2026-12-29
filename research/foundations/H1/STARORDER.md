# Precision changes which questions to ask

STARORDER · 29 December 2026 · [Registration](../../preregistrations/STARORDER.md)

A star circuit, a walk and a pairwise choice model share the same answer map. Knowing this map lets us predict a whole table by querying a small part. The optimal *order of growth* changes twice as the measurement precision and the required accuracy change.

The [bounded-range continuation](STARORDER_RANGE.md) gives sharp fixed-panel thresholds and a worked 100-leaf example. [Independent review](../../reviews/REVIEW_STARORDER.md) covers the argument and controls.

## The common object

A known star has a labelled center and m ≥ 2 labelled leaves. Edge i has unknown positive conductance w_i, with no bound on ratios. Clamp leaf i to 1 and leaf j to 0. Every other leaf takes the center voltage. Its current balance gives

    p(i,j) = w_i / (w_i + w_j).

This is also the probability of hitting i before j from any other state in the associated jump walk by [VOLTAGE, step 1](VOLTAGE.md). The same formula defines the Bradley–Terry pairwise choice model. In an averaging model it gives the equilibrium at a center listening to these two fixed opinions and to followers who copy the center. A center–leaf query on this star has no unknown content. A pair measurement returns one number within ε of p(i,j). If a full vector is supplied with this coordinatewise guarantee, use its center entry. The lower bounds can repeat one answer on every nonterminal entry.

Goal: predict **every** p(i,j) with maximum absolute error at most δ for every allowed input and reply sequence. Count deterministic worst-case queries. Errors may be adversarial and persistent. δ measures prediction error relative to truth. Do not equate this oracle with one Bernoulli trial per comparison. For the upper bounds the predictions can all come from one positive weight vector, except where explicitly stated.

| Regime | Fixed queries | Adaptive queries |
|---|---:|---:|
| Exact replies, exact goal | m−1 | m−1 |
| 0 < ε ≤ 1/100, 7ε ≤ δ < 1/2 | m(m−1)/2 | between ceil(log₂(m!)) and sum from i=1 to m−1 of ceil(log₂(i+1)) |
| 0 < ε ≤ 1/100, ε ≤ δ < 2ε/(1+4ε²) | m(m−1)/2 | m(m−1)/2 |

The all-pairs upper bound here returns the observed entries, clipped to [0,1] and complemented for reversed orientation. They need not fit a common weight vector. For δ ≥ 2ε a coherent all-pairs answer is also possible by choosing any compatible weights. Existence follows from the model promise. For δ < ε even reading all pairs repeatedly is insufficient: make one weight's comparison with all others 1/2 ± ε in two worlds and return 1/2 throughout. The interval from 2ε/(1+4ε²) to 6.7ε (excluding the upper endpoint) is **unresolved here** for adaptive complexity. No historical priority claim.

## Why the lower bounds differ

**Exact case.** The odds p/(1−p) give a weight ratio. Any spanning tree suffices. If the queried graph is disconnected, scale one component by a positive constant without affecting replies. Apply this to a stopped adaptive transcript too.

**Any useful fixed guarantee with positive error.** If the panel misses i,j, use weights R² and R at those positions in one world, swapped in another, and 1 elsewhere. Choose R large enough that 1/(R+1) ≤ ε and (R−1)/(R+1) > 2δ. Every measured pair then admits identical answers across the two worlds, since both heavy leaves can report certain victory against any ordinary leaf. The missing pair differs by more than 2δ. This argument also applies to deterministic rounding to a grid including 1 if the extreme probabilities round to 1. The other claims in the table are for the additive-error oracle.

**Adaptive lower bound.** Assign the m powers R through R^m to the labels in any permutation, with R as above. Returning only the identity of the winner via 0 or 1 is legal. Two different permutations reverse some pair, and its two correct answers are separated by more than 2δ. Thus at least m! leaves in the binary decision tree are necessary. This argument applies to the wider VOLTAGE prediction problem when the class includes stars.

**If precision requirements tighten.** Follow the all-half transcript. If i,j are unqueried, set weights x and 1/x there with x=(1/2+ε)/(1/2−ε), all others 1, or interchange the two. Every measured reply is admissible in both cases. The unmeasured probability is 1/2 ± 2ε/(1+4ε²). This proves the near-ε row even for adaptive procedures. No randomness or independence premise is used.

## Adaptive construction without knowing the weights

Process labels in any order. Keep a sorted list of representatives. Compare the next item to a midpoint representative, clipping the reply to [0,1]. If it lies in [1/3,2/3], attach the item to that representative and record the indicated odds as its relative weight. Otherwise use the sign to continue binary insertion. If an insertion gap is reached, install the item there as a representative. A representative is its own member with multiplier 1.

Outside the attachment band, even the worst allowed error cannot reverse the sign. Thus the representatives are in exact increasing order. When a new representative is inserted, both existing neighbors of the final gap, if present, were compared to it: the two bounds of the gap are exactly the last updates on each side. Every final neighboring pair was therefore compared when its later member arrived. Orient these observations from smaller to larger weight and floor each reported probability at ε. Their true probabilities are at most 1/3+ε. The floor keeps the odds strictly positive and the error at most ε, including for a reported zero. Set the largest representative weight to 1 and recover earlier ones by multiplying these estimated adjacent odds backwards. Multiply by each member's recorded multiplier.

With at most i previous representatives the next insertion takes at most ceil(log₂(i+1)) comparisons. Indeed, after a midpoint comparison the larger remaining subarray has at most floor(i/2) items, giving the bound by induction. No subsequent queries are needed. The count is O(m log m), while at least half the factors in m! are ≥ m/2. Listing the entire table still costs quadratic output space or time. The weights alone are a representation with m entries, whose bit lengths are not charged here.

## Uniform error bound, independent of path length

Fix two leaves. Orient them in increasing order of their representatives, breaking a tie arbitrarily. Write the odds of the first over the second as

    K × product over d successive representative edges of p_e/(1−p_e),

where K is the quotient of the two attachment multipliers. Convert final odds r to probability r/(1+r). The reverse orientation has the same absolute error.

First replace only the attachment factors by their estimates. Each attachment probability stays in [1/3−ε,2/3+ε] along the interpolation, so the log-odds derivative 1/(p(1−p)) is below 5. The logistic function has derivative at most 1/4. The two replacements therefore cost at most 2.5ε in final probability. The resulting K is at most 4 because each estimated multiplier lies in [1/2,2].

Then replace the edge probabilities one at a time. If d=0 the proof is finished. Otherwise true, estimated and intermediate p_e lie in [0,b] with b=0.344 (an upper bound on 1/3+1/100). Every edge odds is at most ρ=0.525 since b/(1−b)<ρ. Holding the other edges fixed, write s for K times their odds product. Then s ≤ 4ρ^(d−1), and the derivative of the final probability with respect to the current p is

    s / (1−p+sp)².

For s ≥ 1 this is bounded by s. For 0 ≤ s ≤ 1 its maximum over p occurs at b, and s/(1−b+sb)² is increasing up to s=1 since 1−b−sb>0. Hence each derivative is at most max(1,4ρ^(d−1)). For d=1,2,3,4, multiplying by d gives bounds 4, 4.2, 3.3075 and 4 respectively.

For d ≥ 5 instead use the bound 4dρ^(d−1)/(1−b)² on the sum of derivative bounds. This is below 3.55 at d=5 and decreases thereafter by a ratio at most 6ρ/5. Thus the total effect of edge errors is at most 4.2ε. Adding 2.5ε gives 6.7ε, in particular the stated 7ε. The derivation actually gives the adaptive upper bound already at δ ≥ 6.7ε.

## What failed and what was checked

On equal weights, reporting 0.49 for twenty consecutive pairs is legal at ε=0.01. Chaining the raw odds yields endpoint error about 0.19. Knowing the correct weak order alone fails to control accumulated error. The attachment band prevents long chains of near-unit odds. Leaving out the floor can produce zeros, and flooring means the noisy procedure can incur errors even when the particular replies are exact. Use the spanning tree construction for a guaranteed exact oracle.

[Implementation](../../../experiments/STARORDER/solve.py), [initial checks](../../../experiments/STARORDER/check.py), [log](../../../results/STARORDER/check.log), [precision checks](../../../experiments/STARORDER/boundary.py), [replay](../../../results/STARORDER/boundary-fixed.log). The [initial precision run](../../../results/STARORDER/boundary.log) failed before completion because integer division in the fixture produced a float. Using F(3) instead of 3 kept the fixture rational. No change to the solver. These checks are finite illustrations, not a population test or the proof.

The structure was supplied. The argument does not detect whether an arbitrary social process or circuit belongs to this family. The use of a known star and the absence of a lower bound on weight ratios matter. These are counts of information requests, not claims about total computation, samples, physical energy or a universal latent space.

Draft correction before review. The tentative cutoff 0.345 gave odds greater than 0.525. The valid cutoff is 0.344, still above 1/3+0.01 and with odds below 0.525.


## Related work and the role of the library

A local query for Bradley Terry and active pairwise comparisons turned up [work on incomplete pair comparisons and the Bradley–Terry model](https://arxiv.org/abs/2210.03700). The shared object here is the weight ratio. We assume a deterministic error interval around each pair probability. [Sorting and Selection with Imprecise Comparisons](https://arxiv.org/abs/1501.02911) considers unreliable order comparisons between nearby items. Our numeric oracle supplies a magnitude too, which the attachment rule needs. These references give background. The claims above use no theorem imported from either source and do not establish priority.
