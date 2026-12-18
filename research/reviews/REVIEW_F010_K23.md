# F010 adaptive reader, K = 2 and 3, every n · Independent review

**Verdict: established with caveats.** For K ∈ {2, 3} and every n > K, A(n,K) = B(n,K) = 2^−(K+1)(1 − x)/(4 − 3x), with x = 2^−(n−K), holds within F010's model. The model's conditions are deterministic readers and slot decoders under the tree normal form (B), worst-case regret, and the closed chamber with the strict model reached by perturbation. The lower bound in the note is correct and its case analysis is complete. The upper bound, which the packet called the weakest link, is checked here by hand for **general n** (in fact for every 2 ≤ K < n), and numerically on the continuum for n ≤ 10. Its one load-bearing premise is the exact two-sided value of the no-information problem in REVIEW_F010_BLOCK. The K ≥ 4 section is **understated, and one statement about it is false**. At (5,4) the one-world bound is exactly 1/168, which is 95.2% of B. So the bracket's lower end should be **1/168**, not 3/512.

* The note's sentence "That is at most 93.75% of B" summarises the values found on the searched grids, so it is incomplete and ambiguous rather than false.
* The commit message of eb25e86, "(5,4) one-world <=93.75% of B", states a bound on the one-world quantity itself. That statement is **false**.

These K ≥ 4 values are this reviewer's own finding and have not been reviewed by a third agent.

Reviewed by an independent agent (a fresh agent that did not produce the work). Not formally verified.

Scope: `PACKET_F010_K23.md`, `F010_ADAPTIVE_K23.md`, `F010_RELATIONAL.md`, `F010_ADAPTIVE.md`, `F010_COMPLETE.md`, `REVIEW_F010_ADAPTIVE.md`, `REVIEW_X3_X3b_F010R.md` §4(b), `REVIEW_F010_BLOCK.md` ("Exact zero-coordinate envelope"), `experiments/f010_adaptive.py`, `experiments/f010i_*.py`, `results/F010i/*`.

Scratch (temporary): `/private/tmp/claude-501/s/351255351757/scratchpad/k23review/`. It holds `closed_form.py`, `mine.py` (my own exact solver, which imports nothing from the repo), `run_mine.py`, `upper.py`, `k4.py`, `k4b.py`, `strict.py`, `gridrun.py` and their `.stdout` files.

## Packet rows

|Row|Status|Evidence|
|---|---|---|
|Closed form|**PASS**|Sympy, symbolic in K and x (`closed_form.stdout`): U(n,K) = 2^−(K+1)(1−x)/(3−2x); v₀ = (1−x)/(4−3x); (1−v₀)U(n,K) = B; U(n,K+1) has the stated form (K → K+1, x → 2x); 2(1−x)(3−4x) − (1−2x)(4−3x) = 2x² − 3x + 2, which has negative discriminant, so it is > 0; λ_{K−1}v₀/2 = B; W = Σ_{i>K} λᵢ = 2^−(K+1)(1−x). Exact Fractions against `experiments.f010_adaptive.B` (which returns the pair (b, v₀)) for K = 2, 3 and n ≤ 12: 19 rows, 0 mismatches in b or v₀. Negative control: the wrong form with denominator (3 − 2x) mismatches in all 19 rows. The limits 1/32 and 1/64 are correct|
|Lemmas 1–3|**PASS**, with a citation fix for Lemma 3|See attack points 1 and 2. Lemma 3 is used as a *lower* bound, which needs the exact two-sided value of the no-information problem. That value is proved in REVIEW_F010_BLOCK, "Exact zero-coordinate envelope", by a coverage argument that gives both directions. F010_RELATIONAL's "Storing the first k" states the value but is phrased as the upper-bound half. My code agrees exactly (below)|
|Case analysis|**PASS**|Complete for both K; see attack point 3|
|Numbers|**PASS**|The committed rows (`run.jsonl`, `witness_K3.jsonl`, `witness_K2_stopped_at_n9.jsonl`) agree with my independent exact recomputation, which extends them to n = 14 (K = 2) and n = 13 (K = 3). I did not rerun the repo's one-world scripts. My code is stronger on one point: it takes the exact supremum over t rather than a t-grid|

## Independent recomputation: PASS

`mine.py` computes the exact worst-case regret of a "gap fibre". Some coordinates are fixed; every other coordinate is free and sorted between its nearest fixed neighbours.

* For slot j, sortedness forbids a positive left sum and a positive right sum in the same world. The free coordinates can be pushed jointly to their upper (or lower) bounds. So the maximum over the fibre is exactly max(L_j(t), R_j(t)).
* The supremum over t ∈ [0,1] is exact. Candidates are all breakpoints, plus every pairwise intersection of the affine pieces inside each interval.
* It imports nothing from the repo.

Results (`run_mine.stdout`, 72 s):

* Controls. The no-information value at (2,0) is 3/20 = LW/(L+W). A single gap [0,1] at a₂ gives λ₂/2 = 1/16.
* Tail value. For every n ≤ 12, every 1 ≤ k < n and v ∈ {0, 1/5, 3/7}, the first k known with a_k = v and the rest free in [v,1] give exactly (1 − v)U(n,k). That is 0 mismatches, in both directions, because the computation is exact.
* Witness lower bound, min over all C(n,K) read sets with the exact sup over t:
  * K = 2, n = 3…14: one-world = B in every row (for example 4095/131048 at n = 14).
  * K = 3, n = 4…13: one-world = B in every row (for example 1023/65488 at n = 13).
* Negative control. Moving v₀ by ±1/100 in the (5,2) witness drops the one-world bound strictly below B, both ways.
* Strict model (`strict.stdout`). Strictly increasing perturbations of the (5,2) and (6,3) witnesses fall short of B by 5.2·10⁻⁵ and 5.6·10⁻⁵ at ε = 10⁻³, and by 5.2·10⁻⁸ and 5.6·10⁻⁸ at ε = 10⁻⁶. The shortfall is linear in ε, so the strict supremum is B.

## Attack points

### 1. Lemma 3 as a lower bound on a fibre with a fixed prefix. PASS

Take the fibre with a₁ … a_K fixed (a_K = v₀) and the rest free in [v₀, 1].

* For t ≥ v₀, a slot j < K pays the same tail terms as slot K, since all tail prices are on its right. It also pays the nonnegative terms λᵢ(t − aᵢ)⁺ for the known prices i = j+1…K. So slot K dominates every j < K, pathwise.
* In slots j ≥ K, the known prices sit on the left with aᵢ ≤ v₀ ≤ t, so they cost 0.
* Hence, restricted to t ∈ [v₀, 1], the fibre's regret is exactly the no-information problem on [v₀, 1] with weights λ_{K+1}, …, λ_n. Its exact value, in both directions, is (1 − v₀)/(1/λ_{K+1} + 1/W) by REVIEW_F010_BLOCK. Restricting t can only lower the supremum, which is the safe direction for a lower bound.
* The specific prefix values (0, v₀[, v₀]) cannot help the decoder: they enter only through these dominated terms.
* Exact agreement in my code: 0 mismatches over n ≤ 12, all k, three values of v.

### 2. Lemma 2 fibre membership. PASS

* In every case, the moved coordinate lies strictly between its two neighbours' values in w, so sorted order is kept:
  * K = 2, 2 ∉ R: a₂ ∈ [a₁, a₃] = [0, 1].
  * K = 2, 1 ∉ R: a₁ ∈ [0, a₂] = [0, v₀].
  * K = 3, 3 ∉ R: a₃ ∈ [v₀, 1].
  * K = 3, 2 ∉ R: a₂ ∈ [a₁, a₃] = [0, v₀].
  * K = 3, 1 ∉ R: a₁ ∈ [0, v₀].
* The moved index is not in R, so the values read are unchanged. Hence, by Lemma 1, so is the read path (a deterministic reader branches only on values read).
* The Lemma 2 inequality itself is right. At t = (L+U)/2, slot j ≥ i carries λᵢ(aᵢ − t)⁺ and slot j < i carries λᵢ(t − aᵢ)⁺, and every other term is ≥ 0.
* Numbers:
  * K = 3, 3 ∉ R gives (1 − v₀)/32 > (1 − v₀)U(n,3), since U(n,3) = 1/(32 + 1/W) < 1/32.
  * K = 2, 2 ∉ R gives 1/16 > B, since B < 1/32.
  * K = 3, 1 ∉ R gives v₀/8 = 2B.
* In the strict model the intervals are open and the supremum is unchanged.
* Minor: Lemma 1 says |R| = K. A reader that reads fewer distinct indices has a larger fibre, and its regret is at least that of any K-superset. This does not matter.

### 3. Completeness of the case analysis. PASS

* K = 2: the cases are 2 ∉ R; then 2 ∈ R with 1 ∉ R; then {1,2} ⊆ R, which forces R = {1,2}. That is exhaustive.
* K = 3: the cases are 3 ∉ R; 3 ∈ R with 2 ∉ R; {2,3} ⊆ R with 1 ∉ R; and R = {1,2,3}. That is exhaustive.
* My code minimises over every C(n,K) read set, with no case split, and gets exactly B (n ≤ 14 and n ≤ 13).

### 4. Upper bound for general n. PASS (by hand, every 2 ≤ K < n; numerically K = 2, 3, n ≤ 10)

The reader reads a₁, …, a_{K−2}, then a_K. If a_K ≥ v₀ it reads a_{K−1}; otherwise it reads a_{K+1}. Set a₀ = 0.

* **Branch a_K ≥ v₀.** a₁ … a_K are known.
  * For t < a_K, slot j = #{i ≤ K : aᵢ < t} costs 0. Every tail price is ≥ a_K > t and sits on the right.
  * For t ≥ a_K, slots ≥ K see the known prices at cost 0. What remains is the no-information problem on [a_K, 1].
  * Cost: (1 − a_K)U(n,K) ≤ (1 − v₀)U(n,K) = B. The tie a_K = v₀ belongs here and gives exactly B.
* **Branch a_K < v₀.** Only a_{K−1} ∈ [a_{K−2}, a_K] and the tail a_{K+2} … a_n ∈ [a_{K+1}, 1] are unknown. The t-ranges do not interact:
  * t ≤ a_{K−2}: some slot costs 0.
  * t ∈ [a_{K−2}, a_K]: use slot K−2 or K−1 by the midpoint rule. Every price from a_K on is ≥ t and sits on the right, so it costs 0. The cost is ≤ λ_{K−1}(a_K − a_{K−2})/2 ≤ λ_{K−1}a_K/2 < λ_{K−1}v₀/2 = B.
  * t ∈ [a_K, a_{K+1}]: slot K costs 0.
  * t ≥ a_{K+1}: slots ≥ K+1 put the unknown a_{K−1} ≤ t on the left, at cost 0. The rest is the "first K+1 known" problem, which costs (1 − a_{K+1})U(n,K+1) ≤ U(n,K+1) ≤ B by the inequality 2 − 3x + 2x² > 0.
* **Edge case n = K+1.** The tail is empty and U(n,n) = 0. Fine.
* **Conclusion.** A(n,K) ≤ B for every 2 ≤ K < n. That includes K = 4, so the upper end 1/160 of the (5,4) bracket stands.
* **Premise.** The only inherited premise is the upper half of the no-information value. It is reviewed, and my code reproduces it exactly.
  * REVIEW_F010_BLOCK proves that value on an interval of length 1.
  * The cost is affine in the prices and in t, and positively homogeneous after shifting by a. So on [a, 1] the value scales by (1 − a).
  * The same scaling applies in attack point 1.

**Numerical check on the continuum** (`upper.stdout`, 183 s). I ran the reviewer's reader on sampled leaves, with the exact sup over t and the exact max over each leaf fibre.

* Sample: a_K ∈ {k/40} ∪ {v₀, v₀ ± 1/1000}. For K = 3, also a₁ ∈ {0, a₃/2, a₃}. In each branch, the second read is taken at 3–4 positions in its range.
* K = 2, n = 3…10: 138–143 leaves per pair.
* K = 3, n = 4…10: 414–429 leaves per pair.
* In every pair the maximum is ≤ B, and it equals B, attained at a_K = v₀.
* Negative controls: moving the threshold to v₀ ± 1/100 exceeds B in every pair, both ways.
* Sampling can only refute an upper bound. The hand argument above carries the proof.

**Repo grid solver on an extra pair** (`gridrun.py`, solver unchanged).

* (5,3), G = 6: A_G = 3/256 = the reviewer's reader on the same grid ≤ B = 3/208 (13.5 s). G = 6 does not contain v₀ = 3/13, so this is only a D1-type consistency check.
* (5,3), G = 13, which does contain v₀: **NOT RUN to completion.** I started it at 19:22:08 under a 1190 s alarm and stopped it myself at 2 min 48 s, with no output. The G = 6 timing scales to an estimated 25–35 min: 18.5× the worlds and about 8× the information states, with every world rescanned per state. That is over the 20-minute cap. Nothing is lost: a grid value is only a lower bound, the witness already proves A ≥ B exactly, and no grid value can test the upper bound.
* (5,2) and (6,3) need G divisible by 29 (C(34,5) ≈ 2.8·10⁵ and C(35,6) ≈ 1.6·10⁶ worlds). That is infeasible for this pure-Fraction solver within 20 minutes. **NOT RUN.**
* Grid values are lower bounds on A. A_G > B would refute B; A_G ≤ B confirms nothing about the upper bound.

### 5. The K ≥ 4 section. PARTIAL: understated in the note, false in the commit message; bracket improvable

* **Upper end 1/160: correct.** The general argument in attack point 4 covers K = 4. At (5,4): v₀ = 1/5; (1 − v₀)U(5,4) = (4/5)/128 = 1/160; λ₃v₀/2 = 1/160; U(5,5) = 0.
* **Lower end 3/512: valid but not best.** In the note, "That is at most 93.75% of B" is true only of the grids searched, and read as a bound it is wrong. The commit message's "(5,4) one-world <=93.75% of B" is a bound, and it is false.
  * At K = n − 1, every read set omits exactly one index m. That fibre's regret is exactly λ_m(w_{m+1} − w_{m−1})/2, with w₀ = 0 and w_{n+1} = 1: Lemma 2 gives the lower bound, and the midpoint rule gives the upper bound.
  * The world w = (0, 1/21, 2/21, 5/21, 10/21) gives **1/168 for every omitted m** (`k4.stdout`, exact). Then 1/168 > 3/512, and 1/168 = 95.24% of B.
  * It is also the maximum of the one-world bound at (5,4). The odd indices m = 1, 3, 5 have gaps that telescope across [0,1], which forces (8 + 32 + 128)z ≤ 1.
  * So the one-world bound at (5,4) is exactly 1/168.
  * The note searched grids 1/10 and 1/20 and the dyadic world, none of which contains 1/21.
  * Strict perturbation: the shortfall is 2.8·10⁻⁵ at ε = 10⁻³ and 2.8·10⁻⁸ at ε = 10⁻⁶.
  * **Corrected bracket: 1/168 ≤ A(5,4) ≤ 1/160** (this reviewer's finding; no third agent has reviewed it).
  * The same chain count reproduces the one-world bound 1/40 at (3,2) and 1/80 at (4,3), both equal to B.
  * At (6,5) the chain bound is 1/336. The world (0, 8, 16, 40, 80, 168)/336 attains it exactly: every omitted m gives 1/336 (`k4b.stdout`). So the one-world bound at (6,5) is exactly 1/336, against B = 1/320.
  * The commit message of eb25e86 should be corrected on the record. Its "(5,4) one-world <=93.75% of B" is false.
* **"Worlds in {0, v₀, 1}ⁿ give a bound of 0 at K ≥ 4": correct** for the pairs computed. It is easy to see at (5,4): the gaps force w₂ > 0, w₄ > w₂ and w₄ < 1, which is impossible with three levels.
* **"These are lower bounds on A, so they do not show that a better continuous reader exists": correct and properly hedged.** The G = 10 game value 7/1280 equals the G = 10 one-world value. Neither bounds A from above.

## Under-justified premises

1. **Lemma 3 citation.** The lower-bound use needs the two-sided exact value from REVIEW_F010_BLOCK. F010_RELATIONAL "Storing the first k" states the upper half. The note should also say that slots j < K are dominated (attack point 1). The step is correct, but it is not written.
2. **Model conditions not stated in the claim.** These are normal form (B) of F010_COMPLETE/DEEP_F010, deterministic readers and decoders (mixing slots can halve regret), worst-case regret, and the closed chamber with the strict model reached by perturbation. The prior review asked for exactly this.
3. **Perturbation for the witnesses.** The note cites "the review's perturbation step", which was written for grid worlds. It transfers to one-world witnesses: cost is Lipschitz in a, and Lemma 2 gap lengths and the Lemma 3 interval move by O(ε). My exact check confirms the shortfall is O(ε). One sentence in the note would close this.
4. **"Upper bound inherited … checked only for (3,2), (4,2), (4,3)".** That was accurate when written. After this review, the general-n argument has been checked by an independent agent for every 2 ≤ K < n. It has not been formally verified.

## Overclaiming or wrong wording

|Text|Issue|Suggested|
|---|---|---|
|"That is at most 93.75% of B" (K ≥ 4 section)|**Understated and ambiguous.** It is true of the grids searched, and wrong if read as a bound: the one-world bound at (5,4) is 1/168 = 95.24% of B|"The one-world bound at (5,4) is exactly 1/168 (world (0,1,2,5,10)/21), 95.2% of B"|
|Commit message eb25e86, "(5,4) one-world <=93.75% of B"|**False**, as a stated bound|Correct it on the record|
|"Bracket: 3/512 ≤ A(5,4) ≤ 1/160"|Valid but weak|"1/168 ≤ A(5,4) ≤ 1/160"|
|"Lemma 3 (tail, F010_RELATIONAL … reviewed)"|Used as a lower bound; the source states the value, not the lower half|Cite REVIEW_F010_BLOCK's exact envelope and add the dominance of slots j < K|
|"the reviewer's reader is optimal"|Correct, but conditional|"… optimal among deterministic readers with slot decoders, under normal form (B), worst case"|
|"Computed confirmation: … equals B for K = 2 (n = 3–8) and K = 3 (n = 4–8)"|Correct. It uses a t-grid, so it is a lower bound on the fibre regret that happens to reach B|Fine as is; independent exact recomputation now extends to n = 14 and n = 13|
|Lemma 2 uses U as the interval's upper end|Clashes with U(n,K)|Rename it, for example [L, H]|

The K ≥ 4 open question is now sharper. At (5,4) and (6,5), K = n − 1, the one-world bound is exactly 1/168 < 1/160 and 1/336 < 1/320, strictly below B in both pairs. Either a multi-world adversary closes the gap, or a reader beats the reviewer's reader there. Nothing in this review decides which.

## Accounting

* All runs were CPU only, in scratch.
  * closed_form: about 2 s.
  * run_mine: 72 s.
  * upper: 183 s.
  * k4 and strict: seconds each.
  * Repo grid solver at (5,3), G = 6: 13.5 s. At (5,3), G = 13: stopped by me after 2 min 48 s (projected over 20 min), no output.
* At most one heavy job of mine ran at a time. Short scripts (k4, strict, k4b, a few seconds each) overlapped my background runs. experiments.f018 and an unrelated prism job were running throughout; I left both untouched.
* One slip: I waited for `upper.py` with a foreground polling loop (`sleep 3`, about 2 minutes) instead of a background wait.
* No network was used, no git writes were made, and no existing file was modified. This file is the only file written in the repo.
