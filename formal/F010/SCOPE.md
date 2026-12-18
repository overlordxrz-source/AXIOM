# Lean formalisation of the F010 theorem: scope and status (2026-12-18)

**Done (T0, plus the arithmetic core of T1): `F010Algebra.lean`, core Lean 4 v4.34.0-rc2, no Mathlib, nothing downloaded.**
Check: `~/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin/lean formal/F010/F010Algebra.lean` (exit 0, about 2 s). Call the binary directly: `lean` through elan has no default toolchain, and it tries the network.
* No `sorry`. `#print axioms` on the 15 main theorems shows only propext, Quot.sound and Classical.choice (the standard ones).
* Negative controls: a false fact (i) (2^(b+1) for 2^b) and a wrong coefficient in the quadratic both fail to check (exit 1).
* Proved: the closed form and recurrences of A000975 (`L_closed`, `L_rec`, `L_floor`); facts (i), (ii), (iii); the gap inequality used in every strict case of the lower bound (`gap_ge_two`), plus the two equality cases; the closed form of F; the odd and even induction identities (Lemma 4.5(a), (b)); the quadratic Q > 0 and the cross-multiplied inequality F(n−2,K−1) ≤ 4F(n,K) (Lemma 4.5(c)); positivity of the denominators; the K = 2 base (Lemma 4.5(d)); and the 13/12 bound.
* **Not formalised in this file:** the passage between the rational statements and their cleared-denominator integer forms (multiplying by positive denominators). This is routine, but it is still a gap.

**Done (T1): `lean/F010/LowerBound.lean`, Lean v4.38.0-rc1 + Mathlib (rev pinned in `lean/lake-manifest.json`), 2026-12-18.**
Check: `cd formal/F010/lean && lake env lean F010/LowerBound.lean` (exit 0; outputs in results/F010_lean/).
* Proved over ℚ, for every `2 ≤ K < n` and every read set `S ⊆ {1,…,n}` with `|S| = K`: `S` leaves an unread run, in exactly the sense of Lemma 3.3, whose run cost on `w*` (scale `8F`, with `F` defined by `1/F = 1/B + 8J_{K−3}` as in Definition 2.4) is at least `F` (`exists_costly_run`). This is the full case split of Theorem 5.2 (Case 1; Case 2 with u ≥ 2 and u = 1).
* Also proved: fact (iii) in rational form (`fact_iii`, closing part of T0′ for the lower bound); fact (iv), `w*` is a valid input (`w_valid`: `w 0 = 0`, `w (n+1) = 1`, monotone); `U(m) ≥ 1/8` and `U(m) ≤ 1/4`.
* Controls inside the file: `F(3,2)=1/40`, `F(5,4)=1/168`, `F(6,4)=3/440` (the values the independent evaluator got from Definition 2.2); at (3,2) the bound is tight on two read sets, and scaling `w*` by 101/100 or 99/100 makes a run fall below `F` (so the scale is forced from both sides).
* `#print axioms`: only propext, Classical.choice, Quot.sound. No `sorry`.
* Negative controls (results/F010_lean/T1_neg*.out): claiming the tight run costs 1.01·F, a wrong F(6,4)=3/441, and a stronger U(m) ≥ 1/7 each fail (exit 1).
* **Boundary (not formalised):** Lemma 3.3 itself (that the regret of a read set equals the maximum run cost) and Lemma 3.4, i.e. tier T2, and the whole upper bound (T3). So the Lean result is: *given the run formula*, A(n,K) ≥ F(n,K) for all 2 ≤ K < n.

**Tiers (T1 done; T2 and T3 PARKED 2026-12-18: the owner set F010 as secondary, and T2 alone is estimated at 1–2 weeks. Do T0′ only if a slot is idle.)**
|tier|content|needs|honest effort|
|---|---|---|---|
|T0′|rational statements from the integer forms (field_simp / div_le_div_iff)|Mathlib|hours|
|~~T1~~|**DONE 2026-12-18** (see above): the Theorem 5.2 case split, fact (iii) and the validity of w* are machine-checked over ℚ for all 2 ≤ K < n, *given* Lemma 3.3; the run formula and the upper bound are not formalised|–|–|
|T2|Lemma 3.2 (no-information value, covering argument) and Lemma 3.3 (run formula: information sets are products of sorted boxes; sup/min/sup over ℝ)|Mathlib (ℝ, sSup, Finset.min')|1–2 weeks|
|T3|the adaptive-reader model (readers as decision trees over arbitrary functions), Remark 2.3, composition lemmas 4.1–4.2, Theorem 2.5 end to end|Mathlib|2–4 weeks|

**Recommendation.** T1 is next: the reviewer named the case split as the step to attack, and the run formula is a clean axiom boundary. T1 to T3 need Mathlib. Getting it means cloning Mathlib and downloading its prebuilt cache, several GB in all (the disk has about 24 GB free). That is a download, and it needs the owner's explicit yes.
