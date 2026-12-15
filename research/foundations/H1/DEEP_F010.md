# F010 · What survives an adversarial novelty check?

**2026-12-15 · Independent follow-up to [the first audit](AUDIT_F009_11.md), not a priority certificate.** Target: [F010](F010.md), with [review and withdrawals](../../reviews/REVIEW_F010.md). **Downgrade the novelty assessment.** Do not present simultaneous sorting, the midpoint argument, or the geometric regret rate as a new general principle. The strongest overlap I found is database selection ordering: the same permutation cost functional and absolute regret, an exchange under uncertainty, and a one-crossing midpoint rule already appear together.[123][91] A separate sequential-testing paper explicitly lower-bounds policy loss by repairing inversions.[83] Neither is the exact combined result. The defensible description is a worked reduction from a bounded testing problem to a weighted rank query, followed by a continuous-information lower bound. I found no checked source stating this full interface. That is a search result, not a claim of first discovery.

## What would count as anticipation?

The private input is a strictly increasing vector `1 ≤ a₁ < … < aₙ ≤ 2`, labels public, `n≥1`. One continuous message in `R^k` is fixed **before** arbitrary public `t,s ∈ [1,2]`. The deterministic decoder must supply a correct evaluation tree for `e AND (d OR x₁ OR … OR xₙ)` with independent fair bits and prices `s,t,aᵢ`. Outcomes, not prices, are observed during execution. Compare expected probe cost with the fully informed optimum separately at every input and challenge; take the supremum, not a distribution over challenges. No continuity of the decoder. A theorem about some optimal tree, a bit protocol, a probabilistic estimate of ordinary rank, or online regret over rounds would need a reduction.

| Piece | Status after checking originals |
|---|---|
| Optimal depth-two order for a given price vector | Direct specialization of Greiner et al., Theorem 11; not a novelty claim.[1][2] |
| Common replacement of **every** tree, including a bad one, on an entire message fiber | Not implied by existence alone. Short price-uniform exchange below, followed by pointwise rearrangement. The latter is immediate from a published objective.[123] |
| Midpoint loss | Close explicit precedent for a single crossing with uncertain selectivity, not a theorem for multiple price crossings.[91][123] Exact price loss below follows by subtraction, without a new inequality. |
| Exact messages and approximation rate | Ordinary row separation for exact answers; continuous collision as in Siegel's proof. The change of loss and choice of box are deductions here.[118][3] |

## Closest original: robust predicate ordering

Alyoubi, Helmer & Wood, *Ordering Selection Operators Under Partial Ignorance* (CIKM 2015), PDF pp. 5–6, Theorem 2 and Proposition 1; compare the longer *Ordering Selection Operators Using the Minmax Regret Rule*, arXiv v1, Definitions 1–8, pp. 6–8, Theorem 2 pp. 11–12 and Proposition 1 pp. 16–17.[91][123] These are overlapping accounts, not independent replications. Three distinctions matter:

1. **Literal objective.** In the longer paper (2) a permutation costs relation size times `Σᵣ c_{π(r)} ∏_{h<r} q_{π(h)}`, with `q` the pass selectivity; (3) subtracts the scenario optimum.[123] Set relation size to one and every `q=1/2`. Multiply cost by `1/2` and add `s`. This is exactly the veto-first F010 cost, with `c=(a,t)`. The constant cancels from regret. The paper explicitly restricts its uncertainty to selectivities; evaluating its formula at different costs is our substitution, not its uncertainty theorem.[123]
2. **Quantifiers.** Their Theorem 2 asserts existence of a minimax order respecting a dominating pair. The proof swaps possibly nonadjacent operators and considers both a fixed scenario and, for overlapping intervals, a different scenario.[123] Endpoint-wise dominance need not order every realization. In the strictly separated case the sign is uniform. Here even overlapping marginal price ranges cause no problem: *within each realization* the same labels are sorted. We need domination on an arbitrary correlated fiber, not a guarantee only for the worst member of a rectangular uncertainty set.
3. **A genuine midpoint precedent.** Their Proposition 1 inserts a fixed selectivity inside one interval of a strictly dominant set, with unit costs. The midpoint is the break-even point and both placements work there.[91][123] Independently: for prefix pass product `P`, uncertain `q∈[l,u]` and fixed `z∈[l,u]`, the adjacent orders cost `P(1+z)` and `P(1+q)` locally; downstream reach `Pzq` agrees. Worst regrets are `P_max(z−l)` and `P_max(u−z)` when prefix endpoints can be chosen independently. This recovers the decision without relying on the long version's notation: its p. 10 `L` denotes accumulated cost, whereas the multiplier in the adjacent difference on p. 16 (4),(7) must be prefix **reach**, not cumulative cost.[123] The midpoint survives that distinction. One crossing does not settle a collision spanning many coordinates. But the separated box used for the dimension lower bound needs only one crossing at the selected challenge. Even this narrow part of the argument has a close precedent.

## Independent derivation: a single normalization, then an exact deficit

Fix a message and challenge. The same deterministic tree is used throughout that fiber. The following map depends only on that tree and public labels. It works on the **whole chamber** even if this particular message never occurs elsewhere.

* Prune repeats by following the known child and stop on determined subcubes. A success in the OR before `e` leaves only `e` relevant. Pruning alone need not make the next test `e`: a wasteful tree may still query unrelated leaves. **Replace that entire continuation by `e`**, which is compulsory on every such path by exactness. This is pathwise nonincreasing. Before a success, the all-failure path now specifies one OR permutation `π` and a cutoff `r` at which to test `e`; append the remaining failure chain on `e=true`. If all OR bits fail first, no veto is needed.
* Write `m=n+1`, `B_r=Σ_{h≤r}2^(1−h)c_{π(h)}`. For `0≤r<m`, `e` is always paid. Bringing it to the front while keeping `π` saves exactly `B_r/2` in expectation, since only `e=false` skips the prefix. For `r=m` the original cost is `B_m+(1−2^(−m))s`; the replacement costs `s+B_m/2`. Savings are `B_m/2−2^(−m)s ≥ (2^m−1−s)/2^m > 0`. This last comparison is **not** pathwise: all failures now incur `e`. Both signs are independent of private prices. Every non-veto root is strictly worse; this is stronger than existence of a veto-first optimum.
* Veto first gives `s+Σᵣ wᵣ c_{π(r)}`, `wᵣ=2^(−r)`. Keep the slot of `d`. For internal inversion `u>v` at positions `r<l`, swapping saves `(wᵣ−w_l)(aᵤ−aᵥ)>0` simultaneously on all inputs, even across `d`. Repeating leaves a public integer `j∈{0,…,n}` counting internal labels before `d`. No optimization separately at the colliding inputs occurred. Reversing private label orders would destroy this fixed-sign step; price feedback could destroy the common tree itself.

**Exact rearrangement regret, not just an exchange sign.** Let `c↑` be the sorted full list and `D_r=Σ_{h≤r}(c_{π(h)}−c↑_h)`. For any veto-first permutation, `D_m=0` and `D_r≥0` since no r entries cost less than the r cheapest. Substituting `D_r−D_{r−1}` into the cost difference telescopes to

    R(π) = Σ_{r=1}^{m−1} (wᵣ−w_{r+1}) D_r .                  (A)

This is just summation by parts applied to the cost functional in (2).[123] For a non-normal tree add its pruning and veto savings before applying (A); they cannot be dropped in an equality. For a normalized slot `j`, the first `i` positions either contain the first `i` internals or replace internal `i` by `d`. Thus, with `λᵢ=2^(−i−1)` and `x₊=max(x,0)`, exactly

    R_a(j,t) = Σ_{i≤j} λᵢ(aᵢ−t)₊ + Σ_{i>j} λᵢ(t−aᵢ)₊ .       (B)

Equivalently `C(j)−C(j−1)=λⱼ(aⱼ−t)`. Ties cost zero. This is weighted threshold classification with a monotone answer vector; it is not unweighted rank error. The slot family is feasible, so minimization of **any** coordinatewise nondecreasing aggregate of costs over trees equals minimization over slots, at fixed challenge. It does not follow that different aggregates pick the same slot.

**Two colliding inputs.** At an index `aᵢ<bᵢ`, take `t=(aᵢ+bᵢ)/2`, `s=1`. If `j<i` the second sum on `a` charges `λᵢ(bᵢ−aᵢ)/2`; otherwise the first sum on `b` does. This proves the deterministic max lower bound, not twice that in sum. A stronger *exact sum* formula, distinct from the withdrawn single-coordinate conjecture, is

    min_j (R_a+R_b) = Σ_i λᵢ min{(aᵢ−t)₊+(bᵢ−t)₊, (t−aᵢ)₊+(t−bᵢ)₊} .   (C)

The difference of inside choices is `aᵢ+bᵢ−2t`, increasing, so all cheaper choices form one valid prefix. Each strict straddle contributes the smaller distance to `t` times `λᵢ`; other terms vanish. This also follows by optimizing at mean prices. For max, between the two optimal ranks one regret decreases and the other increases (orient from the smaller optimal rank to the larger: the smaller-rank input's regret increases). Test the slots bracketing their crossing, including equality; outside this interval moving inward cannot hurt either. In the [review's](../../reviews/REVIEW_F010.md) sixth-unit example `(6,7,8)` vs `(10,11,12)`, `t=9,s=6` in ticks, (B) gives pairs `(17,0),(5,4),(1,8),(0,11)` in sixteenths of a tick. Minimum max is `5/16`, minimum sum `9/16`, midpoint target at index two `4/16` ticks. With just one straddle at midpoint and no others both minima equal the target. A fair mixture of the two adjacent slots halves that maximum in the one-label case. This explains both failed forecasts without extrapolating a grid or changing the deterministic claim.

## Communication and widths: what actually follows

* **Exact rank.** With `t` off the list, the unique optimal slot is `#{i:aᵢ<t}`. At equality either neighboring slot works. Distinct lists are separated by some midpoint, even if some other label ties. Thus messages must be injective. Montanaro & Osborne, §2.1, proof of Proposition 1, explicitly use ceiling log₂ of the distinct row count for deterministic one-way communication; their proposition itself concerns XOR functions.[118] Our relation allows ties, so use the disjoint-answer argument just given rather than citing a function theorem blindly. On an alphabet of `M≥n` internal prices with **real** challenges, exact fixed-length messages take `ceil(log₂ binom(M,n))` bits, attained by indexing subsets. Restricting challenges to that same grid can remove separating midpoints. On real inputs unrestricted infinite-precision discontinuous encodings are not covered by a dimension lower bound; interleave canonical binary digits after rescaling into `[0,1)` to see why.
* **Approximate sketch.** If worst regret is `≤ε`, every fiber has `maxᵢ λᵢ|aᵢ−bᵢ|≤2ε`. Conversely using one representative `b` and its optimal slot loses at most `Σᵢ λᵢ|aᵢ−bᵢ|` by (B), since every mistaken threshold lies between the two prices. These are different metrics; a coordinatewise bound is not an exact regret formula. In particular on a product of separated ordered intervals, a grid with spacing `>2ε/λᵢ` in each gives pairwise incompatible messages; multiply grid cardinalities for a packing lower bound. For a simple bit upper bound round each of the first `k` entries down on a common mesh `δ`, replace the rest by 2 and insert against that nondecreasing list. Loss is at most `δ/2+2^(−k−1)`. This is a derived coding observation, not a tight bit theorem.
* **Why ordinary sketches are different.** Cormode et al., *Relative Error Streaming Quantiles*, Theorem 1 p. 3, give a randomized one-pass comparison summary with a multiplicative rank error event for each fixed query.[82] Here a one-slot mistake can be arbitrarily cheap near a tie, or expensive across a wide gap at the same rank. A rank-error theorem is neither the stated distortion guarantee nor a matching lower bound; streaming updates, words, probability of failure, and dimension of a continuous real message are different resources.
* **Continuous lower bound, sharpened constants (deduction, not a new width theorem).** Siegel, Proposition 1 p. 5, uses an odd map into a compact set and a continuous encoder; its proof explicitly allows any reconstruction in the collision step.[3] Apply that step, not the norm-reconstruction conclusion. Set `r=k+1≤n`, choose `0<η<1`, and put ordered disjoint closed intervals of widths `uᵢ=(1−η)2^i/(2^(r+1)−2)` on the first `r` coordinates inside `(1,2)`; the total width is `1−η`, leaving room for gaps and the fixed tail. Map the Euclidean unit sphere to the centered box boundary by `z↦(uᵢ zᵢ/(2‖z‖∞))ᵢ`, then translate. Antipodal equal messages differ by a full width somewhere (`k=0` is immediate). By (B) the worst regret is at least `uᵢ 2^(−i−2)`. Let `η↓0` in the supremum. For an upper bound store the first `k` prices; use them exactly, and set every remaining threshold to `max(aₖ,3/2)` (use `3/2` for `k=0`). The list stays ordered and tail error is at most `1/2` each. Hence

      1/(8(2^(k+1)−1)) ≤ minimax regret ≤ (2^(−k)−2^(−n))/4 ,   k<n.

  For `k=0,n=1` both sides give `1/8`; exact encoding at `k=n` uses the identity. These inequalities improve loose constants in F010, not the order or an asserted sharp general constant. The encoder, not the returned rank, is continuous. The challenge is chosen **after** finding a collision. No invariance-of-domain argument is needed.

## Additional original-source checks and exclusions

* Greiner, Hayward, Jankowska & Molloy, *Finding Optimal Satisficing Strategies for And-Or Trees*, Observations 6–7, Theorem 11 p. 12, Appendix B starting p. 27 and restatement p. 20: depth-two depth-first optimality with arbitrary costs; Hellerstein et al., *Adaptivity Gaps for the Stochastic Boolean Function Evaluation Problem*, pp. 3–4, explicitly give the OR `cᵢ/pᵢ` rule.[1][2] Comparing failure-adjusted block costs `2s` and `2^m B_m` reproduces the cutoff. The common-tree proof above is independent of any missing glyphs in the older PDF and of the theorem's tie conventions.
* Gupta, Nagarajan, Tan & Zhuo, *Semi-Bandit Learning for k-of-n Sequential Testing*, v1 stamped 14 Dec 2026, p. 15 (11), Lemma 3.1 and (12): permutation representation for 1-of-n; uniform costs `C/n`, two success levels separated by `δ`, each corrected adjacent inversion saves `(C/n)(p_b−p_a)∏_{prior}(1−p)` and at least `Cδ/(2n)` on their instances.[83] Check: with arbitrary costs the saving is `P(c_a p_b−c_b p_a)` because the two orders have the same suffix reach. Equal fair probabilities and veto reach give exactly F010's geometric adjacent difference. The paper varies **probabilities**, learns over rounds, and bounds inversion count; this is a close proof analogue, not the same theorem or proof of chronological precedence over private work.
* Nadimpalli, Qiao & Rubinfeld, *No Price Tags? No Problem*, §6.1, Definition 38 and Proposition 39, printed p. 32: AND with uniformly permuted costs `1,…,n`, offline `O(1)` versus online zero-error `Ω(n)` in their investment model.[68] Not a bounded sorted vector sent once. Zong, Lehtonen & Rintanen, *Cost-Optimal Decision Diagrams for Stochastic Boolean Function Evaluation*, Theorem 1 proves #P-hardness of calculating optimal expected cost in a general model, not storage hardness of this restricted family.[67]
* Zhou et al., *Cost-aware Cascading Bandits*, Theorem 1, PDF p. 3, threshold success-per-cost above one and order selected arms by decreasing ratio; conference proof omitted.[81] Choosing a subset for net reward is not exact evaluation. Tamakoshi & Ito's NeurIPS 2026 poster abstract explicitly describes a suffix-reordering and removal decomposition; **abstract only**, no theorem attributed.[22]

## Search record and remaining risk

Local date 2026-12-15 for all searches and reads. Checked H1 notes, handoff, prior audit, review and git history through the local audit commit `8d89a58`. English public web search, up to six results per query; counts below are returned hits, not independent papers. Direct PDF/HTML checks used the URLs in Sources, including the earlier audit's Greiner, Hellerstein and Siegel links, not its paraphrases. Positive retrieval controls: the SBFE searches recovered the adaptivity-gap paper; the predicate search recovered the longer version of the conference article. Negative control on inference: replacing exact deterministic action by random mixing breaks the single-coordinate max constant. Forecast that the result reduces to familiar ingredients (85%) supported by the algebra; exact-interface stop condition not reached. No original experiment rerun or status promotion. Further review should target the independently derived constants and the predicate-ordering literature before propagation.

1. `series parallel systems testing optimal strategy depth two Boros Ben Dov pdf` (6)
2. `stochastic boolean function evaluation regret unknown test costs online algorithms` (6)
3. `robust sequential testing minmax regret series system uncertain costs test sequencing` (6)
4. `cascading bandit regret decomposition costs ordering sequential search pairwise swaps` (6)
5. `one way communication deterministic data structures rank predecessor sketch quantile lower bound` (6)
6. `rearrangement inequality exact deficit permutation weighted sum adjacent transpositions regret ranking` (6)
7. `continuous nonlinear widths diagonal operators Borsuk Ulam coordinate box lower bounds` (6)
8. `"Regret Decomposition and Bounds" cost-aware cascading bandits pdf arxiv` (1)
9. `"Cascading Bandits: Minimizing Regret" arxiv optimal order` (5)
10. `site:arxiv.org relative error quantile sketches deterministic lower bound rank queries Cormode` (6)
11. `site:arxiv.org one way communication complexity distinct rows deterministic log matrix` (6)
12. `site:arxiv.org "stochastic boolean function evaluation" learning prices unknown costs regret` (6)
13. `"sequential testing" "regret" ordering cost series inspection robust uncertainty algorithms` (6)
14. `site:arxiv.org discounted cumulative gain regret ordering swaps weighted ranking Bayes optimal` (6)
15. `"one-way" "distinct rows" deterministic communication complexity log rows pdf two party` (6)
16. `"regret" "sequential testing" series system uncertain inspection cost robust ordering minmax regret testing order` (6)
17. `"sequential testing" series system unknown probabilities costs regret online test ordering 1-of-n` (6)
18. `rearrangement inequality exact formula Abel summation permutation majorization partial sums pdf` (6)
19. `"Ben-Dov" optimal testing procedures special structures pdf parallel series reliability 1981` (6)
20. `"Tamakoshi" regret cost-aware cascading bandits arxiv openreview` (2)
21. `"minmax regret" selection ordering uncertain costs selectivities operators Alyoubi extensions costs intervals` (6)
22. `"ordering selection operators" minmax regret costs dominance interval cost uncertainty query optimizers phd thesis` (3)
23. `"minmax regret" sequencing testing costs selection predicates conjunction robust query plan cost intervals` (6)
24. `"one-way" Klauck exact quantum communication log distinct rows arxiv` (6)

**Access log (not evidence for theorem claims).** [link](https://link.springer.com/chapter/10.1007/978-1-4615-4567-5_3) — Springer small-depth testing chapter, subscription preview only; [link](https://www.researchgate.net/publication/2295953_Sequential_Testing_of_Series-Parallel_Systems_of_Small_Depth) — ResearchGate copy, HTTP 403; [link](https://pubsonline.informs.org/doi/pdf/10.1287/mnsc.27.12.1410) — Ben-Dov publisher PDF, HTTP 403; [link](https://ideas.repec.org/a/inm/ormnsc/v27y1981i12p1410-1420.html) — RePEc record only, not a proof; [link](https://openreview.net/forum?id=aHvfCNSJtd) — OpenReview cascading-bandit forum, verification page; [link](https://openreview.net/pdf?id=aHvfCNSJtd) — corresponding PDF, HTTP 403; [link](https://openreview.net/forum?id=u8Ddmggrug&referrer=%5Bthe%20profile%20of%20Shinji%20Ito%5D(%2Fprofile%3Fid%3D~Shinji_Ito1)) — other OpenReview lead, verification page; [link](https://core.ac.uk/download/pdf/83925989.pdf) — regret thesis via CORE, HTTP 403; [link](https://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.754.8087&rep=rep1&type=pdf) — XOR CiteSeerX copy, HTTP 404; used arXiv HTML; [link](https://ui.adsabs.harvard.edu/abs/arXiv:1507.08257) — ADS predicate paper, HTTP 405; used arXiv PDF. No systematic backward/forward citation closure, proprietary index or multilingual scan. In particular the thesis, early testing chain and recent cascading preprints remain priority risks. Ledger numbers retain discovery IDs; quotes are extracted text, not typeset equations (overbars, superscripts and ligatures may flatten).

## Sources

[1] https://www.cs.umd.edu/projects/reucaar/aotree.pdf
    > "By Theorem 11 for any depth two and-or tree there is an optimal depth-ﬁrst strategy."
    > "The proof (in Appendix B) shows that Theorem 11 holds for arbitrary costs; i.e., the proof does not require unit costs for the tests."
[2] https://arxiv.org/pdf/2208.03810v1
    > "test the variables xi in increasing order of the ratio ci /pi until a test reveals a variable set to true, or until all variables are tested and found to be false"
[3] https://arxiv.org/pdf/2402.04407v4
    > "Then the composition an ◦ c is a continuous map Sn → Rn so by the Borsuk-Ulam theorem there is a point z ∈ Sn such that an (c(z)) = an (c(−z))."
[22] https://neurips.cc/virtual/2026/poster/149412
    > "We develop a regret decomposition based on intermediate policies that reorder the remaining suffix and remove inefficient options one position at a time."
[67] https://arxiv.org/pdf/2606.24672
    > "The problem of calculating the expected cost of the least expected cost decision diagram is #P-hard."
[68] https://arxiv.org/pdf/2511.06170
    > "The costs of the n variables are known to be a permutation of [n] = {1, 2, . . . , n}, but the exact ordering of the costs is unknown."
    > "We start with an Ω(n) lower bound on the competition ratio, which applies to all zero-error algorithms for the AND function."
[81] https://www.ijcai.org/proceedings/2018/0448.pdf
    > "Due to space limitation, the proof of Theorem 1 is omitted."
    > "Unit Cost Ranking with Threshold 1 (UCR-T1)"
[82] https://arxiv.org/pdf/2004.01668
    > "Given S, for any y ∈ U one can derive an estimate R̂(y) of R(y) such that"
    > "there is a randomized, comparisonbased, one-pass streaming algorithm"
[83] https://arxiv.org/pdf/2612.22510
    > "For the 1-of-n problem, any policy corresponds to a permutation σ of the tests, where a test is performed only if all previous tests failed."
    > "Define permutation σ ′ obtained from σ by swapping a and b. In (11), only the term ℓ + 1 changes"
[91] https://eprints.bbk.ac.uk/id/eprint/13120/1/paper.pdf
    > "Interestingly, the correct position for σc depends only on the midpoint of the selectivity si of σi ."
[118] https://arxiv.org/html/0909.3392v2
    > "denotes the number of distinct rows in the communication matrix of g"
[123] https://arxiv.org/pdf/1507.08257
    > "The exact costs of selection operators can also be unknown, but for the moment we restrict ourselves to partially defined selectivities."
    > "If σa dominates σb , then there exists a plan p minimising the maximal regret in which σa precedes σb ."
    > "For the breakeven point, i.e. sc = (si + si )/2, σc can be placed before or after σi ."
