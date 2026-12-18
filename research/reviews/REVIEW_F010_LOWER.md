# F010 addendum: OW(w*) ≥ F(n,K) for every 2 ≤ K < n · Independent adversarial review

**Verdict: established with caveats.** I could not break the proof. The case split is complete: every K-set of read coordinates falls into case 1 or case 2, and the designated run costs at least F. I checked this by hand for general n and K, and by a literal replay of the case rules on every read set at all 105 pairs with 17 ≤ n ≤ 22 (8,257,407 read sets): no set falls outside the split, and every step holds. Facts (i)–(iii) and the bounds in both cases follow for all K from the closed form of J_k, by hand and symbolically (sympy, both parities of K). The script's range K ≤ 40 is corroboration, not the proof, and no general gap remains. I recomputed OW(w*) independently, without the run formula, at all 105 pairs with 17 ≤ n ≤ 22, by full enumeration of read sets with exact rationals. It equals F at 105/105. w* is a valid world for every n and K: it is sorted, starts at 0, and its top coordinate is strictly below 1. With Theorem 1 of the main note (reviewed, established with caveats), A(n,K) = F(n,K) for all 2 ≤ K < n, within the model's scope.

The defects are all outside the proof itself:

* The "What binds" paragraph is **wrong as worded**. Read sets attaining F may leave several isolated unread chain prices, not one. The correct characterisation is below; I proved it by hand and confirmed it at every pair computed.
* "This matches the computed witnesses" has no committed support.
* The explanation of the missed control P2 misses the actual mechanism. The "last tie to 1" arm of P2 could never have succeeded.
* Two small justifications are left to the reader: why "otherwise" forces case 2's block form, and the domain k ≥ −1 of facts (i) and (ii).
* The scope sentence omits the slot decoders, the normal form (B), and the closed-chamber/strict-model remark. w*, with a₁ = 0 and n − K tied coordinates, needs the last one.

Reviewed by a fresh agent with no shared context; not formally verified. Repository state reviewed: HEAD 366fb23; the files under review are unchanged since 0e4a0cd and d0039f6. Read: `PACKET_F010_LOWER.md`, `F010_ADAPTIVE_LOWER.md`, `F010_ADAPTIVE_GENERAL.md`, `REVIEW_F010_GENERAL.md`, `F010_ADAPTIVE_K23.md`, the relevant parts of `REVIEW_F010_K23.md`, `experiments/f010k_lower_check.py`, `experiments/f010k_family.py`, `experiments/f010_adaptive.py` (the U and lam definitions only), and `results/F010k/{FORECAST.md, family.jsonl, search.jsonl}`.

Scratch (temporary, not evidence): `/var/folders/_p/fbqbbk0x7sbf8l4wjwzrz4d80000gn/T/tmp.JEpCbW19dq/`. It holds:

* `ev.py`: my evaluators. It imports nothing from the repo.
* `validate.py`, `algebra.py`, `ow.py`, `negctl.py`, `edge.py` and their outputs: `validate.out`, `algebra.out`, `ow17_22.jsonl`, `ctrl.jsonl`, `t.jsonl`, `negctl.jsonl`, `edge.out`, `binds_examples.out`.
* `replay_lower_check.out`: the replay of the repo script.
* `PREDICTIONS.txt`: written before any OW run.

---

## Independent machinery

**Evaluator `cross` (exact; no run formula, no U(m,0) formula).** Fix a read set S. Each unread coordinate i lies in [lb_i, ub_i], whose ends are the nearest read values on either side, or 0 and 1 at the ends.

* For slot j and challenge t, sortedness means at most one of the two cost sums is positive. Hence sup over the fibre = max(L_j(t), R_j(t)), with L_j = Σ_{i≤j} λᵢ(ub_i − t)⁺ and R_j = Σ_{i>j} λᵢ(t − lb_i)⁺. Both are attained, at the all-upper and the all-lower world, and both of those worlds lie in the fibre.
* L_j increases in j and R_j decreases in j. Hence min_j max(L_j, R_j) = max_{j≥1} min(L_j, R_{j−1}). I proved this here: take j* as the first j with L_j ≥ R_j and compare both sides with min(L_{j*}, R_{j*−1}).
* L_j is nonincreasing in t and R_{j−1} is nondecreasing, so sup_t min(L_j, R_{j−1}) is their value at the crossing. All breakpoints are fibre-bound values, so the crossing is solved exactly on one linear piece.
* `cross_int` is the same computation with values scaled to integers by a common denominator and weights scaled to 2^(n−i), for speed.
* **Independence statement.** This is fresh code, but it uses the same crossing reduction as evaluator X of REVIEW_F010_GENERAL. The previous reviewer's code was not used; its scratch directory was not opened.

**Evaluator `brute` (validation only).** It takes the vertices of the fibre's order polytope; the cost is convex in a, so the supremum over the fibre is at a vertex. It takes the exact sup over t over all pairwise crossings of the linear (vertex, slot) pieces between breakpoints. It uses neither the max(L, R) lemma nor the crossing lemma.

**Validation** (`validate.out`):

* `brute` = `cross` exactly on 500 random fibres (n ≤ 6, grids 1/4, 1/6 and 1/12, ties and zeros, |S| from 0 to n): 0 mismatches.
* `cross_int` = `cross` on those fibres and on 300 random fibres with 7 ≤ n ≤ 22: 0 mismatches.
* **Negative control:** pairing L_j with R_j instead of R_{j−1} disagrees with `brute` on 367/500 fibres.
* Known values reproduced:
  * OW((0,1,2,5,10)/21, K = 4) = 1/168. Moving a₂ to 1/20 gives 79/13440 < 1/168.
  * The no-information values for m = 1..7 come out as 1/8, 3/20, 7/44, 15/92, 31/188, 63/380 and 127/764, and `brute` agrees for m ≤ 4. These equal (2^m − 1)/(2(3·2^m − 2)).

**Predictions** (`PREDICTIONS.txt`, written before any OW run):

|Prediction|p|Result|
|---|---|---|
|P1: OW(w*) = F at every pair tested|.97|**Hit**: 105/105 pairs with 17 ≤ n ≤ 22, plus 8 control pairs with n ≤ 16|
|P2: no read set escapes the case split|.95|**Hit**: 0 flag failures over 8,257,407 sets|
|P3: read sets with regret exactly F are those with no two adjacent unread coordinates in 1..K+1, count Σ_u C(K+2−u,u)·C(n−K−1,u−1)|.85|**Hit** at all 113 pairs computed|
|P4: controls with n ≤ 16 reproduce `family.jsonl`|.98|**Hit**: 8/8|

---

## Attack points

### 1. The case split. PASS

Fix a K-set S. The chain 1..K+1 has K+1 coordinates, so u ≥ 1 of them are unread. Of the K reads, K+1−u fall in the chain and **u − 1 in the tail**; this is correct. It needs |S| = K. A reader that reads fewer than K distinct coordinates is covered, because enlarging S shrinks the fibre and the fibre regret is monotone under inclusion. Since u − 1 ≤ n − K − 1, we have **u ≤ min(K+1, n−K)**.

**Completeness of "otherwise" (not argued in the addendum; true).**

* Suppose an unread chain coordinate c ≤ K lies in a maximal unread run that ends at e ≤ K. Then e + 1 ≤ K + 1 ≤ n is read, and that run is a case-1 run.
* So if case 1 fails, every unread chain coordinate lies in the maximal run that contains K+1.
* Hence the unread chain coordinates are exactly the block K+2−u..K+1, coordinate K+1 is unread, and the chain coordinates before the block are read. If K+1 were read, any unread chain coordinate would give case 1.

**Each branch, line by line:**

* **Case 1.** The run i+1..i+m lies inside the chain, with i read or i = 0. It has lo = sJ_{i−1} (J_{−1} = 0 also covers i = 0, where lo = 0) and hi = sJ_{i+m}, since i+m ≤ K. Correct.
* **Case 2, u = 1.** There are no tail reads. The run is K+1..n with i = K, lo = sJ_{K−1} and hi = 1 (the boundary), so m = n−K. Correct, including n = K+1, where the run is {n} with x = ½.
* **Case 2, u ≥ 2.** There is at least one tail read. The run starts at K+2−u, so i = K+1−u ≥ 0, and it ends before the first tail read r ≥ K+2. That gives hi = w*_r = sJ_K (**not** 1) and m = r−1−i ≥ u. Correct.

**The packet's edge cases:**

* **n = K+1 with u = K+1** cannot occur, because u ≤ n − K = 1. When n = K+1 every S has u = 1.
* **u = K+1 (no chain reads)** needs n ≥ 2K+1. It gives i = 0 and lo = 0, the u ≥ 3 bound with J_{−1} = 0. For K = 2 it is u = 3 ≥ 3. It is exercised: 4,368 sets at (22,5), 70 at (13,4), and 1 at (17,8) and at (9,4), where n = 2K+1 (`edge.out`).
* **A block starting at coordinate 1** (i = 0) occurs in case 1 at all 6 pairs tallied and in case 2 at the four pairs with n ≥ 2K+1 (`edge.out`).
* **Runs whose right end is 1.**
  * The only designated run ending at 1 is case 2 with u = 1.
  * The other runs ending at 1 lie after the last read tail coordinate, or after K+1 when K+1 is read and the tail is unread. They are never designated, and they cost strictly less than F (attack point 4).

**Attempt to construct a missed read set.** I replayed the addendum's rules literally on every read set at all 105 pairs with 17 ≤ n ≤ 22 (`ow.py`, `case_split`). For each set I checked:

* u ≥ 1, and tail reads = u − 1;
* in case 1, that the right neighbour is read, and that the cost equals F iff m = 1;
* in case 2, the block form; for u = 1, no tail reads, that the run is present and that its cost equals F;
* for u ≥ 2, that a tail read exists, that the designated run (i, m) is actually a maximal run, that m ≥ u, and that the cost is strictly above F.

The result was 0 failures in 8,257,407 sets. The designated run's cost (run formula) was ≥ F at every set and never exceeded my evaluator's regret for that set. **Negative control:** on worlds perturbed from w* (scaled by 1 ± 1/100, or with a₃ lowered by 10%), the same replay reports designated costs below F (`negctl.jsonl`, for example 3,003 sets at (17,8) with a₃ lowered). So the replay can fail. Tallies are at the end of `ow17_22.jsonl`.

### 2. Facts (i)–(iii) and the case bounds in general. PASS (general proof; the script's range is corroboration)

*Closed form.* J_k = ⌊2^(k+1)/3⌋ = (2^(k+1) − r_k)/3, with r_k = 1 for k odd and r_k = 2 for k even, because 2^(k+1) mod 3 alternates 2, 1. **This also holds at k = −1** (odd: (1 − 1)/3 = 0 = J_{−1}). The addendum does not say so, but the proof uses it whenever i = 0. Checked against the floor for −1 ≤ k ≤ 200.

* **(i)** J_k − J_{k−2} = (2^(k+1) − 2^(k−1))/3 = 2^(k−1), since k and k − 2 have the same parity and r cancels. This holds for every k ≥ 1, including k = 1, which uses J_{−1}. The proof uses k = i+1 ≥ 1 (case 1, m = 1), k = K−1 ≥ 1 (fact iii; needs K ≥ 2) and k = K (case 2, u = 2).
* **(ii)** J_a − J_b = (2^(a+1) − 2^(b+1) − r_a + r_b)/3 with −r_a + r_b ≥ −1, for all a, b ≥ −1.
* **(iii)** sympy, both parities of K, symbolic in M = 2^K and x (`algebra.out`). It confirms:
  * U(m,0) = 1/(4 + 1/W_m) = (1 − x)/(2(3 − 2x));
  * 1/U = (6 − 4x)/(1 − x);
  * 1/F = 1/B + 8J_{K−3};
  * 1/s = J_{K−1} + (M/8)/U, identically;
  * the case 2, u = 1 cost over s is exactly 1/8.
  The addendum's two-line derivation is correct.
* **Case 1, m ≥ 2.** (J_{i+m} − J_{i−1})/2^i ≥ (2^(m+1) − 1 − 2^(−i))/3 ≥ (2^(m+1) − 2)/3 ≥ 2. Then U(m,0) ≥ U(2,0) = 3/20, because U increases in m: d/dx[(1 − x)/(3 − 2x)] = −1/(3 − 2x)² < 0. So the cost over s is ≥ 3/10 > 1/8 for all i ≥ 0 and m ≥ 2. The bound 2 is attained at i = 0, m = 2.
* **Case 2, u = 2.** (J_K − J_{K−2})/2^(K−1) = 1 by (i). The cost over s is U(m,0) ≥ 3/20.
* **Case 2, u ≥ 3.** (J_K − J_{K−u})/2^(K+1−u) ≥ (2^u − 1 − 2^(−i))/3 ≥ (2^u − 2)/3 ≥ 2. The cost over s is ≥ 2·U(3,0) > 1/8.

There is no general gap. The intermediate inequalities with 2^(−i) ≤ 1 are skipped in the addendum and should be written out.

**Replay of the repo script** (`replay_lower_check.out`): cases {a: 11479, b: 20475, c: 1131}, all failure counts 0. This matches the addendum. The counts agree with the loop bounds: Σ_{K=2}^{40} K(K+1)/2 = 11,479; 25·Σ_{K=2}^{40} K = 20,475; 39·29 = 1,131. **Label defect:** the script's `sorted` counter tests only s·J_K ≤ 1, not sortedness. Sortedness is trivial (J is nondecreasing), but the label overstates what is checked.

### 3. Independent OW(w*) for 17 ≤ n ≤ 22. PASS

Method: `cross_int` on every one of the C(n,K) read sets, exact integers, at **all 105 pairs** 2 ≤ K < n with 17 ≤ n ≤ 22. That is 8,257,407 read sets in 205 s. The repo's code and run formula are not used for these values.

* **OW(w*) = F exactly at 105/105 pairs.** No read set has regret below F.
* Examples (OW = F):

|(n,K)|OW = F|
|---|---|
|(17,2)|32767/1048552|
|(17,9)|255/1131184|
|(18,9)|511/2265776|
|(19,10)|511/4535640|
|(20,10)|1023/9078104|
|(21,11)|1023/18156208|
|(22,3)|524287/33554384|
|(22,11)|2047/36326064 (705,432 read sets)|
|(22,21)|1/22369616|

* **Positive controls (n ≤ 16):** the same code reproduces `family.jsonl` exactly at (7,4), (10,5), (12,6), (13,4), (14,7), (16,3), (16,8) and (16,15).
* **Negative controls at n ≥ 17** (`negctl.jsonl`), at (17,8), (20,5), (22,3), (22,21), (19,10) and (21,16):
  * scaling w* by 101/100 gives OW/F between 0.9956 and 0.9967;
  * scaling by 99/100 gives exactly 0.99;
  * lowering a₃ by 10% gives 0.9.
  All are below F. The evaluator therefore detects worlds that fall short.

### 4. Validity of w*, and "what binds". PASS for validity; FAIL for the "What binds" wording

**Validity.**

* w* is nondecreasing because J is, and w*₁ = sJ₀ = 0.
* The top coordinate satisfies s·J_K < 1 for every 2 ≤ K < n. (1/s − J_K)(1 − x) is linear in x and equals 5M/12 ± 1/3 at x = 0 and M/3 ± 1/6 at x = ½, which is positive for M ≥ 4 (`algebra.out`). This is the addendum's argument made explicit.
* At n ≤ 22 the largest top coordinate is 0.6249997, at K = 3. As n grows it tends to 5/8 at K = 3, and to 8/13 as K and n grow.

**What binds: the addendum's statement is wrong as worded.** It says equality comes from "exactly two kinds of read sets: those leaving one isolated unread chain price, and the one that reads a₁..a_K". The correct statement has two parts.

* **Runs.** A run costs exactly F only in two situations:
  * (a) an unread chain coordinate c ≤ K whose neighbours c − 1 (or the boundary) and c + 1 are read;
  * (b) the run K+1..n when S = {1..K}.
* **Read sets.** S has regret exactly F **iff no two adjacent coordinates of 1..K+1 are unread**. There are Σ_{u≥1} C(K+2−u, u)·C(n−K−1, u−1) such sets.

*Hand proof (reviewer).*

* (⇒) Two adjacent unread chain coordinates lie in one run. Either it ends inside the chain with a read right neighbour (case 1 with m ≥ 2, cost > F), or it contains K and K+1. In the second case it is a block of length ≥ 2 ending at K+1, and a tail read exists because u ≥ 2, so the case 2 bound for u ≥ 2 applies (cost > F).
* (⇐) Every chain-interior run is a singleton, costing exactly F. Every other run costs at most F:
  * If K+1 is unread with K read and a tail read exists, its run costs s·(J_K − J_{K−1})2^(−K)·U(m,0) ≤ s·(5/12)(1/6) < F.
  * If K+1 is unread with K read and no tail read exists, then S = {1..K}, and the cost is exactly F.
  * A tail run has lo = sJ_K. It costs 0 if hi = sJ_K, and if hi = 1 with i ≥ K+1 its cost is s·(1/s − J_K)2^(−i)U(n−i, 0), which is strictly below s·(1/s − J_{K−1})2^(−K)U(n−K, 0) = F.
  Some run attains F: an isolated unread c ≤ K, or S = {1..K}.

*Computed.* The predicted count matched the computed number of binding sets at all 113 pairs, from 16 at (16,15) up to 47,846 at (22,13). Concrete counterexamples to "one isolated unread chain price" (`binds_examples.out`):

* At (7,4), S = {2,4,5,6} leaves 1 and 3 unread and has regret exactly F = 7/984. So does {2,4,6,7}, which leaves 1, 3 and 5 unread.
* At (20,10), S = {2,4,…,12,13,…,16} leaves six isolated chain prices and has regret exactly F.
* Conversely, {2,5,6,7} at (7,4) leaves the isolated price 1 unread, together with the adjacent pair 3, 4. Its regret is 27/10·F.

**"This matches the computed witnesses."** No committed file records binding read sets. `search.jsonl` and `family.jsonl` store worlds and values only. The previous review reported {1..K} as the minimiser, which is one binding set among many (my enumeration finds the first binding set lexicographically, and that is {1..K}). The sentence should be dropped or given a source.

**P2 explanation: correct but not the mechanism.** "The tied tail values never enter a binding run" is true. The real reason the "last tie to 1" arm of P2 missed is **monotonicity**:

* Raising a_n changes only the hi of the run ending at n − 1, when n is read. No run has lo = a_n, and when n is unread its run already has hi = 1.
* So every fibre regret is nondecreasing in a_n, and OW cannot fall. With OW ≤ A ≤ F, it stays exactly F.

That arm of P2 ("lowers OW below F") could not have succeeded for any world, so it was not a valid negative control. My negative-control run confirms OW = F after the move at all 6 pairs tested with n ≥ 17. The miss stays scored as a miss; the record should say why it was predetermined.

### 5. Overclaims, scope and consistency. PARTIAL (wording and scope; no mathematical contradiction)

|Text|Judgement|Fix|
|---|---|---|
|"Equality comes from exactly two kinds of read sets: those leaving one isolated unread chain price, and the one that reads a₁..a_K …"|**Wrong as worded** (attack point 4)|Replace with the run-level and set-level characterisation above|
|"This matches the computed witnesses"|Unsupported: no committed record of binding sets|Drop, or cite a committed computation|
|"It also explains the missed control P2: …"|Incomplete|Add the monotonicity reason; note that the arm could not succeed|
|"Otherwise the unread chain coordinates form one block …"|True, but not argued|Add the one-line argument (attack point 1) and u ≤ min(K+1, n−K)|
|Facts (i), (ii)|True, but the domain is not stated|"(i) for k ≥ 1 and (ii) for a, b ≥ −1, from the closed form, which holds at k = −1"; write the 2^(−i) ≤ 1 steps|
|"Scope: deterministic readers, worst-case regret, λᵢ = 2^(−i−1)"|**Incomplete**, compared with the corrected main note|Add slot decoders, the normal form (B) of F010_COMPLETE and the closed chamber. w* has a₁ = 0 and n − K tied coordinates, so restate the strict-model remark: OW is continuous in w, so strictly increasing perturbations lose O(ε). Alternatively, cite the main note's scope sentence verbatim|
|"With Theorem 1 of the main note, A(n,K) = F(n,K)"|Correct within scope. It inherits Theorem 1's "established with caveats" and REVIEW_F010_BLOCK's value of U(m,0) (the run formula's lower half)|Say so in the status line. Optionally state the theorem as OW(w*) = F, since OW ≤ A ≤ F|
|One-world lemma "reads some K-set S"|Readers reading fewer than K distinct coordinates are covered by fibre monotonicity; unstated|One sentence|
|Script `sorted` counter|Tests only s·J_K ≤ 1|Relabel in a new commit, or note it in the addendum; do not rewrite committed output|

**Consistency with the main note** (corrected 2026-12-18): no contradiction. Once this review is accepted, these parts of the main note become stale and must be updated, with the replaced wording kept verbatim:

* the title ("equality for all n in an addendum, not yet reviewed");
* Conjecture 4, which becomes a theorem;
* "the open half is A(n,K) ≥ F(n,K) for n > 16";
* "improves by at least 8·J_{K−3} … exactly that much wherever the lower bound is known", which becomes "exactly 8·J_{K−3}";
* the "What it means" bullet "up to the open lower half of Conjecture 4 beyond n = 16".

Computation 3 becomes a check rather than the source of equality for n ≤ 16. The scope, which is deterministic readers, worst-case regret, λᵢ = 2^(−i−1) and normal form (B), is unchanged. Randomised readers, average case and other weights remain open.

---

## Overall verdict: ESTABLISHED WITH CAVEATS

The theorem "OW(w*) ≥ F(n,K) for every 2 ≤ K < n" is proved by the addendum's case split, which is complete and correct for general n and K. With the main note's Theorem 1, it gives A(n,K) = F(n,K) for all 2 ≤ K < n within F010's model. The proof was checked by hand and symbolically, by an exhaustive literal replay at 17 ≤ n ≤ 22, and by an independent exact recomputation of OW(w*) = F at all 105 pairs with 17 ≤ n ≤ 22. The caveats concern a false side remark, missing one-line justifications and scope; none touches the proof's logic.

## Required corrections

1. **Replace the "What binds" paragraph.** A run costs exactly F only if it is (a) an unread chain coordinate c ≤ K with c + 1 read, or (b) the run K+1..n when S = {1..K}. A read set attains F iff no two adjacent coordinates of 1..K+1 are unread; there are Σ_u C(K+2−u,u)·C(n−K−1,u−1) such sets. Proved in this review (attack point 4) and computed at 113 pairs with n ≤ 22. Keep the withdrawn wording verbatim.
2. Drop "This matches the computed witnesses", or cite a committed computation of the binding read sets.
3. **Justify case 2's block form in one line.** An unread chain coordinate whose run ends at e ≤ K gives case 1, because e + 1 ≤ K + 1 is read. State u ≤ min(K+1, n−K): n = K+1 forces u = 1, and u = K+1 needs n ≥ 2K+1.
4. State the domains: (i) for k ≥ 1 and (ii) for a, b ≥ −1, via the closed form J_k = (2^(k+1) − r_k)/3, which is valid at k = −1. Write out the steps (J_{i+m} − J_{i−1})/2^i ≥ (2^(m+1) − 1 − 2^(−i))/3 ≥ (2^(m+1) − 2)/3 and the analogous (2^u − 2)/3 step.
5. **Complete the scope sentence.** Add slot decoders, the normal form (B) of F010_COMPLETE and the closed chamber (w* has a₁ = 0 and n − K ties), with the strict-model continuity remark, or cite the main note's scope sentence. Add that readers reading fewer than K distinct coordinates are covered by fibre monotonicity.
6. **Rewrite the P2 explanation.** Raising a_n only raises the hi of the run ending at n − 1, so OW is nondecreasing under that move, and OW ≤ A ≤ F. The "last tie to 1" arm of P2 could not have succeeded and was not a valid negative control. Annotate the F010k scoring record accordingly, without rescoring.
7. The status line should say that A = F inherits Theorem 1's "established with caveats" and REVIEW_F010_BLOCK's U(m,0).
8. Relabel the script's `sorted` counter as a top ≤ 1 check, in a new commit or a note.
9. **On acceptance, propagate to F010_ADAPTIVE_GENERAL:** the title, Conjecture 4 (it becomes a theorem), "the open half …", "at least … exactly that much wherever the lower bound is known", the "What it means" bullet, and the role of Computation 3. Keep the replaced wording verbatim. Update the project index and handoff.
