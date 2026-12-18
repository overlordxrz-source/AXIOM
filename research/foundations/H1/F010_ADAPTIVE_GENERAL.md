# F010 · Adaptive reader: A(n,K) ≤ F(n,K), 1/F = 1/B + 8·J_{K−3}, for every 2 ≤ K < n; equality for K = n − 1 (n ≥ 3) and for all n ≤ 16 ([reviewed with caveats](../../reviews/REVIEW_F010_GENERAL.md)); equality for all n in an [addendum](F010_ADAPTIVE_LOWER.md), not yet reviewed

Model: [F010_ADAPTIVE_K23](F010_ADAPTIVE_K23.md). Sorted prices 0 ≤ a₁ ≤ … ≤ aₙ ≤ 1, weights λᵢ = 2^(−i−1). A deterministic reader reads K prices one at a time, each index chosen from the values already read. After a challenge t, the decoder picks a slot j and pays Σ_{i≤j} λᵢ(aᵢ − t)⁺ + Σ_{i>j} λᵢ(t − aᵢ)⁺. A(n,K) is the least worst-case regret. B(n,K) = 2^(−(K+1))(1 − x)/(4 − 3x), x = 2^(−(n−K)), is the published reader's regret. It is optimal for K = 2, 3 ([reviewed](../../reviews/REVIEW_F010_K23.md)) and not optimal at (5,4) ([F010j](F010_ADAPTIVE_K4.md)). Forecasts and scoring: [F010k](../../../results/F010k/FORECAST.md).

**Status.** [Independent review](../../reviews/REVIEW_F010_GENERAL.md) (it replaces the F010j review lost at the 2026-12-18 account switch): Theorem 1 and Theorem 2 (n ≥ 3) established with caveats, Computation 3 established; the reviewer's own evaluator (no run formula, no t grid) reproduced all 105 values. Corrections applied 2026-12-18 and marked [corrected after review]; replaced wordings are kept verbatim at the end.

## Statements
Let J_k = ⌊2^(k+1)/3⌋ for k ≥ 0: 0, 1, 2, 5, 10, 21, 42, 85, … (Lichtenberg sequence, OEIS A000975; J_k = 2J_{k−1} + [k odd]). Set J_{−1} = 0. For 2 ≤ K < n define
  1/F(n,K) = 1/B(n,K) + 8·J_{K−3},  equivalently  F(n,K) = 3(1 − x) / (26·2^K − e − (20·2^K − e)x), e = 8 (K even), 16 (K odd).
F = B at K = 2, 3, and F < B from K = 4.

*Scope [added after review]:* normal form (B) of F010_COMPLETE (closed chamber: ties allowed), deterministic readers and slot decoders, worst-case regret, λᵢ = 2^(−i−1). If the model requires strictly increasing prices, OW is continuous in w, so strictly increasing perturbations of the tied worlds below lose only O(ε) and every lower bound holds as a supremum.

* **Theorem 1 (upper bound, every 2 ≤ K < n).** A(n,K) ≤ F(n,K), achieved by the *parity reader* below at every K [corrected after review: "attained"; and the induction now starts at K = 2 so that the parity reader, not the published one, carries the bound at K = 3].
* **Theorem 2 (K = n − 1, every n ≥ 3)** [corrected after review: "every n ≥ 2"; n = 2 is K = 1, outside Theorem 1, and J_{−2} is undefined; A(2,1) = U(2,1) = 1/16 holds separately, by reading a₁]. A(n, n−1) = F(n, n−1) = 3/(8(2^(n+1) − 1)) for odd n and 3/(8(2^(n+1) − 2)) for even n: 1/40, 1/80, 1/168, 1/336, 1/680, …
* **Computation 3 (exact rationals).** A(n,K) = F(n,K) for every 2 ≤ K < n ≤ 16 (105 pairs). The lower bound comes from one explicit world per pair, evaluated exactly; the upper bound is Theorem 1.
* **Conjecture 4.** A(n,K) = F(n,K) for all 2 ≤ K < n. The open half is A(n,K) ≥ F(n,K) for n > 16, K ≤ n − 2; OW(w*) ≥ F is one sufficient route [corrected after review: the two were conflated]. A proof by that route for every n is in the [addendum](F010_ADAPTIVE_LOWER.md), not yet reviewed.

So the published reader is optimal exactly for K ≤ 3. Above that, the optimal regret improves by at least 8·J_{K−3} in 1/A, independent of n, and by exactly that much wherever the lower bound is known. The ratio F/B = (24 − 18x)/(26 − 20x) + O(2^(−K)) tends to 12/13 as K and n − K grow, so the gain over the published reader is at most about 1/13 [corrected after review].

## The parity reader
* **K odd:** read a₁. Then run the (n − 1, K − 1) reader on a₂,…,aₙ rescaled to [a₁, 1].
* **K even:** read a₂. If a₂ < c = 8F(n,K), skip a₁ and run the (n − 2, K − 1) reader on a₃,…,aₙ rescaled to [a₂, 1]. Otherwise read a₁, then run the (n − 2, K − 2) reader on the rescaled tail.
At K = 2 this is the published reader (c = v₀); at K = 3 it differs from it only by rescaling the threshold to the tail [corrected after review: "At K = 2 and 3 this is the published reader"]. From K = 4 they differ: the published reader always reads a₁ first, while at even budgets the parity reader reads a₂ first and reads a₁ only if a₂ ≥ c. A small a₂ pins a₁ to within a₂/8 of regret, so a₁ is skipped.

## Proof of Theorem 1
**Separation at a read price** (F010j, stated there for r = 2; for r = 1 the prefix is empty). Once a_r = v is known, every challenge t < v is served by a slot j < r, and the cost then depends only on a₁,…,a_{r−1} ∈ [0, v] (original weights). Every t ≥ v is served by a slot j ≥ r, and the cost then depends only on the tail on [v, 1], whose weights are divided by 2^r. Leaf regret is the larger of the two. Hence:
* (R1) A(n,K) ≤ A(n−1,K−1)/2 (read a₁; the tail is scaled by (1 − a₁)/2 ≤ 1/2).
* (R2) A(n,K) ≤ max(y/(1 + 8y), ξ) with ξ ≥ A(n−2,K−1)/4 and y ≥ A(n−2,K−2)/4 (F010j Claim 2).

**Induction on K.** Base K = 2: A ≤ B = F, by the published reader, which is the parity reader at K = 2 [corrected after review: base was K = 2, 3]. Suppose the bound holds for all budgets below K and every n.
* *K odd ≥ 3.* By (R1), A(n,K) ≤ F(n−1,K−1)/2. Since 1/B(n−1,K−1) = ½·1/B(n,K), 2/F(n−1,K−1) = 1/B(n,K) + 16J_{K−4}. This equals 1/F(n,K) because J_{K−3} = 2J_{K−4} (K − 3 is even; at K = 3, J₀ = 2J_{−1} = 0, i.e. B(n−1,2)/2 = B(n,3)).
* *K even ≥ 4.* Use (R2) with y = F(n−2,K−2)/4 and ξ = F(n−2,K−1)/4. Since 1/B(n−2,K−2) = ¼·1/B(n,K), 1/y + 8 = 1/B(n,K) + 32J_{K−5} + 8, which is 1/F(n,K) because J_{K−3} = 4J_{K−5} + 1 (K − 3 is odd). So y/(1 + 8y) = F(n,K). It remains to show ξ ≤ F(n,K). With M = 2^K ≥ 16 and x = 2^(−(n−K)) ∈ (0, ½], F(n−2,K−1) = 3(1 − 2x)/(13M − 16 − (20M − 32)x). We need F(n−2,K−1) ≤ 4F(n,K). Cross-multiplying (both denominators are positive), this is equivalent to (26M − 56) − (60M − 168)x + (40M − 112)x² ≥ 0. The quadratic's leading coefficient is positive and its vertex sits at x = 3/4. So on (0, ½] it is smallest at x = ½, where it equals 6M > 0. (At n = K + 1, F(n−2,K−1) = A(K−1,K−1) = 0.) ∎

## Lower bounds
**One-world lemma** (as in F010i/K23). Fix a world w. A deterministic reader reads some K-set S on w, and every sorted world that agrees with w on S follows the same path. So A ≥ OW(w) := min over K-sets S of the regret of that fibre. Fix t inside the gap of a maximal run of unread coordinates i+1,…,i+m between known values lo < hi (0 and 1 at the ends). Every other coordinate is then on the correct side of t, so the slot stays inside the run. The cost is the no-information problem on m prices scaled by (hi − lo)·2^(−i), whose value is U(m,0) = 1/(4 + 1/Σ_{k≤m} λ_k) ([REVIEW_F010_BLOCK](../../reviews/REVIEW_F010_BLOCK.md)). Challenges outside every open run gap, and degenerate runs (lo = hi), cost 0 [added after review]. So OW(w) = min_S max_runs (hi − lo)·2^(−i)·U(m,0).

**Proof of Theorem 2.** For n ≥ 3, let c₀ = c₁ = 0 and c_i = c_{i−2} + 2^(i+1), and set w_i = c_i/c_{n+1} for i = 1,…,n. At K = n − 1 every S omits one price m, whose run has cost λ_m(w_{m+1} − w_{m−1})/2 = 2^(−m−2)·2^(m+2)/c_{n+1} = 1/c_{n+1}, for every m. So A(n, n−1) ≥ 1/c_{n+1}. One checks c_{n+1} = 1/B(n, n−1) + 8J_{n−4} = 5·2^n + 8J_{n−4}, so this equals F(n, n−1); with Theorem 1 that gives equality. *Remark:* telescoping the same constraints along the chain of indices m ≡ n (mod 2) shows that no world gives a one-world bound above 1/c_{n+1} at K = n − 1. ∎

**Computation 3.** The explicit world is w*_i = 8F(n,K)·J_{min(i−1, K)}: a scaled Lichtenberg chain up to coordinate K + 1, then ties. At K = n − 1 it is Theorem 2's world. OW(w*) = F(n,K) holds exactly at all 105 pairs 2 ≤ K < n ≤ 16 ([raw](../../../results/F010k/family.jsonl)). The worlds were found by an exact-LP ascent at n ≤ 9 ([search](../../../results/F010k/search.jsonl), 20/20 pairs), and the pattern was read off and then tested to n = 16 under a forecast.

## Checks
* Divide-and-conquer table: the best reader splitting at any first index r, with any allocation of the remaining reads, equals F at all 2 ≤ K < n ≤ 16 ([dc](../../../results/F010k/dc.jsonl), [checks](../../../results/F010k/checks.jsonl)). The best first read is always a₁ (K odd) or a₂ (K even); later first reads at most tie (forecast M6 missed).
* Controls: the divide-and-conquer table equals U(n,1) at K = 1 and B at K = 2, 3 for all n ≤ 14 (reviewed theorems). It is ≤ the F010j recursion at every 4 ≤ K < n ≤ 10 [corrected after review: "everywhere"]. On 60 random worlds F010i's grid evaluator never exceeds the run formula (largest gap 1.4·10⁻⁵, from its t grid); exact agreement on 3,000 random fibres, n ≤ 12, is the reviewer's [corrected after review: "agrees" was one-sided]. Scaling w* by 1 ± 1/100 lowers OW below F at 55/55 pairs. No world evaluated anywhere exceeded F.
* **Missed control (P2):** moving the last tied price of w* to 1 left OW = F at 45/45 pairs. The tied tail is not pinned. No rescue claimed.
* **Independent of the run formula** ([checks](../../../results/F010k/checks.jsonl)): F010i's vertex evaluator `lb1` gives exactly F on w* at (6,4), (7,5), (8,6). At (7,4) the forecast's t set (fractions k/120 of each gap) gave 671/94464 < F, because the worst t of a 3-price run lies at 4/11 of its gap. Adding the no-information worst points (2/5, 4/11, 8/23, …) gives exactly 7/984 = F (post hoc, [file](../../../results/F010k/checks_q2_posthoc.jsonl), [script](../../../experiments/f010k_q2_posthoc.py) committed after review; a post hoc t set cannot inflate a lower bound, since any t set gives one). Forecast Q2 is scored a miss as worded.
* **Finer-grid check of F010j's reader** (replaces reader_den21.jsonl, which was committed empty when the run was interrupted at the account switch): the exact leaf regret of the read-a₂-first reader, maximised over every sorted world on the 1/21 grid (65,780 worlds) and the 1/42 grid (1,533,939), is exactly 1/168 and never above. Positive control: the published reader reaches exactly 1/160 on the 1/10 and 1/20 grids. This search uses the run formula; it is a falsification attempt on Claim 2, not a proof.

## What it means, and what it does not
* Within F010's model (normal form, deterministic readers, worst-case regret), the value of adaptive reading is now known in closed form for every budget, up to the open lower half of Conjecture 4 beyond n = 16.
* **Mechanism.** In ordered data, one read value bounds others ("certifies" means only this): a small a₂ bounds a₁. The optimal reader spends its first read where certification pays, and the pattern alternates with the budget's parity. This is a priced, exact instance of "what is worth reading depends on what was just read".
* **Not shown:** randomised readers; average-case regret; other weight sequences (all results use λᵢ = 2^(−i−1)); and the novelty of any of this ([ledger](F010_NOVELTY.md): novelty unconfirmed; A000975 is a new search key).

## Wording replaced after review (verbatim, withdrawn)
* Title: "The optimal adaptive reader for every budget: … (upper bound proved for all n; lower bound proved for K = n − 1 and computed exactly for n ≤ 16); not yet independently reviewed".
* "Theorem 2 (K = n − 1, every n ≥ 2)"; "attained by the parity reader"; "Base K = 2, 3: A ≤ B = F (published reader)"; "At K = 2 and 3 this is the published reader".
* "the optimal regret improves by a constant 8·J_{K−3} in 1/A"; "The relative gain F/B … approaches 12/13".
* "Only the lower half is open: OW(w*) ≥ F for n > 16"; "It is ≤ the F010j recursion everywhere"; "The fast run formula agrees with F010i's vertex evaluator on 60 random worlds".
