# When does a single reference suffice?

A bounded-range continuation of [STARORDER](STARORDER.md). All probabilities are p(i,j)=w_i/(w_i+w_j). There are m ≥ 3 leaves and the largest weight is at most R times the smallest, with 1 ≤ R < ∞ known. Each measurement has arbitrary additive error at most ε in (0, 0.01]. We minimize the worst absolute error over the whole table. Predictions can be made entry by entry with the reverse prediction its complement. They need not arise from one common weight vector. This distinction matters for interval midpoints.

## A sharp answer for fixed choices

Write σ(z)=z/(1+z) for positive odds, and odds(p)=p/(1−p). Define

    U = R/(1+R),    H = U−1/2,    C = min(H, ε),
    B = max(1, odds(U−2ε)),       M = R/(R+B) − 1/2.

Here H is the radius without looking, C the radius with every pair, and M the **smallest radius achievable while omitting even one pair**. In particular a design comparing every leaf against just one reference attains M. The optimal number of fixed comparisons for target error δ is

| Required accuracy | Minimum number |
|---|---:|
| δ ≥ H | 0 |
| M ≤ δ < H | m−1 |
| C ≤ δ < M | m(m−1)/2 |
| δ < C | impossible |

Empty intervals are ignored. When M < H, at error M the minimum labelled panels are **exactly the m stars**, counting unordered sets of queries. These are stars on the m labels used to choose measurements, distinct from the original electrical star on m+1 vertices.

### Necessity

With no observations use 1/2 everywhere. Two extreme weights R and 1, interchanged, attain its error H. More generally on any disconnected measurement graph give one connected component weight R and all other components weight 1 or vice versa. Every observation can be 1/2. Cross-component predictions have minimax error at least H. This argument also applies to an adaptive procedure stopping on an all-half transcript with fewer than m−1 comparisons.

With all pairs, clip to [1−U,U] or use 1/2 if H is smaller. On the all-half transcript set one distinguished weight to odds(1/2 ± C) and all others to 1. Both worlds satisfy the ratio bound. Their predictions for that label differ by 2C. This proves the impossibility row, including against adaptive queries.

If the pair i,j is missed, assign them weights R and B in either order and all others 1. Since 1 ≤ B ≤ R and U−σ(B) ≤ 2ε, all observed answers have compatible midpoints. The missing pair differs by 2M. This shows every fixed proper panel has worst error at least M. It does not apply to a panel chosen after seeing replies, since the witness depends on the missed edge.

### Sufficiency

Use any panel in which each missing pair i,j has a common measured neighbor k. For each of i and j orient its observation against k, intersect its probability interval of radius ε with [1−U,U] and convert both ends to odds. Divide the resulting positive intervals for w_i/w_k and w_j/w_k, map the result back to probability and intersect with [1−U,U]. Predict the midpoint. The true answer is inside by cancellation of the unknown reference weight.

If H ≤ 2ε, then B=1 and M=H. Otherwise let L=log(R/B). On [1−U,U], the largest log-odds change over any interval of width at most 2ε is L. Indeed the derivative 1/[p(1−p)] is symmetric and grows away from the midpoint, so a fixed-width integral is largest at an endpoint, by sliding the interval and subtracting the two endpoint derivatives. The difference of the two log-odds intervals has length at most 2L. The inverse log-odds function has a symmetric derivative decreasing away from zero, hence maps such an interval to a probability interval longest when centered at zero. Its length is at most σ(exp(L))−σ(exp(−L))=2M. Intersecting with the range cannot enlarge it. For measured pairs use the full-panel rule, since C ≤ M (shown directly below).

To verify C ≤ M directly in the nontrivial case, the derivative of log-odds is smallest around 1/2. Thus L is at least the log-odds span from 1/2−ε to 1/2+ε, giving M ≥ ε. In fact L exceeds that span here. Together with necessity, this gives the entire table.

### Why longer paths cannot tie at the threshold

Assume M < H, equivalently H > 2ε, so B>1. Suppose i and j have neither a direct comparison nor a common neighbor. Their measured neighborhoods are disjoint. In world one give i weight R and j a slightly reduced weight B' below B but above 1. In world two interchange these roles. In each world raise the neighbors of the heavier endpoint to 1+η, leaving every other ordinary label at 1.

Take 0<η≤min(ε,(R−1)/2). At B'=B, the gap on edges touching i or j is the absolute difference between R/(R+1+η) and σ(B)=U−2ε. Increasing the denominator lowers U by at most η, so this gap is strictly less than 2ε. By continuity it remains below 2ε for some B'<B. Between ordinary vertices the largest gap across worlds is η/(2+η), also below 2ε. All measured midpoints are compatible, yet the missing probability gap exceeds 2M. So a proper panel attains M precisely when its diameter is at most two.

A connected graph on m labels with m−1 edges is a tree. A diameter-two tree is a star: the middle of any longest two-edge path must be adjacent to every other vertex, or there is a longer path. There are exactly m choices of this middle label. No ordering of the same queries is counted separately.

## Adaptive consequence for fixed R

For H > δ ≥ 7ε, the preceding adaptive lower bound gives m−1. The representative algorithm of STARORDER uses at most

    (m−1) ceil(log₂(1 + min(m−1, 1 + floor(log(R)/log(40/21)))))

queries. Each neighboring pair of representatives has smaller-to-larger true weight ratio at most 0.525=21/40 by the separation proof, so their number is at most 1+floor(log(R)/log(40/21)). Apply the binary insertion bound to each item after the first. For fixed R this is linear in m. In particular, even a fixed finite range can leave a quadratic versus linear gap between fixed and adaptive query counts.

For R=100 and ε=0.01, M=10201/39998 (about 25.5 percentage points), H=99/202, C=0.01. At δ=0.07 the fixed panel needs all pairs. There are at most eight representatives since (40/21)^7 ≤ 100 < (40/21)^8. At m=100 the adaptive upper bound is 396 queries versus 4,950. At δ=M, 99 fixed queries suffice and are optimal even allowing adaptivity. At δ=0.01 the all-half argument in STARORDER forces all pairs even adaptively, since its two weights have ratio (51/49)^2 < 100. These are worst-case statements for the stated oracle. None prices the work required to measure one probability.

[Finite checks](../../../experiments/STARORDER/bounded.py) and [output](../../../results/STARORDER/bounded.log) cover all panels on 3 to 5 vertices for five choices of R, one witness per proper panel, strengthened witnesses for the relevant distant pairs and a rational grid of interval calculations. The sharp upper bound and necessity for all sizes are analytic. There is no claim of novelty relative to the literature.

## One concrete replay

[Code](../../../experiments/STARORDER/example.py) and [output](../../../results/STARORDER/example.log). Present the 100 weights 1 through 100 in the order 1+(37i mod 100) for i=0 through 99. Report each requested probability rounded to the nearest 0.02. The solver selected five representatives, made 188 comparisons and predicted the remaining 4,762 without querying them. Its maximum error over **all** entries was 1051/40575, about 2.59 percentage points. The 396 upper bound covers all admitted instances, while 188 describes only this constructed ordering and error pattern. A separate pair of worlds agreed within the allowed noise at all 4,949 common measurements while forcing a minimax error above 25 percentage points at the omitted pair. That witness uses the full adversarial error allowance. It is not a result about the particular rounding grid of the illustration.

[Independent review](../../reviews/REVIEW_STARORDER.md). One earlier code comment on the stronger witness described the tolerance boundary as attained. The implemented midpoint moves only halfway toward it, as the corrected comment now states.
