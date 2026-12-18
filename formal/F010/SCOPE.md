# Lean formalisation of the F010 theorem: scope and status (2026-12-18)

**Done (T0, plus the arithmetic core of T1): `F010Algebra.lean`, core Lean 4 v4.34.0-rc2, no Mathlib, nothing downloaded.**
Check: `~/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin/lean formal/F010/F010Algebra.lean` (exit 0, about 2 s). Call the binary directly: `lean` through elan has no default toolchain, and it tries the network.
* No `sorry`. `#print axioms` on the 15 main theorems shows only propext, Quot.sound and Classical.choice (the standard ones).
* Negative controls: a false fact (i) (2^(b+1) for 2^b) and a wrong coefficient in the quadratic both fail to check (exit 1).
* Proved: the closed form and recurrences of A000975 (`L_closed`, `L_rec`, `L_floor`); facts (i), (ii), (iii); the gap inequality used in every strict case of the lower bound (`gap_ge_two`), plus the two equality cases; the closed form of F; the odd and even induction identities (Lemma 4.5(a), (b)); the quadratic Q > 0 and the cross-multiplied inequality F(n−2,K−1) ≤ 4F(n,K) (Lemma 4.5(c)); positivity of the denominators; the K = 2 base (Lemma 4.5(d)); and the 13/12 bound.
* **Not formalised in this file:** the passage between the rational statements and their cleared-denominator integer forms (multiplying by positive denominators). This is routine, but it is still a gap.

**Tiers that remain**
|tier|content|needs|honest effort|
|---|---|---|---|
|T0′|rational statements from the integer forms (field_simp / div_le_div_iff)|Mathlib|hours|
|T1|lower-bound case split over Finset (Fin n): every K-set leaves a run costing ≥ F, with the run formula as an axiom|Mathlib Finset/Rat; could be done in core with effort|2–4 days|
|T2|Lemma 3.2 (no-information value, covering argument) and Lemma 3.3 (run formula: information sets are products of sorted boxes; sup/min/sup over ℝ)|Mathlib (ℝ, sSup, Finset.min')|1–2 weeks|
|T3|the adaptive-reader model (readers as decision trees over arbitrary functions), Remark 2.3, composition lemmas 4.1–4.2, Theorem 2.5 end to end|Mathlib|2–4 weeks|

**Recommendation.** T1 is next: the reviewer named the case split as the step to attack, and the run formula is a clean axiom boundary. T1 to T3 need Mathlib. Getting it means cloning Mathlib and downloading its prebuilt cache, several GB in all (the disk has about 24 GB free). That is a download, and it needs the owner's explicit yes.
