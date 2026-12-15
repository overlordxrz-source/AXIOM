# Independent review · DEEP_F010

**Pass for the stated deterministic model. Keep the novelty downgrade.** The two sharpened bounds are valid, but the lower bound can be strengthened by moving blocks of prices together. The 2015 midpoint precedent is real, not an uncertain-cost theorem. There is a separate, exact finite-scenario embedding into earlier uncertain-cost assignment. Neither comparison establishes priority for the communication result.

Scope: [DEEP_F010](../foundations/H1/DEEP_F010.md) at `4552a54`, lines 7–57, especially (A)–(C) and the constants. Prior art internally: unlike [REVIEW_F010](REVIEW_F010.md), this checks the follow-up deductions and sources, not the experimental ledger. No experiments, replay, or change to the withdrawals. The additional deductions below are reviewer arguments, not claims by the cited authors. I did not independently audit every peripheral reference in lines 59–65.

## Attacks on the proof

* **Arbitrary tree → common slot (pass).** On a pre-veto OR success, exactness forces eventual examination of `e`, not necessarily immediate examination. Replacing the whole continuation is essential. Before that success there is only one failure history; if `e` interrupts it, follow its true branch to define the rest of the permutation. With independent fair bits and no price feedback this prescription works simultaneously, not just at two fiber points. For prefix length `r<m`, the probability of each prefix probe drops from `2^(1−h)` to `2^−h` and `e` is paid surely either way. For `r=m`, subtract the extra `s/2^m` paid on all failures. The smallest possible margin is already `1/4` at `m=2,s=2`, both OR prices 1. With `n=0`, one OR price 1 and `s=2`, OR first wins; the size restriction matters. The all-failure comparison is in expectation only.
* **(A), (B) (pass).** Write each position weight as its last weight plus all subsequent drops. The last-weight term cancels because the full sums agree. Each drop multiplies the excess cost of its prefix, proving (A). For slot `j` the prefix of length `i≤n` costs `sum(a₁,…,aᵢ₋₁)` plus `aᵢ` if `i≤j`, else `t`; the optimum adds `min(aᵢ,t)`. This gives exactly (B), including the veto factor. Nonadjacent internal swaps, even across `d`, save the product of the positive price and weight differences; this needs the same label order, not disjoint marginal ranges. Use (A) **before** sorting, or add back the internal swap savings as well as pruning and veto savings when reporting an original tree's regret via (B).
* **(C) and minimax (pass).** The left-minus-right choice at `i` has sign `aᵢ+bᵢ−2t`; picking negatives first realizes the coordinate minima. More generally the common sum optimum is a slot for the mean prices, since raw costs are affine and the scenario optima are action-independent. For max, take the intervals of optimal integer slots, including both ends at ties. If they intersect the answer is zero. Otherwise from the right end of the earlier interval to the left end of the later one, the first regret increases and the second decreases. Minimize at the two integer neighbors of the crossing of their linear interpolants; interpolation is not itself an allowed action. In the recorded sixth-unit example the initial deficits in sixteenths of a tick are `(17,0)` and successive increments `(-12,4),(-4,4),(-1,3)`, giving min max 5 and min sum 9, not the single-index value 4. For one strict straddle at its midpoint, all other terms admit common zero choices (ties included); either adjacent slot sacrifices just one input. A fair random mixture halves worst **expected** loss there, so the deterministic qualifier cannot be deleted.
* **Messages (pass).** At any strict straddle every correct optimal slot for one side is `<i`, for the other `≥i`, even with unrelated ties. Thus the exact subset count needs real challenges; for `n=1` and a two-point price/challenge grid, one message suffices by putting `d` first at the low point and last at the high point. When `M=n`, there is only one subset. The packing separation must be strict: equality at `2ε/λᵢ` does not preclude a shared response. For the rounding bound use a mesh anchored at 1, `0≤k≤n`, and nondecreasing surrogates (repeats allowed). A wrong decision costs at most the price displacement times `λᵢ`, including at a surrogate tie. The stated `δ/2+2^(−k−1)` follows; this quantization is not a continuous encoder.

## Constants and a stronger lower bound

Let `λᵢ=2^(−i−1)`. For `r=k+1`, the proposed widths have sum `1−η` and equalize `λᵢuᵢ/2=(1−η)/[8(2^r−1)]`. The centered radial map is continuous on the sphere. The **translated** map need not be odd; only the composite message must be continuous for Borsuk–Ulam. This is the collision step in Siegel, Proposition 1, not an application of a norm reconstruction theorem to regret.[3] Slack fits all gaps and any fixed finite tail; taking a supremum avoids assuming a collision on a forbidden boundary. For the upper bound, if `aₖ>3/2` all tail prices lie in `[aₖ,2]`; otherwise use `3/2`. Thus half the tail weight, `(2^−k−2^−n)/4`, suffices. At `k=0` no `a₀` is needed; at `k=n` the identity is exact.

**Strengthening.** Partition all `n` indices into `k+1` consecutive nonempty blocks. Let `W_b` be the sum of its `λᵢ`, `L_b` the weight of its first index, and `H_b=1/L_b+1/W_b`. Then

    minimax regret ≥ 1 / Σ_b H_b.

Give each block an ordered disjoint interval of length `u_b=(1−η)H_b/(Σ_h H_h)`. Inside it place distinct increasing offsets spanning at most `ρu_b` from the left endpoint, `0<ρ<1/2`. Translate all entries together by one parameter in `[0,(1−ρ)u_b]`. Apply the same sphere argument to these translation parameters. In a saturated block one colliding vector is entirely in the left `ρ` fraction and the other entirely in the right `ρ` fraction. A midpoint alone is insufficient for the full block weight: a slot can split the losses. Instead set `t` at fraction `x=L_b/(L_b+W_b)` of this interval, taking `ρ` small enough that `ρ<x<1−ρ` for every block.

* A slot before the first block member loses at least `W_b(x−ρ)u_b` on the low vector, by (B).
* Every other slot loses at least `L_b(1−ρ−x)u_b` on the high vector from that first member alone.

Since `W_b x=L_b(1−x)=1/H_b`, letting `ρ,η` decrease to zero proves the bound. Taking the first `k` singleton blocks and the whole tail as the last strictly improves the reviewed lower constant whenever `n>k+1` (the final `W_b` exceeds `L_b`). For `k=1,n=3` this gives `3/64` versus `1/24`. For `k=0` it is **exact**: write `L=λ₁`, `W=Σλᵢ`. For `t=1+y`, write `P_j=Σ_{i≤j}λᵢ` and `T_j=W−P_j`. By sortedness the two sums of (B) cannot both be positive, hence slot `j` loses at most `max(P_j(1−y),T_j y)`. Choose the largest `j` with `P_j(1−y)≤D=LW/(L+W)`. If `j=n` we are done. Otherwise `y<1−D/P_{j+1}`, and `1/T_j+1/P_{j+1}≥1/L+1/W` (equality at `j=0`; for `j≥1`, `T_j≤W−L<L` and `P_{j+1}≤W`). Hence `T_j y≤D`. This matches the single-block lower bound, giving `1/8` for `n=1` and `3/20` for `n=2`. No general sharpness conclusion for positive `k`.

## Primary-source audit

**2015 — verified, with a qualification.** Alyoubi, Helmer & Wood, *Ordering Selection Operators Under Partial Ignorance*, CIKM, PDF pp. 5–6 (Theorem 2, Proposition 1), and the same authors' *Ordering Selection Operators Using the Minmax Regret Rule*, v1, Definitions 1–8, (2)–(3), pp. 11–12 and 15–17, describe the same line of work.[1][2] Their product-of-pass-rates objective at unit cardinality and pass rates `1/2`, halved and shifted by `s`, is precisely the veto-first objective. This substitution holds scenario by scenario, not as their uncertainty model. The conference conclusion p. 10 and long version p. 25 put interval **costs** in future work.[1][2] The author's 2016 thesis, *Database Query Optimisation Based on Measures of Regret*, §§9.2–9.3 pp. 187–188, explicitly confirms known operator costs and again proposes cost intervals; p. 186 distinguishes scheduling with interval processing times.[59]

* Theorem 2 is existential for an endpoint-dominating pair. The long proof changes scenarios for an overlap; it does not show a pointwise improvement on arbitrary correlated fibers.[2] Read the selectivity-only exchange with **equal costs**. At fixed pass rates `1/4,1/2` but costs `2,1`, the ostensibly dominant-first order costs `2+1/4` versus `1+2/2` in reverse. Thus the general cost formula cannot license that dominance rule for arbitrary costs.
* Proposition 1 really does insert one constant inside a strictly ordered interval family with unit costs, with either placement at equality.[1][2] In the long proof `L` on p. 10 is a sum of prefix products. Equations (4),(7) on p. 16 require their **last product** (empty product 1), not that sum.[2] With two preceding pass rates `1/4,1/2`, the multiplier is `1/8`, not `1/4+1/8`. Direct subtraction cancels the suffix and gives prefix reach times the difference; maximizing reach independently gives the same factor on both sides. If maximum prefix reach is zero, both placements work even off midpoint. This is a sufficient rule, not uniqueness.

**Uncertain cost, not selectivity — positive matches and limits.**

1. Aissi, Bazgan & Vanderpooten, *Complexity of the min-max and min-max regret assignment problems*, §§1–2, define discrete cost scenarios and minimum-cost perfect matching.[53] **Exact containment:** for any finite fiber and fixed challenge use rows for items, columns for positions and scenario costs `Cᵃ_{ih}=cᵃ_i 2^−h` with `cᵃ=(a,t)`. Matching costs are the raw permutation costs minus `s`; regret and its minimax value agree by normalization. Rational finite instances can be scaled together to integers. This is discrete correlated rank-one cost uncertainty; independent edge intervals would allow impossible scenarios. No general hardness transfers to sorted rank-one data, nor does this supply a pre-challenge encoder.
2. Kasperski & Zieliński, *A 2-approximation algorithm for interval data minmax regret sequencing problems with the total flow time criterion*, §§1–2, (1)–(2), Theorem 1, order jobs with **uncertain per-job durations**, not uncertain survival rates.[65] Total completion time weights duration at position `h` by `m+1−h`; the same duration appears across possible positions. Their midpoint schedule is a factor-two guarantee, not exact generally. With no precedence constraints and one separated crossing, the weight drop is one, so the same two-order midpoint comparison follows by subtraction. Geometric weights, arbitrary fibers and message dimension are not that theorem.
3. Liskowski et al., *Compositional Online Learning for Semantic Data Processing Systems*, §§3–4, explicitly discuss both cost and selectivity unknown at compile time and runtime reordering.[58] This is a direct database cost-uncertainty hit, not a static interval-cost minimax proof; the described learner estimates selectivity online.

**Search boundary.** English public web, up to seven results per query, including `“uncertain costs” “sequential testing”`, `“uncertain testing costs” inspection ordering`, `“unknown costs” expensive predicates`, `“minimax regret” “search costs”`, `“minmax regret” assignment interval costs`, and interval processing times / total flow time / midpoint sequencing, plus direct Birkbeck thesis lookup. The scheduling and assignment papers are positive controls against a selectivity-only search. No verified source here gives the full price-message challenge theorem. This is not systematic citation closure, a priority certificate, or a claim that cost uncertainty itself is new. Source IDs retain retrieval numbering; excerpts below were checked against extracted text with whitespace normalized.

## Sources

[1] <https://eprints.bbk.ac.uk/id/eprint/13120/1/paper.pdf>
> For future work we plan to extend our approach to costs described by intervals

[2] <https://arxiv.org/pdf/1507.08257v1>
> unknown, but for the moment we restrict ourselves to partially defined selectivities.

[3] <https://arxiv.org/pdf/2402.04407v4>
> Then for any reconstruction map

[53] <https://www.lamsade.dauphine.fr/~bazgan/Papers/ORL05.pdf>
> determining a perfect matching of minimum total cost.

[58] <https://arxiv.org/html/2608.27244v1>
> To the optimizer, these operators are black boxes whose cost and selectivity are both unknown at compile time.

[59] <https://eprints.bbk.ac.uk/id/eprint/40224/1/Fullversion-2016AlyoubiKHphdBBK.pdf>
> Future studies should extend our approach to consider unreliability in the cost estimates of operators and model the costs as intervals

[65] <https://cs.pwr.edu.pl/zielinski/publications/papers/orl08.pdf>
> Uncertain processing times are modeled by closed intervals.
