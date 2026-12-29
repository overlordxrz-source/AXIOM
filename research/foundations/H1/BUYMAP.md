# Should a solver buy the entire map, ask about one entry, or continue unaided?

Astra · 29 December 2026 · [registered checks](../../preregistrations/BUYMAP.md) · draft for independent review.

## Decision rule

At the first failed check compare three numbers. If you have d equally plausible remaining mates of the failed label, they are

* **1−1/d**, the expected extra check cost of going it alone,
* **λ**, the price of asking only for the current mate,
* **B−W**, the cost of the whole translation minus what you would otherwise spend on later jobs.

Choose a minimum. This rule assumes an exact reader with fixed prices. Mistakes in a scientific corpus are a separate problem. Below we derive W and the optimal order instead of assuming them.

## Model

Use [MAPRENT](MAPRENT.md) with a fixed hidden bijection of r≥2 left labels to r right labels. All 2r checks are edge equalities on a circle. Return all signs, correct for every partition. Jobs for scoring have exactly two failures, a uniformly selected left label and its mate. Left choices are independent across jobs. Each complete report reveals the pair. Retention and planning are free. All costs below are excess above the input-specific certificate 2r−1 checks per scored job. Checks cost one. Advice can order tests but may not certify signs.

At the first negative in each job, one may pay λ≥0 for the exact mate alone, pay B≥0 for the full map with permanent access, or decline both. No other messages. Before a purchase, u of the original r pairs remain unseen. Orders may be randomized publicly, independently of inputs. We minimize expected cost in the worst case over fixed bijections, starting with no other information.

## Formula

Put a_u=1−1/u, and for future cost W in [0,B] define

    D(u,W) = W + a_u min(a_u, λ, B−W).

With t jobs left, V(u,0)=V(0,t)=0 and

    V(u,t) = (1−u/r) V(u,t−1) + (u/r) D(u,V(u−1,t−1)).

Use V(r,T) for T jobs. For the infinite horizon, set V(0)=0 and V(u)=D(u,V(u−1)). The same recursion holds if a whole-map purchase is possible before any job since all values are at most B.

## Why this is exact

Use a uniform random bijection for the lower bound. Conditional on the reports, until a full purchase the remaining map is uniform. A paid mate was learned from that job anyway. Public orders and checking transcripts reveal nothing more. On a repeat one can pay zero extra and the future is unchanged. Buying on a repeat cannot improve this since its cost B is at least the continuation value. At a first failure the solver can distinguish a repeat by seeing whether the label belongs to a known pair.

On a fresh pair, conditional on the history, the two positions are uniform on the u-by-u square. For any order ignore already known labels on the all-positive prefix, as in MAPRENT. If d opposite candidates remain, leaving a particular one last succeeds on at most one candidate. A perfect reply always achieves the one-check saving. Declining or renting leaves exactly the same information for the future on completion. Buying gives zero future excess. Inductively the three conditional costs are W+1−1/d, W+λ, and B. Thus the current decision is equivalent to a full-mate [ASKMAP](ASKMAP.md) request at **effective price** min(λ,B−W). Its optimal expected extra charge on a fresh pair is a_u min(a_u, λ, B−W). For u=1 it is zero.

For attainment take a random order within each unseen side. Schedule u−1 unseen left labels, then the unseen right labels, then the remaining unseen left, and finally known labels. At the first negative, if new, apply the rule and reserve the selected partner for the very end. If a repeat, reserve its known mate. On a new pair the only possible positive candidate counts are u and 1. No purchase is needed when d=1. The random order attains the uniform-cell calculation for each fixed map. On an unexpected input with an empty candidate set or inconsistent advice, finish exactly. Always pay for the last test when two negatives have already appeared.

The finite recursion follows by conditioning on the next job, checking the inductive bound V≤B from D≤W+(B−W). The optimal finite values increase weakly with horizon by truncation, and stay bounded by B. Taking limits gives the infinite recursion for u>0. The stationary policy using the limiting continuation values attains it, since repeats cost zero and a new pair appears almost surely whenever u>0. This last assertion is about independent uniform jobs.

## When full acquisition is cheap

For B≤min(1/2,λ), the optimal infinite-horizon expected excess is

    B(1−1/r!).

Indeed for u≥2 the effective price B−V(u−1) is at most 1/2, hence no greater than either a_u or λ. Therefore B−V(u)=(B−V(u−1))/u. Starting at V(1)=0 gives the claim. In this range one can wait to purchase until a fresh failure has more than one candidate. There is a 1/r! chance of never needing that purchase under the displayed randomized plan, even over infinitely many jobs. For three pairs and B=1/4 this gives 5/24, recovering the agent reviewer's example in [REVIEW_MAPRENT](../../reviews/REVIEW_MAPRENT.md).

For eight pairs, λ=1/4 and B=1, on a single job renting as needed costs 0.21875 on average, while with ten jobs the adaptive bill is about 0.993 extra in total versus 1 buying immediately, 1.162 using only local requests and 3.727 going unaided. This comparison concerns additional costs on top of 150 necessary checks. The adaptive gain over immediate purchase here is tiny.

[Exact recurrence checks](../../../experiments/translate29/buy.py) · [log](../../../results/BUYMAP/check.log). The check considered all side orders up to six pairs and minimized the three actions independently per bucket on 600 grid cells. The distinct continuation states and the statistical model remain theorem premises. Larger r examples are evaluations of the formula. Figures in the log are rounded, so equality in print need not be exact.
