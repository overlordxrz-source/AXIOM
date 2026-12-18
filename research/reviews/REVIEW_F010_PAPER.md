# Independent review: F010 manuscript `research/papers/F010/adaptive_reading.tex`

Reviewer: a fresh agent with no shared context. Date: 2026-12-17. Branch `axiom/ax22-ax23-f010`, HEAD `e73981b`.
Inputs: `research/reviews/PACKET_F010_PAPER.md` and the manuscript. I did not read the earlier notes or reviews; the
manuscript is judged on its own. No existing file was modified. Scratch files are in `scratch/review_f010_paper/`.

## Summary verdict

**Established with caveats (listed below).** I read every proof line by line, including all the boundary cases the
packet names. I found **no mathematical gap** in Lemmas 3.1–3.4, Lemmas 4.1–4.2, Proposition 4.4, Lemma 4.5,
Theorem 4.6, Lemma 5.1, Theorem 5.2, Corollary 2.6 or Proposition 2.7. My own evaluator of Definition 2.2 does not
use the run formula or any repo code. It reproduces OW_K(w*) = F exactly at 12 pairs, including (5,4) = 1/168 and
(6,4) = 3/440. It also agrees with the run formula on 1500 random cases. A numerical search over the parity reader
found a largest leaf regret of exactly F at (5,4) and (6,4), and no leaf above F.

The caveats concern wording, not the theorem:
- The abstract misdescribes the reader whose value is B ("reads the cheapest prices first"). Read literally, that
  claim is false.
- Some citations are used for specific claims that the authors say they have not read.
- Remark 5.3 says "the proof shows" more than the proof shows.
- Formula (eq:Fclosed) is stated without its one-line derivation.
- Remark 2.8(iii) is under-argued.
- Compilation was not run (no TeX distribution with packages is available offline). A static check is clean.

---

## 1. Dependency table replay

Command run: `cd /Users/overlord/Projects/AXIOM && .venv/bin/python experiments/f010_paper_check.py > scratch/review_f010_paper/check.stdout`
Result: exit status 0, 0.53 s wall time. The output is byte-identical to the committed `results/F010_paper/check.stdout` (`diff` empty).
Exact stdout:
```
even-step numerator / Q = 3/2 ; denominator = (10*M*x - 13*M - 4*x + 4)*(20*M*x - 13*M - 32*x + 16)
K=2 base: B(n,2) - U(n-3)/8 = (2*x**2 - 3*x + 2)/(16*(3*x - 4)*(4*x - 3))
largest B/F for n<=40: 1191134014123/1099508482048
negative control fails as it should: wrong gain 8J_{K-2}
negative control fails as it should: w* scaled by 99/100
negative control fails as it should: w* scaled by 101/100
negative control fails as it should: threshold c * 1.1
checks run: 10790; failures: 0
```

| step | where | verdict | evidence |
|---|---|---|---|
| 1 | Lemma 3.2 (U(m), open-interval sup) | **PASS** | Script: U(cover) equals the closed form and equals 1/(4+1/W) for m ≤ 40, inside "checks run: 10790; failures: 0". My direct evaluator, which does not use the covering formula, gives U(1)=1/8, U(2)=3/20, U(3)=7/44 (`ow_check.stdout`), matching (2^m−1)/(2(3·2^m−2)). The proof is checked by hand in attack point 2. |
| 2 | Lemma 3.3 (run formula) | **PASS** (upgraded from "used, not tested") | My own direct evaluator of Def. 2.2 (no product structure, no run formula) against my own run-formula implementation: "run formula vs direct: 1500 random (n<=6, ties allowed) cases, mismatches=0; negative control (U(m+1)) mismatches=1064 (should be >0)" (`runformula_vs_direct.stdout`). All 12 OW(w*) pairs below also agree. The proof is checked by hand in attack point 1. |
| 3 | Lemmas 4.1–4.2, Def 4.3, Prop 4.4 | **PASS** | The script's "g = F (n,K)" holds for all 2 ≤ K < n ≤ 40 (no FAIL line). I wrote my own simulation of P_{n,K} from Def 4.3 and the composition rule, and evaluated leaves with my direct evaluator. At (5,4), grid 1/21 plus 3004 extra points: "max leaf regret=1/168 at ['0','1/21','1/21','5/21','5/21'], F=1/168, ... #leaf>F: 0". At (6,4), grid 1/11 plus 3004 extra points: "max leaf regret=3/440 at ['0','3/55','6/55','3/11','6/11','6/11'], F=3/440, ... #leaf>F: 0" (`parity_check.stdout`). This is a numerical search, so it only gives a lower bound on reg(P); the upper bound itself rests on the proof, which I checked. |
| 4 | Lemma 4.5, Thm 4.6 | **PASS**, with a caveat on the script | The check "sym even step quadratic" accepts any constant ratio, including a negative one, so on its own it does not prove the sign. I verified the sign by hand: 4(1−x)D₂ − (1−2x)D₁ = (26M−56) − (60M−168)x + (40M−112)x² = Q exactly. The printed denominator equals D₁D₂/2, since (10Mx−13M−4x+4) = −D₁/2 and (20Mx−13M−32x+16) = −D₂. So 4F−F′ = 3Q/(D₁D₂) as stated. Q has its vertex at 3/4 and Q(½) = 6M, and D₁, D₂ > 0 on (0,½]. I also hand-checked (a), (b) (including J₋₁ at K=4), and (d): (1−2x)(4−3x) ≤ (1−x)(6−8x) ⇔ 2−3x+2x² ≥ 0, discriminant −7. |
| 5 | Lemma 5.1, Thm 5.2 | **PASS** | Script: "OW(w*) = F" for n ≤ 13 (no FAIL line). My independent direct evaluation (exact rationals) gives OW_direct(w*) = F with equal=True at (3,2), (4,2), (4,3), (5,2), (5,3), (5,4), (6,2), (6,3), (6,4), (6,5), (7,4), (7,5). Negative control: 0.99·w* gives OW < F at every pair (`ow_check.stdout`). The case split is checked in attack point 4. |
| 6 | Section 6 | **PASS** | "largest B/F for n<=40: 1191134014123/1099508482048" ≈ 1.08333317 < 13/12 (gap 1.6e−7, checked exactly). By hand: Cor 2.6 with K=n−1, x=½ gives F = 3/(32M−e) = 3/(8(2^{n+1}−e/8)), so 1/40, 1/80, 1/168, 1/336, 1/680 are correct. The proof of Prop 2.7 is checked in attack point 5. |

## 2. Independent recomputation (task item 3)

**Method** (`scratch/review_f010_paper/direct_eval.py`, exact `Fraction`). The evaluator computes the leaf regret
straight from Definition 2.2: the sup over t in [0,1] of the min over slots j of the sup over the fibre.

- **Inner sup.** For fixed j and t, c_{a'}(j,t) is a sum of λ_i·(affine)⁺ terms, so it is convex in a′. The fibre
  {a′ ∈ Δ_n : a′_S = a_S} is a compact polytope, so the sup is attained at a vertex.
  - At a vertex, n−|S| independent constraints are tight. Each tight constraint ties a free coordinate to a
    neighbour, to 0 or 1, or to a read value. So every free coordinate of a vertex lies in V = {0,1} ∪ {a_s : s∈S}.
  - The evaluator enumerates **all** sorted assignments of free coordinates from V that agree with the read values.
    This finite set lies in the fibre and contains every vertex, so its maximum equals the fibre sup.
  - No product structure and no run formula is used.
- **Outer sup.** Between consecutive elements p < q of V, every candidate point has fixed signs, so each c_pt(j,·)
  is affine in t. Then G_j = max_pt c_pt(j,·) is convex and piecewise affine there, and H = min_j G_j reaches its
  maximum on [p,q] at p, at q, or at a crossing of two affine pieces.
  - H is evaluated exactly, by the defining formula, at p, q and every pairwise intersection that falls in (p,q).
  - Since 0, 1 ∈ V, these intervals cover [0,1].
- **Controls.**
  - Positive: U(1)=1/8, U(2)=3/20, U(3)=7/44. All coordinates read gives 0. a₁ unread with a₂=1/3 gives 1/24 = a₂/8.
  - Negative: the run formula with U(m+1) disagrees in 1064 of 1500 cases, and w* scaled by 0.99 drops below F.

**Results.**
- **(5,4):** w* = (0, 1/21, 2/21, 5/21, 10/21). All 5 four-element sets S give leaf regret exactly 1/168, so
  min_S = 1/168 = F.
- **(6,4):** w* = (0, 3/55, 6/55, 3/11, 6/11, 6/11). The 15 sets give leaf/F ∈ {1 (11 sets), 6/5, 27/10, 3, 12/5}, so
  min_S = 3/440 = F. Exactly 11 sets bind.
- **Binding-set counts.** My direct counts (4, 5, 7, 11, 6, 10, 16, 18 at (4,2), (5,2), (5,3), (6,4), (6,2), (6,3),
  (7,5), (7,4)) all match Σ_u C(K+2−u,u)·C(n−K−1,u−1).

**Parity reader** (`parity_check.py`, my own implementation, using the direct evaluator above).
- The thresholds come out as c = 1/21 at (5,4) and c = 3/55 at (6,4). Note that w*₂ equals c exactly, so w* sits on
  the branch boundary.
- The largest leaf regret found equals F, and no leaf exceeds F.
- Probes with a₂ = c − ε for ε = 10⁻³, 10⁻⁶, 10⁻⁹ give leaf regrets rising toward F from below
  (0.0058274 → 0.0059523808 at (5,4)). This matches the v/8 branch, whose sup approaches F but is never attained.

**Naive reader.** Reading a₁,…,a_K is worse than B:
- 1/32 > F(3,2) = 1/40
- 3/80 > 3/104 at (4,2)
- 1/128 > B = 1/160 at (5,4)
- 3/320 > B = 3/416 at (6,4)

(`naive_k2.stdout`, `runformula_vs_direct.stdout`). This bears on required correction 1.

## 3. Attack points

**1. Lemma 3.3: PASS.**
- **Product structure.** The fibre is defined by a′_S = a_S and the chain of inequalities. Every inequality that
  involves a run coordinate and a coordinate outside the run follows, by transitivity, from lo ≤ b₁ and b_m ≤ hi.
  The boxes are nonempty because a is in the fibre, and hi ≥ lo because a is sorted.
- **Case A.** L is a prefix. If k ∉ L is read, then a_k > t. If k ∉ L lies in a run, then hi ≤ t would put k in L,
  so hi > t; since t ∉ (lo,hi), this forces t ≤ lo. This covers t equal to a read value or a run end, and it covers
  degenerate runs: if lo = hi > t, then t ≤ lo. So slot |L| has cost 0.
- **Case B.**
  - Slots j < i are dominated by j′ = 0, and slots j > i+m by j′ = m. Their extra terms are nonnegative: indeed
    they are positive, since t − a′_k > 0 for k ≤ i and a′_k − t > 0 for k > i+m.
  - For i ≤ j ≤ i+m, the sup depends only on the run block, by the product structure.
  - Scaling with μ = 2^{−i} and h−ℓ = hi−lo > 0 maps (lo,hi) onto (0,1), which is why Lemma 3.2 must give the sup
    over the open interval. It does.
- **Disjointness.** The open intervals of different runs are disjoint because hi of one run ≤ lo of the next.
- **Edge cases.** S = [n] gives 0. S = ∅ gives U(n). Independent numerical confirmation is in row 2.

**2. Lemma 3.2, Steps 2–3: PASS.**
- **Step 1.** Correct, and the bound is attained by the all-ones and all-zeros inputs.
- **Step 2.**
  - C_j = [1−D/P_j, D/T_j] ∩ [0,1]. Both endpoints are nondecreasing in j for D ≥ 0.
  - Sufficiency: with j* the largest j such that 1−D/P_j ≤ t, t lies in C_{j*} (or in C_m).
  - Necessity: if bridge j fails, G = (D/T_j, 1−D/P_{j+1}) is open and nonempty. Since D/T_j ≥ 0 and
    1−D/P_{j+1} ≤ 1, G lies inside (0,1). Monotonicity excludes every slot on G.
  - For D < 0 the claim is trivial.
- **Step 3.** Bridge j holds ⇔ D ≥ (1/T_j + 1/P_{j+1})⁻¹, so the sup over (0,1) and the sup over [0,1] are both D*.
  The maximiser is j=0 because T_j ≤ Σ_{i≥2} λ_i = ¼ − 2^{−m−1} < ¼ for j ≥ 1. The closed form is correct.

**3. Lemmas 4.1–4.2, composition, v = 1: PASS.**
- **Rescaling.** b_k = (a_{p+k}−v)/(1−v) lies in Δ_{n−p}, and a run of S′ maps to a run of S with i = i′+1 (or
  i′+2). Its cost is multiplied by exactly 2^{−1}(1−v) (or 2^{−2}(1−v)). The b-end 0 corresponds to a_p = v.
- **v = 1.** Every tail value is then 1, so every tail run has lo = hi = 1 and costs 0. Arbitrary reads are possible
  because enough tail indices remain.
- **Lemma 4.2, branch v < c.** Here c ≤ 1 forces v < 1. The run {1} has lo = 0, hi = v, i = 0, m = 1 and costs v/8.
- **Budget conditions.** Budget K−1 on Δ_{n−2} requires K ≤ n−1, which is assumed in Lemma 4.2 and guaranteed by
  0 < K < n in Def 4.3. At K = 2, R_y has budget 0.
- **Recursion of g.** For even K the recursion needs n−2 ≥ K−1 ≥ 1, which holds. When n = K+1, g(n−2,K−1) =
  g(K−1,K−1) = 0.
- **Proposition 4.4.** c/8 = (1−c)y = y/(1+8y) holds.

**4. Theorem 5.2: PASS.**
- **Exhaustiveness.** Case 1 and its negation are exhaustive.
- **Shape of Case 2.** In Case 2, any unread chain coordinate e ≤ K with e+1 read would put the run ending at e into
  Case 1. So the unread chain coordinates form the block {K+2−u,…,K+1}.
- **Count of tail reads.** The chain has K+1−u reads, so the tail has u−1.
- **Boundary conventions.** w*₀ = 0 = sJ₋₁ covers i = 0, both in Case 1 and when u = K+1. When n = K+1 the tail is
  empty, which forces u = 1, and the run {K+1} has m = n−K = 1 and hi = 1.
- **Case 1.** m=1 gives (J_{i+1}−J_{i−1})2^{−i}/8 = 1/8. For m ≥ 2, the bound is ≥ 2·U(2) = 3/10.
- **Case 2.** u=1 gives exactly 1/8 by (iii). u=2 gives U(m) ≥ 3/20. u ≥ 3 gives ≥ 3/10. Spot-checked at K = 2,
  u = 3 (0 chain reads, 2 tail reads) and at K = 2, u = 2.
- **Facts (i)–(iv).** All four follow from r_k = r_{k−2}. For (iv): J_K − J_{K−1} = (2^K ± 1)/3 ≤ 3·2^{K−2}.

**5. Proposition 2.7, lower half: PASS.**
- With a₁ = … = a_{K−2} = 0, every v equals 0, so each rescaling is the identity.
- Each run of P_{n−K+2,2} on b becomes a run with i shifted by K−2. Its end values are unchanged, because the b-end 0
  corresponds to a_{K−2} = 0. So its cost is multiplied by exactly 2^{−(K−2)}.
- Every b ∈ Δ_{n−K+2} arises from such an a. Hence reg(Pre) ≥ 2^{−(K−2)} reg(P_{n−K+2,2}) ≥ 2^{−(K−2)} A(n−K+2,2),
  which equals B(n,K) by Theorem 2.5 at K = 2 (valid since n−K+2 > 2).
- The comparison part is also correct: (1−x)/(4−3x) is decreasing in x with supremum ¼, and J_{K−3} < 2^{K−2}/3
  strictly.

**6. Model: PASS, with notes.**
- **Fit between definition and use.** Definition 2.2 matches how the bounds are used:
  - The decoder sees t and the values read. The indices are a function of those values.
  - Reads are exactly K distinct indices.
  - reg(R) = sup_a ρ(S(a),a), because I(a) = {a′ : a′_{S(a)} = a_{S(a)}}.
  - Remark 2.3 (fibres partition Δ_n) is correct.
- **Remark 2.8(iv), fewer reads: PASS.** An added read p splits a run into a left part (same i, hi′ = a_p ≤ hi,
  m′ < m) and a right part (i′ = p > i, lo′ = a_p ≥ lo). Both cost no more than the old run. The text cites only
  "U is increasing" and omits the hi−lo and 2^{−i} monotonicity (optional fix O3).
- **Remark 2.8(iii), strict chamber: PARTIAL.**
  - The conclusion is true. At a strictly increasing input, the strict fibre is dense in the closed fibre, and c is
    continuous in a′, so the fibre sups agree. ρ(S,·) is continuous by the run formula, so OW(w_ε) → OW(w*) = F
    along strictly increasing perturbations. The upper bound only shrinks.
  - But the text argues only "every cost is continuous in a" and does not mention the fibre-density step
    (correction R5).

**7. Self-containment, overclaims, LaTeX: PARTIAL.**
- **Self-containment.** The one statement used but not derived is (eq:Fclosed), which Lemma 4.5(c) and Corollary 2.6
  rely on. Its derivation is one line: 8J_{K−3} = (2M − e)/3 with e = 8r_{K−3}, which gives
  1/F = (26M − e − (20M−e)x)/(3(1−x)). I verified this by hand (R4).
- **Overclaims.** See R1–R3 and O1–O2.
- **LaTeX.** Compilation is NOT RUN: no pdflatex or lualatex is installed, and tectonic would need a download. The
  static check (`scratch/review_f010_paper/latex_static.py`) is clean:
  - No duplicate labels, no undefined `\ref`/`\eqref`, no undefined `\cite`, no uncited bibitems.
  - All `\begin`/`\end` pairs balance, braces balance, and `$` parity is even in every paragraph.
  - The 17 `\[` versus 16 `\]` count is a false positive: line 196 contains the line break `\\[2pt]`.
  - There are no non-ASCII characters.
  - In amsart, the abstract correctly comes before `\maketitle`.
  - The plain ASCII `"..."` quotes on lines 37 and 43 will typeset as two closing quotes (cosmetic).
  - Five labels are never referenced (harmless).
  - Verdict: plausibly compilable.

**Other check: Appendix B arithmetic: PASS.**
- 105 pairs for 2 ≤ K < n ≤ 16, and 105 pairs for 17 ≤ n ≤ 22.
- Σ_{n=17}^{22} Σ_{K=2}^{n−1} C(n,K) = 8,257,407, exactly as stated (computed).
- C(47,5) = 1,533,939 sorted inputs on the 1/42 grid at n=5.
- "Under one second" holds (0.53 s).

## 4. Required corrections

**R1. Abstract, the sentence "The first term is the exact value of the natural reader that reads the cheapest
prices first. That reader is optimal exactly when K ≤ 3."** (Also §1.2 item 2, "differs from 'read the cheapest
prices first'".)
- **Read literally, this is false.** The reader that reads a₁,…,a_K has regret 2^{−K}U(n−K) > B. Measured values:
  1/32 > F = 1/40 at (3,2), and 1/128 > 1/160 at (5,4). So it is not optimal even at K = 2.
- **The reader whose value is B** is the prefix reader of Def 6.1. It reads a₁,…,a_{K−2}, then a_K, then a_{K−1} or
  a_{K+1}. Its two-read tail already reads "a₂ first".
- **Related sentence.** "From K=4 on, an optimal reader reads a₂ before a₁ at even budgets" also suggests the K=2
  reader reads a₁ first, which it does not. The real contrast is at the top level: the prefix reader reads a₁ first,
  while the parity reader reads a₂ first at every even budget.
- **Proposed fix:** "The first term is the exact value of the prefix reader, which reads a₁,…,a_{K−2} and then plays
  the optimal two-read strategy (Proposition 2.7); it is optimal exactly when K ≤ 3. From K = 4 on, an optimal reader
  instead starts with a₂ at every even budget, …". In §1.2 item 2, use the same wording.

**R2. §1.2 item 1 and §1.3: citations for specific claims to works the authors say they have not read.**
- The "factor of two" theorem is attributed to Bakhvalov, Gal–Micchelli and Traub–Woźniakowski. The sentence
  "[Novak95, Novak95b, KNU24] … neither apply to nor predict an exact constant like ours" makes claims about their
  content.
- Appendix C lists Gal–Micchelli, Novak95b, Kahan, Feder and Khanna–Tan as *not read*. Bakhvalov, Traub–Woźniakowski
  and Novak95 appear in neither the read list nor the unread list.
- I could not check these attributions offline.
- **Fix:** attribute the classical statement through a source that was read (KNU24 or the Novak–Woźniakowski
  letter), for example "as surveyed in [KNU24]". Soften "neither apply to nor predict" to "we are not aware that
  they apply to or predict". Make Appendix C's lists cover every cited item.

**R3. Remark 5.3, "The proof shows that a read set reaches exactly F only through … Equivalently, the binding read
sets are those that leave no two adjacent chain coordinates unread."**
- **What the proof covers.** The proof of Theorem 5.2 exhibits one run of cost ≥ F per read set.
- **What it does not cover.** It never bounds the other runs: the run after the last tail read (hi = 1), the run
  starting at K+1 when tail reads exist, and runs whose two adjacent unread chain coordinates extend to n.
- **What supports the claim.** The characterisation is true. I verified the missing cases by hand (each such run
  costs < F or > F as required), and the count matches my independent enumeration up to n = 7 as well as the
  script's up to n = 13. But it is not shown by the proof.
- **Wrong mechanism.** "Raising [tail values] cannot lower OW_K, since it only lengthens runs" gives the wrong
  reason. Raising tail values does not lengthen runs. It shrinks hi−lo for the final run when lo is a raised tail
  value.
- **What is true.** The run exhibited in the proof has lo at a chain value and hi equal to 1 or to a raised tail
  value, so its cost does not decrease.
- **Fix:** replace with "One can check (and enumeration for n ≤ 13 confirms) that the binding read sets are …".
  Replace the last sentence with "raising them (keeping the input sorted and ≤ 1) cannot lower OW_K, because the run
  exhibited in each case of the proof has its lower end at a chain value and its upper end at 1 or at a tail value".

**R4. Definition 2.4, eq. (eq:Fclosed) is stated without proof but used in Lemma 4.5(c) and Corollary 2.6.** Add:
"Indeed J_{K−3} = (M/4 − r_{K−3})/3 and e = 8r_{K−3}, so 1/F = [6M(4−3x) + (2M−e)(1−x)]/(3(1−x)) =
(26M−e−(20M−e)x)/(3(1−x))."

**R5. Remark 2.8(iii).** Add the missing step: "for strictly increasing a, the strict fibre is dense in the closed
fibre and c is continuous, so ρ is unchanged; ρ(S,·) is continuous by Lemma 3.3, hence OW_K(w_ε) → F along strictly
increasing w_ε → w*." Without this sentence, "every cost is continuous" does not justify the claim.

## 5. Optional improvements

- **O1.** In the abstract, "The relative gain never exceeds 1/12 in 1/A" is ambiguous, since dividing by 1/A gives
  1/13. Write "(1/A − 1/B)/(1/B) < 1/12".
- **O2.** §1.2 item 3: "The worst-case input" should read "A worst-case input", since Remark 5.3 says the tail is not
  pinned.
- **O3.** Remark 2.8(iv): add "and hi−lo and 2^{−i} do not increase" to the parenthesis.
- **O4.** §7 item 2: "the run formula holds for any positive weights" is true only with a no-information value that
  depends on the run's own weight block (so on i as well as m). The 2^{−i} factorisation is special to geometric
  weights. Say so.
- **O5.** §7 item 3 quotes an exact formula from an unpublished internal result. In a manuscript for outside
  readers, either label it "unpublished; not proved here" more prominently, or drop the formula.
- **O6.** The script's check "sym even step quadratic" should assert that the ratio is a *positive* constant and that
  both sympy denominator factors are negative on (0,½]. The current check would pass a sign error. This affects the
  script, not the manuscript.
- **O7.** Replace the ASCII `"` quotes on lines 37 and 43 with ``…''. Unused labels are harmless.
- **O8.** Remark 4.7, "From K=4 on it reads a₂ first at every even budget": it also does so at K = 2. Write "at every
  even budget".

## 6. Scratch files (all under `scratch/review_f010_paper/`)

`check.stdout` (replay), `direct_eval.py` (Def. 2.2 evaluator), `ow_check.py` / `.stdout` (OW(w*) at 12 pairs),
`runformula_vs_direct.py` / `.stdout` (1500 random cases plus the naive reader), `parity_check.py` / `.stdout`
(parity reader search), `naive_k2.stdout`, `latex_static.py`. No job ran longer than 200 s, and every job stayed far
under 4 GB.

## 7. Overall verdict

**Established with caveats (listed).** The main theorem A(n,K) = F(n,K) for 2 ≤ K < n, Corollary 2.6 and
Proposition 2.7 are proved correctly in the manuscript, from Definitions 2.1–2.2 alone. The caveats:
- R1: the abstract's description of the B-reader must be corrected.
- R2: citation attributions must match what was read.
- R3: Remark 5.3 claims more than the proof gives.
- R4: the closed form (eq:Fclosed) needs its derivation.
- R5: Remark 2.8(iii) needs one more sentence.
- Compilation is unverified.

None of these affects the correctness of the theorem. Novelty remains unconfirmed, as the manuscript itself says.
