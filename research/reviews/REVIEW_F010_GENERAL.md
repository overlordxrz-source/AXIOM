# F010 adaptive reader for every budget (F010j Claims 1–2 and F010k) · Independent adversarial review

**Verdict in one paragraph.** I could not break the mathematics. Theorem 1 (A(n,K) ≤ F(n,K) for every 2 ≤ K < n) is correct: every step of the separation argument, R1, R2 and the induction algebra checks by hand and symbolically. Theorem 2 (A(n, n−1) = F(n, n−1)) is correct for every n ≥ 3. The stated range "every n ≥ 2" includes n = 2 (K = 1), which neither Theorem 1 nor the definition of F covers. The value there, 1/16, is still true, but by a separate argument. Computation 3 (A = F at all 105 pairs 2 ≤ K < n ≤ 16) is **independently reproduced**. I used my own exact evaluator, which uses neither the run formula nor the formula for U(m,0); it got OW(w*) = F at 105/105 pairs. My implementation of the parity reader, written from the note's text, never exceeded F on any world I tried, and it reached F exactly at w*. The controls work: the published reader and mis-thresholded parity readers do exceed F. The defects are all in wording, scope and reproducibility: a one-line gap in the base case of "attained by the parity reader" at K = 3 (closed here by R1), the title, "improves by a constant", "relative gain … 12/13", "≤ the F010j recursion everywhere", Theorem 2's n = 2, the missing strict-model and model-scope sentences, a symbol clash in the proof, a post hoc evidence file with no committed script, and a stale pointer in the F010j note to an empty file. Nothing contradicts the reviewed K = 2, 3 theorem.

Reviewed by a fresh agent with no shared context. Not formally verified. Scope: `PACKET_F010_GENERAL.md`, `F010_ADAPTIVE_GENERAL.md`, `F010_ADAPTIVE_K4.md`, `F010_ADAPTIVE_K23.md`, `REVIEW_F010_K23.md`, `REVIEW_F010_BLOCK.md`, `F010_RELATIONAL.md` (published reader), `experiments/f010k_{dc,search,family,checks}.py`, `experiments/f010j_{reader,recursion}.py`, `experiments/f010i_oneworld.py`, `results/F010k/*`, `results/F010j/*`, git history `cfd0b3a..7f59a4c`.

Scratch (temporary, not evidence): `/var/folders/_p/fbqbbk0x7sbf8l4wjwzrz4d80000gn/T/tmp.rasi8kNLGk/`. It holds `ev.py` (my evaluators; it imports nothing from the repo), `algebra.py`, `validate.py`, `ow_wstar.py`, `parity.py` and `ow_attack.py`, their outputs, and the replay outputs.

---

## Independent machinery (what my numbers rest on)

**Evaluator X (exact, no run formula, no U formula).** Fix a fibre: read coordinates are fixed, and each unread coordinate i lies in [lb_i, ub_i] between its read neighbours (0 or 1 at the ends), sorted.

* For slot j, sortedness means that in any one world at most one of the two sums in R_a(j,t) is positive. So sup over the fibre of R_a(j,t) = max(L_j(t), R_j(t)), with L_j(t) = Σ_{i≤j} λᵢ(ubᵢ − t)⁺ and R_j(t) = Σ_{i>j} λᵢ(t − lbᵢ)⁺. Both extremes are attained, at the all-upper and all-lower worlds.
* L_j increases in j and R_j decreases in j. Hence min_j max(L_j, R_j) = max_{1≤j≤n} min(L_j, R_{j−1}). The proof: let j* be the first j with L_j ≥ R_j, and compare both sides with min(L_{j*}, R_{j*−1}).
* In t, L_j is nonincreasing and R_{j−1} is nondecreasing. So sup_t min(L_j, R_{j−1}) is their common value at the crossing. I find the crossing exactly by bisection over breakpoints, then solve the linear piece.
* The fibre regret is the maximum over j of these crossing values. OW is the minimum over all C(n,K) read sets. An early exit is used only once a set is already worse than the current minimum.

**Evaluator V (brute force).** Take the vertices of each run's order polytope (the first s coordinates at lo, the rest at hi). The cost is convex in a, so the maximum over the fibre sits at a vertex. I take the exact sup over t from all pairwise intersections of the affine pieces between breakpoints.

**Validation** (`validate.out`):

* X = V exactly on 400 random fibres (n ≤ 6) and on OW of 40 random worlds (n ≤ 5): 0 mismatches.
* X = 1/168 on (0,1,2,5,10)/21 at K = 4. Negative control: moving a₂ to 1/20 drops it to 79/13440 < 1/168.
* **The note's run formula equals X exactly on 3000 random fibres, n ≤ 12, including runs touching 0 or 1, ties, empty runs and K = 0: 0 mismatches, and never above.**
* Negative control: replacing U(m,0) by 1/8, its single-price value, does mismatch.

---

## Attack points

### 1. Separation at a read price. PASS

Note line 25. Let a_r = v be known.

* **t < v.** Every i ≥ r has aᵢ ≥ v > t. A slot j ≥ r pays λ_r(v − t) > 0 plus the j = r−1 cost, so slots j < r dominate pathwise. Under j < r, the terms i ≥ r are λᵢ(t − aᵢ)⁺ = 0. The cost is the (r−1)-price problem on [0, v] with the original weights, which is v times the unit problem.
* **t ≥ v.** Slots j < r pay the j = r cost plus nonnegative terms, so they are dominated. Under j ≥ r, the terms i ≤ r are λᵢ(aᵢ − t)⁺ = 0. What remains is the tail on [v, 1] with weights λ_{r+i} = 2^(−r)λᵢ, so the cost is (1 − v)·2^(−r) times the unit (n − r) problem.
* The leaf regret is **exactly** the larger of the two sups, not just at most.

Edge cases:

* **t = v.** Slot r costs 0 at t = v, and t = v belongs to the tail side, where its rescaled value is t′ = 0.
* **Ties.** a_{r−1} = v, or tail prices equal to v, sit at the boundary and cost 0 on either side.
* **a_r = 0.** The prefix is identically 0, at cost 0.
* **a_r = 1.** The tail is identically 1, at cost 0. The rescaling divides by zero, but any reads work; my implementation sets v′ = 0.
* **Ties among prices generally.** The argument uses only ≤.

Separation is used in this direction only, as an upper bound, so the exactness is a bonus.

### 2. F010j's R2, composition and base cases. PASS

* **One unread a₁ ∈ [0, a₂] costs ≤ a₂/8.** For t < a₂, slot 0 pays λ₁(t − a₁)⁺ ≤ t/4 and slot 1 pays λ₁(a₁ − t)⁺ ≤ (a₂ − t)/4. The midpoint rule gives a₂/8. This equals a₂·U(1,0), since U(1,0) = 1/(4 + 4) = 1/8.
* **Branch values.** The two branches give max(a₂/8, (1 − a₂)x) ≤ max(c/8, x) and (1 − a₂)y ≤ (1 − c)y. With c = 8y/(1 + 8y), both c/8 and (1 − c)y equal y/(1 + 8y). The threshold tie a₂ = c may go either way.
* **Composition.** After a_r = v is known, the prefix and tail sub-readers act on disjoint coordinates. They are deterministic, and their rescalings (aᵢ/v and (aᵢ − v)/(1 − v)) are fixed once v is read. Interleaving does not matter: run the prefix reads, then the tail reads. The read budget k may depend on v. The composed reader's leaf is the product of the sub-leaves, and by attack point 1 its regret is the maximum of the scaled sub-regrets. The induction composes **explicit** readers (the parity reader), so no infimum-attainment issue arises.
* **Base cases.**
  * A(m,m) = 0: read everything; slot #{aᵢ < t} costs 0.
  * A(m,0) = U(m,0) = 1/(4 + 1/Σ_{k≤m} λ_k): REVIEW_F010_BLOCK's exact envelope, LW/(L+W) with L = 1/4. Recomputed from scratch with X for m ≤ 15, equal in every case.
  * A(m,1) = U(m,1) holds computationally for m ≤ 14. With one read the index is fixed, and separation is exact (attack point 1). So A(m,1) = min_r max_v max(v·U(r−1,0), (1−v)2^(−r)U(m−r,0)) = D(m,1), and the committed D table gives D(m,1) = U(m,1) for m ≤ 14 (control M1, 0 violations). It is **not load-bearing** for Theorems 1 or 2. K = 1 appears only in that control and at n = 2 in Theorem 2.
  * The bases the note uses are the reviewed A ≤ B for K = 2, 3 (REVIEW_F010_K23 attack point 4, every 2 ≤ K < n) and U(1,0) = 1/8.
* **Gap in "attained by the parity reader", closed here.** The note's base case cites the *published* reader at K = 2, 3. At K = 3 the parity reader is a different reader: it rescales the threshold (attack point 6). The K = 4 step composes the K = 3 *parity* sub-reader, so the published reader's reviewed bound does not literally cover the parity reader from K = 3 upward. The fix is one line:
  * At K = 2 the two readers coincide, since c = 8B(n,2) = v₀.
  * The K = 3 parity reader is R1 applied to the K = 2 one, so its regret is ≤ B(n−1,2)/2 = B(n,3). This uses 1/B(n−1,K−1) = ½·1/B(n,K), checked, and J₀ = 2J₋₁ = 0.
  * So the induction can start at K = 2 alone, and the parity reader has regret ≤ F at every K. My search agrees: the parity reader's maximum at (6,3) is exactly 7/464 = B.
  * A(n,K) ≤ F was never in doubt; only the attribution to the parity reader needed this step.

### 3. Induction algebra. PASS (`algebra.out`, sympy plus exact rationals)

* The closed form 3(1 − x)/(26M − e − (20M − e)x) equals 1/(1/B + 8J_{K−3}), symbolically for both parities. Here J_{K−3} = (2^{K−2} − 1)/3 for even K and (2^{K−2} − 2)/3 for odd K. In exact rationals there are 0 mismatches over all 2 ≤ K < n ≤ 60.
* 1/B(n−1,K−1) = ½·1/B(n,K) and 1/B(n−2,K−2) = ¼·1/B(n,K): symbolic, true.
* J identities, with J_{−1} = 0:
  * J_{K−3} = 2J_{K−4} for odd K;
  * J_{K−3} = 4J_{K−5} + 1 for even K (K = 4 uses J_{−1} = 0, giving J₁ = 1);
  * J_k = 2J_{k−1} + [k odd].
  * All checked to K = 59.
* **Quadratic.** 12(1−x)(13M − 16 − (20M − 32)x) − 3(1 − 2x)(26M − 8 − (20M − 8)x) = 3·[(26M − 56) − (60M − 168)x + (40M − 112)x²]. This matches note line 31. Its vertex is at x = 3/4 and its value at x = ½ is 6M.
* **Denominators.** At x = ½ they are 3M and 16M − 4. Both are linear in x and positive at x = 0, so they stay positive on (0, ½].
* The step results are exact, not merely bounds. For all 4 ≤ K < n ≤ 60, R1 gives F exactly at odd K, R2 gives F exactly at even K, and x ≤ F holds. n = K + 1 is covered: the formula gives 0 at x = ½, which is the true A(K−1,K−1).
* F = B at K = 2, 3 and F < B for every 4 ≤ K < n < 40.
* **Defect (readability, not logic).** Line 31 uses x for two different things: "It remains to show x ≤ F(n,K)" is R2's x = F(n−2,K−1)/4, and the next sentence redefines x = 2^(−(n−K)). Rename one of them.

### 4. Run lemma behind OW. PASS

* **Interior run, and runs touching 0 or 1.** Let t lie in the open gap (lo, hi) of a run i+1…i+m. Coordinates ≤ i are ≤ lo < t; coordinates > i+m are ≥ hi > t. Slots below i (or above i+m) pay the slot-i (or slot-(i+m)) cost plus nonnegative terms, so they are dominated. Inside the run, the other coordinates cost 0. What remains is the no-information problem with weights 2^(−i)λ₁…λ_m on [lo, hi], whose value is (hi − lo)·2^(−i)·U(m,0).
* **t outside every open gap.** All coordinates are on known sides, and a consistent prefix slot costs 0. **The note does not say this** (line 34). Add one sentence. It also covers degenerate runs with lo = hi.
* **Empirically exact.** It agrees with X on 3000 random fibres, 0 mismatches.
* **U(m,0) is the no-information value.** REVIEW_F010_BLOCK gives V(n,0) = LW/(L+W) = 1/(4 + 1/W). My X on a single full run reproduces it for m = 1…15.
* **Worst-t fraction.** The author's formula 2^(m−1)/(3·2^(m−1) − 1) is **correct**. It is the crossing of slot 0 and slot 1, at y* = L/(L+W). X finds it exactly for m = 1…15 (1/2, 2/5, 4/11, 8/23, 16/47, …), and the maximum is unique, attained at the j = 1 gap. A grid of k/120 contains 2/5 but not 4/11, which explains the Q2 miss at (7,4).
* **OW(w*) recomputed independently** (`ow_all.jsonl`): exact OW(w*) = F at **all 105 pairs** 2 ≤ K < n ≤ 16, matching `results/F010k/family.jsonl` value for value. Examples:
  * (10,2): 255/8168
  * (10,5): 31/8496
  * (10,9): 1/5456
  * (12,6): 63/34904
  * (13,4): 511/69528
  * (14,7): 127/140464
  * (15,8): 127/281944
  * (16,3): 8191/524240
  * (16,8): 255/565592
  * (16,12): 15/540632
  * (16,15): 1/349520
* **Further checks on those runs.**
  * w* is sorted in [0,1] in all 105 cases. The largest coordinate is 8191/13106 ≈ 0.625, at (16,3).
  * The minimising read set is always {1,…,K}.
  * Scaling w* by 1 ± 1/100 drops OW strictly below F at 55/55 pairs (n ≤ 12).
  * Total time was 66 s. Exact t throughout, so no grid underestimate is possible.

### 5. Theorem 2's world and the telescoping remark. PASS for n ≥ 3; PARTIAL as stated

* **The equaliser.** c_{m+1} − c_{m−1} = 2^(m+2) by definition. With U(1,0)·2^(−(m−1)) = 2^(−m−2) = λ_m/2, every omitted m costs exactly 1/c_{n+1}. X confirms this at every K = n − 1 pair up to n = 16.
* **Closed forms** (exact, all n ≤ 40):
  * c_{n+1} = 5·2^n + 8J_{n−4} = 1/F(n, n−1);
  * 1/c_{n+1} = 3/(8(2^(n+1) − 1)) for odd n and 3/(8(2^(n+1) − 2)) for even n.
* **w* matches.** w* at K = n − 1 is this world, since c_i = 8J_{i−1} (0, 8, 16, 40, 80, 168, …).
* **The telescoping remark is right.** The gaps [w_{m−1}, w_{m+1}] for m ≡ n (mod 2) tile [0, 1] when n is odd, or [w₁, 1] when n is even. So z·Σ 2^(m+2) ≤ 1. That bounds only single-world lower bounds; the matching upper bound comes from Theorem 1.
* **Gap: n = 2 (K = 1).**
  * Theorem 2 says "every n ≥ 2", and the list starts at 1/16 = A(2,1).
  * F is defined only for 2 ≤ K < n, and J_{K−3} = J_{−2} is undefined.
  * Theorem 1 does not cover K = 1, so "with Theorem 1 that gives equality" fails at n = 2.
  * "c_{n+1} = 5·2^n + 8J_{n−4}" also needs J_{−2}.
  * The value is still true: the closed form with e = 16 gives 1/16, and reading a₁ gives U(2,1) = 1/16. The proof does not cover it as written.
* **Strict model.** w* has ties and a₁ = 0. REVIEW_F010_K23 asked the K = 2, 3 note to state the closed chamber and the perturbation step. This note says nothing about it. OW is a minimum of maxima of linear functions of w, so it is continuous, and strictly increasing perturbations lose O(ε). One sentence fixes this.

### 6. Overclaims and scope. PARTIAL (wording corrections required; no mathematical contradiction)

|Text (note line)|Judgement|Fix|
|---|---|---|
|Title: "The optimal adaptive reader for every budget: 1/A = 1/B + 8J_{K−3}" (1)|**Overclaim.** The equality is proved only for K = n − 1 and computed for n ≤ 16. The parenthesis mitigates this, but the title asserts it|"An adaptive reader for every budget: A(n,K) ≤ F(n,K) for all n, with equality for K = n − 1 and for n ≤ 16"|
|"Above that, the optimal regret improves by a constant 8·J_{K−3} in 1/A, independent of n" (17)|**Overclaim.** Proved: 1/A ≥ 1/B + 8J_{K−3}, an improvement of *at least* that much. Equality holds only where the lower bound is known|"improves by at least 8J_{K−3} in 1/A (exactly that for K = n − 1 and n ≤ 16)"|
|"The relative gain F/B = (24 − 18x)/(26 − 20x) + O(2^(−K)) approaches 12/13" (17)|**Wrong word.** F/B is the ratio. The relative gain is 1 − F/B, which tends to 1/13 ≈ 7.7%. The ratio's limit 12/13 is correct (checked: 0.92307692 at (120,40)), as is the O(2^(−K)) form|"The ratio F/B … approaches 12/13: an improvement of at most about 7.7%"|
|"So the published reader is optimal exactly for K ≤ 3" (17)|Correct for K = 2, 3, within scope. The published reader is defined only for 2 ≤ K < n. For K ≥ 4 its regret is exactly B: the ≥ branch at a_K = v₀ gives (1 − v₀)U(n,K) = B, and my search reproduces 1/160 at (5,4). Since B > F ≥ A, it is not optimal at any n > K ≥ 4|"for K = 2, 3 (it is not optimal for any 4 ≤ K < n)"|
|"At K = 2 and 3 this is the published reader" (22)|**Slightly inaccurate at K = 3.** The parity reader compares the rescaled (a₃ − a₁)/(1 − a₁) with v₀. The published reader (F010_RELATIONAL line 32) compares a₃ itself with v₀. Both reach B, but they are different readers when a₁ > 0. At K = 2 they coincide (c = 8B(n,2) = v₀)|"At K = 2 it is the published reader; at K = 3 it differs only by rescaling the threshold"|
|Theorem 1 "attained by the parity reader" (12)|Loose. Proved: the parity reader's regret is ≤ F. It equals F where A = F is known (n ≤ 16, K = n − 1)|"achieved by"|
|Theorem 2 "every n ≥ 2" (13)|Not covered at n = 2 (attack point 5)|"every n ≥ 3; A(2,1) = 1/16 = U(2,1) separately"|
|Conjecture 4 "Only the lower half is open: OW(w*) ≥ F for n > 16" (15)|**Conflation.** The open half is A ≥ F. OW(w*) ≥ F is one sufficient route; another world or a multi-world argument would also do|"Open: A(n,K) ≥ F(n,K) for n > 16, K ≤ n − 2 (OW(w*) = F would suffice)"|
|"It is ≤ the F010j recursion everywhere" (42)|**Overclaim.** The control ran only for 4 ≤ K < n ≤ 10 (dc.jsonl control line; forecast M2 scoring)|"at every 4 ≤ K < n ≤ 10"|
|"The fast run formula agrees with F010i's vertex evaluator on 60 random worlds … largest gap 1.4·10⁻⁵" (42)|Loose: the grid evaluator is only a lower bound, so this is one-sided consistency. Now superseded: exact agreement on 3000 fibres (this review)|Cite this review's exact check|
|"Independent of the run formula … (post hoc, file)" (44)|The post hoc number is valid as a certificate: any finite t set gives a lower bound, so choosing t post hoc cannot inflate it. But **no script is committed** for `checks_q2_posthoc.jsonl` (grep of experiments/ finds none), so the file cannot be replayed|Commit the script, or mark the file "not replayable"|
|"certification", "certifies" (22, 49)|Used as a metaphor ("a small a₂ pins a₁ to within a₂/8"). That is acceptable in a mechanism paragraph, but in a paper define it once or use "bounds", since "certification" has technical meanings|Define or replace|
|Scope (3, 47, 50)|Deterministic readers, slot decoders, worst case and λᵢ = 2^(−i−1) are stated (lines 3, 48, 50). **Missing:** normal form (B) of F010_COMPLETE (line 48 says only "normal form") and the closed-chamber/strict-model sentence that REVIEW_F010_K23 required of the K = 2, 3 note|Add both|
|"12/13", "independent of n"|"Independent of n" is correct for the bound. "12/13" is correct as the limit of the ratio, not of the gain|See above|
|Dates "2026-12-18" (5; FORECAST lines 1, 24)|Git records 2026-12-17 20:10–20:33 −0500, which is 2026-12-18 UTC. Consistent, not an integrity problem|Optionally say UTC|

**Consistency with the reviewed K = 2, 3 theorem.** None of these contradict it:

* F = B exactly at K = 2, 3.
* My parity reader gives exactly B at (5,2) and (6,3). At K = 2 the search maximum, 7/232, is reached at a world with a₂ = v₀; at K = 3 the maximum is 7/464.
* w* at K = 2, 3 gives OW = B. It is a different witness from the K23 note's, with the same value.
* The D table's control M1 reproduces B and U(n,1).

The K23 note's statement "the reviewer's reader is optimal" remains true for K = 2, 3.

---

## Falsification attempts on Theorem 1 (`parity.jsonl`, `ow_attack.jsonl`)

**The parity reader, implemented from the note's text alone.** It is recursive, with threshold c = 8F as an exact rational, rescaling to the current interval, and the published sub-structure at the bottom. For each world I computed its exact leaf regret with evaluator X. The worlds were:

* w*;
* w* with a₂ set to c, c ± 1/1000 and c ± 1/100;
* every sorted world on a grid;
* 3000 random worlds drawn from a pool containing the w* values, c and the 1/336 grid;
* 7 hill-climbs of 300 exact-rational steps.

|pair|grid|max leaf regret found|F|
|---|---|---|---|
|(5,4)|1/21 (65,780 worlds)|1/168 at (0,1,2,5,10)/21|1/168|
|(6,4), (6,5)|1/12 (18,564)|3/440, 1/336|equal|
|(7,4), (7,5), (7,6)|1/8 (6,435)|7/984, 3/880, 1/680|equal|
|(8,4)…(8,7)|1/6 (3,003)|15/2072, 7/1968, 3/1784, 1/1360|equal|
|(9,4), (9,6), (9,8)|1/5 (2,002)|31/4248, 7/3992, 1/2728|equal|
|controls (5,2), (6,3)|—|7/232, 7/464|= B = F|

The maximum never exceeded F in any of the 15 pairs, and every maximum was attained at w* or an equivalent world.

**Controls show the search has power.** Every control exceeds F:

* The published reader reaches exactly **1/160 = B** at (5,4). At (6,4) it reaches 0.007210, above F = 0.006818 (B = 0.007212). At (7,6) it reaches 0.001562, above F = 0.001471 (B = 0.0015625).
* The parity reader with its threshold scaled by 11/10 or 9/10 exceeds F at (5,4) and (6,4), in all 4 cases: for example 1237/189000 > 1/168, and 5/672 > 3/440.

A search can only refute an upper bound; the proof carries it.

**Worlds above F?** A hill-climb on OW itself, with exact X, looked for a world with OW(w) > F. Such a world would contradict Theorem 1.

* Pairs: (6,4), (6,5), (7,4), (7,5), (8,4), (8,6), (9,5), (9,7).
* Starts: w* plus 8–30 random starts per pair, with 300–400 exact-rational steps each; 2,709–12,431 OW evaluations per pair (432 s in all).
* Result: the best value found is exactly F in every pair, and never above.
* The maximiser is **not unique**. At (6,4), (0.0066, 3/55, 0.128, 3/11, 0.685, 0.706) also gives 3/440. At (6,5), the coordinates off the telescoping chain have slack. This is consistent with the P2 miss: w* is one maximiser, not the only one.

---

## Replays of the committed scripts (outputs in scratch; `sec` fields ignored)

All four committed scripts were replayed with the packet's commands, with output redirected into scratch. Every output is **identical** to the committed file once the `sec` fields are stripped:

|script|rows|identical to committed|wall time here|
|---|---|---|---|
|f010k_family|105|yes|2 s|
|f010k_search|24|yes|1.3 s|
|f010k_checks|9|yes (Q1 no mismatch; Q2 including 671/94464 at (7,4); Q3 1/168, 1/168, 1/160, 1/160)|61 s|
|f010k_dc|94|yes (controls: 0 violations; grid never exceeds fast; gap 1.35·10⁻⁵)|111 s|

The packet's time estimates (≈1 min for family and search, ≈4 min for dc) are generous; the committed runs were made under load. `git status` after the replays shows only this file, and no `__pycache__` was written.

From the committed dc.jsonl, all 78 values of D for 2 ≤ K < n ≤ 14 equal F, and the best first read is always r = 1 at odd K and r = 2 at even K. The composed threshold world is exact at 0 of the 21 pairs with 2 ≤ K ≤ n − 2 and n ≤ 9, as disclosed.

**The post hoc Q2 value is reproduced without its missing script.** My exact evaluator gives OW(w*) = 7/984 at (7,4), with no t grid (row (7,4) of `ow_all.jsonl`).

---

## Forecast file and timing. PASS

Commit order (git, −0500) and file birth times (`stat %FB`):

* **F010k forecast.** ebd3331 (20:10:34) precedes the code ffca2e1 (20:13:11). FORECAST.md is append-only across all later commits: `git diff ebd3331 HEAD -- results/F010k/FORECAST.md` shows no deleted lines. M5's "(or found by search)" was in the original text.
* **Smoke runs.** Disclosed in ffca2e1, before the counted run. dc.stderr was born at .813 s, after the commit object ffca2e1 at .776 s, within 20:13:11.
* **F010k-2.** 374969f (forecast P1, P2 and family.py) and the output share the second 20:19:56. Sub-second birth times order them: commit object .381, then family.stderr .433, then family.jsonl .546. **The forecast precedes the output.**
* **F010k-3.** 81a4bf1 (20:24:56) holds the forecasts. 2d63a41 (20:25:17, object born at .309) makes the disclosed threshold fix before running. checks.jsonl was born at .562 in the same second.
* **Post hoc Q2.** checks_q2_posthoc.jsonl was born at 20:30:16, after checks.exit at 20:29:59, and it is labelled post hoc.
* **Misses reported honestly:**
  * M6: miss.
  * P2: miss. The last-to-1 control is equal at 45/45; I reproduce the reason: the read set {1,…,K} never reads the tied tail.
  * Q2: miss as worded, with the post hoc rescue kept separate and not counted as a hit.
  * The Brier scores (.132, .471, .271) recompute correctly.
* **Two small scoring issues:**
  * M4 was seen in a smoke run before the counted run. This is disclosed, but it is still counted in the Brier .132. Report the Brier score without M4 as well (.127 over 5).
  * M5 is scored on "all 20 pairs 2 ≤ K ≤ n − 2", but the registered scope was 4 ≤ K ≤ n − 2, n ≤ 9. Within the registered scope it is 10/10 exact (search.jsonl), so the hit stands. The scoring line should restate the registered scope.

---

## F010j (Claims 1 and 2)

* **Claim 2 is a special case of the separation argument**, attack point 2. PASS. Its numeric table, "beats B at every 4 ≤ K < n ≤ 10, by 2.4–7.1%", matches recursion.jsonl: ratios 0.9286–0.9756. Its examples (3/440, 1/328, 1/680) are right. 1/328 at (6,5) is superseded by F(6,5) = 1/336 through R1.
* **Claim 1: A(5,4) = 1/168.** The upper bound is Claim 2 with x = 0 and y = 1/160. The lower bound is exact: X and V both give 1/168 on (0,1,2,5,10)/21. ESTABLISHED.
* **Stale pointer.** F010_ADAPTIVE_K4.md line 29 still says "A finer world grid (1/21) is in results/F010j/reader_den21.jsonl". That file is **empty**: 0 bytes, committed in f745c34. The general note discloses this (line 45), but the F010j note itself was never corrected.
* **Float, not exact.** F010j line 28 says "gives exactly 1/160 = B". reader_den10.jsonl is a float estimate (0.0062499999999999995). The exact replacement is in checks.jsonl.

---

## Overall verdicts

1. **Theorem 1 (A ≤ F, every 2 ≤ K < n): ESTABLISHED WITH CAVEATS.** The mathematics is correct. The caveats are:
   * the scope sentences (normal form (B), deterministic readers and slot decoders, worst case, λᵢ = 2^(−i−1));
   * the symbol clash;
   * "attained" → "achieved";
   * the K = 3 base case for the *parity* reader, which needs the one-line R1 step above.

   It rests on the reviewed K = 2 reader (equal to the parity reader there), R1, R2 and U(1,0) = 1/8.
2. **Theorem 2 (A(n, n−1) = F(n, n−1)): ESTABLISHED WITH CAVEATS** for every n ≥ 3. **Not established as written at n = 2**, although the value is true by a separate argument. The strict-model sentence is missing.
3. **Computation 3 (A = F for 2 ≤ K < n ≤ 16): ESTABLISHED.** It is reproduced exactly by an independent evaluator using neither the run formula nor U(m,0): 105/105. The upper half is Theorem 1. The missing strict-model sentence (correction 4) is wording only. In the closed chamber, where the note's model lives, the computed values are exact as stated. In the strict model the same values are suprema, because OW is continuous in w. No computed value is affected.
4. **F010j Claim 1 (A(5,4) = 1/168) and Claim 2 (the recursion): ESTABLISHED WITH CAVEATS.** The caveats concern the F010j note's stale pointer to the empty reader_den21.jsonl and "exactly" for a float estimate.
5. **Conjecture 4:** correctly labelled a conjecture. Its wording conflates "A ≥ F" with "OW(w*) ≥ F".

## Required corrections

1. **Title (line 1):** replace "The optimal adaptive reader for every budget" with a statement of what is proved: the upper bound for all n, and equality for K = n − 1 and n ≤ 16.
2. **Line 17:** "improves by a constant 8·J_{K−3} in 1/A" → "by at least 8·J_{K−3} (exactly, where the lower bound is known)". "Relative gain F/B … 12/13" → "the ratio F/B … tends to 12/13; the gain is at most about 1/13".
3. **Theorem 2 (line 13 and the proof, line 36):** restrict to n ≥ 3, or treat n = 2 (K = 1) separately: A(2,1) = U(2,1) = 1/16, with the upper bound from reading a₁. Note that J_{−2} is undefined.
4. **Add the model-scope sentence** to the Statements: normal form (B) of F010_COMPLETE, deterministic readers and slot decoders, worst-case regret, λᵢ = 2^(−i−1), closed chamber. Add the strict-model step: OW is continuous in w, so strictly increasing perturbations of the tied worlds lose O(ε).
5. **Line 31:** rename one of the two x's (R2's x versus 2^(−(n−K))).
6. **Line 34:** add that challenges outside every open run gap, and degenerate runs, cost 0, so OW is exactly the maximum over runs.
7. **Line 15:** state the open half as A(n,K) ≥ F(n,K) (n > 16, K ≤ n − 2), with OW(w*) ≥ F as one sufficient route.
8. **Line 22:** at K = 3 the parity reader rescales the threshold; the published reader does not. Say "coincides at K = 2, differs only in threshold rescaling at K = 3". Line 12: "attained by" → "achieved by".
8a. **Line 29 (induction base):** start the induction at K = 2 only, where the parity and published readers coincide. Obtain K = 3 by R1, since B(n−1,2)/2 = B(n,3) and J₀ = 2J₋₁. Then the bound is carried by the parity reader at every K, not by the published reader at K = 3.
9. **Line 42:** "≤ the F010j recursion everywhere" → "at every 4 ≤ K < n ≤ 10". Replace "agrees with F010i's vertex evaluator" by the one-sided statement, or cite this review's exact agreement.
10. **Commit the script that produced `results/F010k/checks_q2_posthoc.jsonl`**, or mark that file "not replayable". State in the note that a post hoc t set cannot inflate a lower bound.
11. **F010_ADAPTIVE_K4.md:**
    * line 29: mark reader_den21.jsonl as empty (interrupted run) and point to checks.jsonl;
    * line 28: "exactly 1/160" → "1/160 (float estimate; exact in checks.jsonl)";
    * add a pointer to this review.
12. **FORECAST.md scoring:** restate M5's registered scope (4 ≤ K ≤ n − 2, n ≤ 9: 10/10). Report the Brier score with M4 excluded alongside .132.
13. *(Optional for the paper.)* Define "certifies" once, or replace it with "bounds".
