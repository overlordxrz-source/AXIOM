# F010 · Independent check of the block bound and zero-coordinate value

**PASS — established as stated in the deterministic model.** Every fixed partition into `k+1` nonempty consecutive blocks gives the claimed lower bound (`0≤k<n`). For `k=0` it is the exact minimax value for every finite `n≥1`. For positive `k` the argument supplies a lower bound, not a matching decoder.

**Prior art and attribution.** [F010, line 13](../foundations/H1/F010.md#L13) gave the coarse bounds `2^(−k−5)` and `2^−k`. [DEEP_F010, lines 53–57](../foundations/H1/DEEP_F010.md#L53) sharpened them and noted equality at `k=0,n=1`. The block construction and general zero-coordinate equality are **reviewer deductions** in [REVIEW_DEEP_F010, lines 18–27](REVIEW_DEEP_F010.md#L18), not claims of those earlier notes or cited authors. This check uses a trimmed interval for the challenge and a separate interval-cover proof of exactness. No priority claim or change to the withdrawn forecasts.

## PASS · Reduction and quantifiers

Use [DEEP_F010, lines 7 and 24–40](../foundations/H1/DEEP_F010.md#L24): strictly increasing prices in `[1,2]`, public label order, independent fair bits, no price feedback. Write `V(n,k)` for the infimum over continuous pre-challenge encoders into `R^k` and deterministic exact tree decoders of the supremum of expected excess cost over prices and public `s,t∈[1,2]`.

At fixed message and challenge the same tree serves both inputs. After removing redundant tests and replacing pre-veto OR successes by the compulsory veto, moving the veto first saves half the expected pre-veto OR cost, less `s·2^(−n−1)` only if all `n+1` OR tests precede it. In that case the saving is at least `1−(1+s)2^(−n−1)>0`. Sorting internal labels while keeping `d` fixed reduces cost on both inputs because position weights `2^−h` decrease. Thus a **common** slot `j` (number of internal labels before `d`) suffices for lower bounds, and every such slot is feasible. Moving from `j−1` to `j` changes cost by `λⱼ(aⱼ−t)`, where `λᵢ=2^(−i−1)`. Summing wrong-side increments relative to the sorted optimum gives

    R_a(j,t) = Σ_{i≤j} λᵢ(aᵢ−t)₊ + Σ_{i>j} λᵢ(t−aᵢ)₊.

## PASS · Collision, split slots and limiting constant

For each block `b` starting at `p`, set `L_b=λₚ`, `W_b=Σ_{i∈b}λᵢ`, `H_b=1/L_b+1/W_b`, and `S=Σ_b H_b`. For `0<η<1`, fit closed intervals `[q_b,q_b+u_b]` in order inside `(1,2)` with positive gaps, where `u_b=(1−η)H_b/S`. Their lengths sum to `1−η`.

Choose `0<ρ<1/2`. Within each block use distinct increasing offsets in `[0,ρu_b]`. For `z∈S^k` add to every offset in block `b` the quantity

    q_b + (1−ρ)u_b (1+z_b/‖z‖∞)/2.

All prices remain strictly ordered. The composite with the encoder is continuous into `R^k`, so Borsuk–Ulam gives equal messages at `z,−z` (automatic for `k=0`). Oddness of the price map is unnecessary. In a block attaining `|z_b|=‖z‖∞`, the low input has every block price at most `A=q_b+ρu_b`, the high input every block price at least `B=q_b+(1−ρ)u_b`.

Suppress block subscripts. Now choose `s=1` and `t=A+(B−A)L/(L+W)`. If `j<p`, the low input loses at least `W(t−A)`. If `j≥p`, even a split immediately after the first member costs the high input at least `L(B−t)`. Both charges equal

    (B−A)/H = (1−2ρ)(1−η)/S.

Other terms cannot cancel them. The bound is uniform in the saturated block and decoder. Taking the supremum and sending both slack parameters to zero gives `V(n,k)≥1/S` without requiring coincident prices or a limiting collision. The review's untrimmed fraction `x=L/(L+W)` also works: its two charges are `u/H−ρWu` and `u/H−ρLu`, with errors vanishing uniformly over finitely many blocks.

## PASS · Exact zero-coordinate envelope

With no information, fix `s=1` for the lower bound; the upper decoder can ignore `s`. Put `y=t−1`, `P_j=Σ_{i≤j}λᵢ`, `W=P_n`, `T_j=W−P_j`, `L=λ₁`. For any slot, sortedness excludes a positive left and positive right error simultaneously. Moreover prices can all approach 2 or all approach 1 while strictly ordered. Hence the **exact supremum** for slot `j` is

    E_j(y) = max{P_j(1−y), T_j y}.

For a target `D≥0`, slot `j` covers the interval `[1−D/P_j, D/T_j]` intersected with `[0,1]`, omitting the lower constraint at `j=0` and upper at `j=n`. Both endpoints move right with `j`. Coverage is equivalent to bridging every consecutive gap:

    1−D/P_{j+1} ≤ D/T_j,   0≤j<n.

Indeed a failed inequality leaves an uncovered point between all slots `≤j` and all slots `≥j+1`. Conversely, for each `y` take the largest slot satisfying the lower constraint; if not last, the next lower endpoint exceeds `y`, so the displayed inequality supplies the upper constraint. This also handles ties and endpoints.

Thus `V(n,0)=max_{j<n} (1/T_j+1/P_{j+1})^(−1)`. At `j=0` this is `LW/(L+W)`. For `j≥1`, `T_j≤W−L<L` by the finite geometric series, and `P_{j+1}≤W`, so every other candidate is strictly smaller. The maximum is therefore exactly the one-block constant. The decoder attains this worst-case supremum; the price vectors need not attain it.

## PASS · Constants and boundary checks

* For `r=k+1` singleton coordinates the original sharpened denominator is `Σ_{i=1}^r 2/λᵢ=8(2^r−1)`, equivalently the original widths equalize `λᵢuᵢ/2` at `(1−η)/[8(2^r−1)]`. Keeping the first `k` singletons and grouping the remaining tail replaces only `2/λᵣ` by `1/λᵣ+1/W_tail`. Equality holds for `n=r`; improvement is strict for `n>r`.
* At `k=1,n=3`, `W_tail=3/16`, giving `1/(8+8+16/3)=3/64` versus `1/24`. This is not an exact-value assertion. At `k=0`, `L=1/4`, `W=(1−2^−n)/2`, giving `1/8` for `n=1` and `3/20` for `n=2`.
* The earlier upper bound is half the tail mass, `(2^−k−2^−n)/4`: store the first `k` prices and use `max(aₖ,3/2)` for the rest (`3/2` alone if `k=0`). This preserves order and every mistaken comparison spans at most `1/2`. At `k=n` the identity gives zero; no such block partition applies.

Analytical review only. No experiments or empirical claims.
