# Review of MINIMAL_VIEW.md (28 December 2026, independent reviewer)
Commit 84384ce7. My programs: `scratch/review_minimal/`, 0 errors. Both logs replayed identically.
**Verdict: established with caveats** (Lemma, 23, 24(a)–(d), (f)). **24(e) refuted as worded.** **Limits question settled negatively for Astra's example.**

## Statements
- **Lemma: PASS**, both directions, any field. Mine: 1,200 random worlds over F₂ to F₇: 1,200/1,200 agree (754 show everything).
- **23(a): PASS.**
- **23(b): PASS** for every m and every onto A: r ↦ rA is injective, so ranks are unchanged and "touches" means the support in y. Add: constrained new unknowns (y = Bx) are excluded. Mine: pattern search in 4 and 6 unknowns: 0; controls found. Mason–Ingleton fails on the four triangles (0 > −1). Classical: M(K₄) is not transversal.
- **23(c): PASS.** Same dependencies; the proof covers m > 3 and vanishing coordinates (the 4-circuit's span, all readings, is a 3-coordinate subspace). Reword "every coordinate touches it" as "every coordinate touched by a reading"; drop "matters only to a question at O" (vague). Mine: 20 new drawing pairs; of the patterns with these dependencies (6 in 3 unknowns, 24 in 4), all are realisable from paired drawings, none from concurrent ones.
- **23(d): PASS.** "No single kind of look serves" overreaches: gain graphs (frame matroids) cover both. Proposal: "neither supports nor graphs alone suffice".
- **24(a)–(c): PASS.** (a) is definitional.
- **24(d): PASS** for every m: N(all b_k = 0) = m+1 and N(one b_k = 1) = 2m+1. Mine, m = 5 and 6, exact adaptive depth D and certificate size C: one optimum D = C = 0; all optima and N D = C = m.
- **24(e): FAIL as worded.** True: a never-erring solver's record is a certificate (C ≤ D). False, in this cost model: "same information", "part only in computation". Take readings e₁, e₂, r_k = (1, b_k), question (1, 1), promise exactly one b_k = 1. One inspection certifies; finding for sure needs m − 1 (computed m = 4, 5, 6: D = 3, 4, 5, C = 1). Complexity direction right; a *given* plan needs the variant, supplied by padding: add readings q+z₁, z₁−z₂, …, z_{k−1} on new unknowns; only all k together cancel the z's, so the new price is min(old price, k) and the gadget is the given plan.
- **24(f): PASS** for questions among the readings. "Coarser still" holds against the matroid of readings with q, not of the readings alone (incomparable: {e₁, e₂} and {e₁, 2e₁}, q = e₃, share a port).

## Section 0
The K₄ picture is right; "widened by 23(b)" is right but classical. "Does not separate finding from certifying" is fair to the relayed summary and to her two-menu calculation. But her note says "finding a *sufficient* plan", which she does separate in the look sense (A, B, C visibly sufficient; optimality needs the 15 determinants). "Cannot in that cost model (24e)" holds only for two menus (two instances force C = D).

## Limits question, settled for Astra's example
**No look in any number of unknowns shows which sets, or even which triples, answer q = (1,2,4).** *Proof.* q lies in no plane of two readings, so S answers q iff rank S = 3. For a basis B, ν(B+q) = ν(B) = 3. Hall gives X ⊆ B with N(q) ⊆ N(X) and |N(X)| = |X|, so q ∈ span X and X = B. So B touches exactly three unknowns, and all readings live on them. A triangle T does not answer q, so ν(T) + 1 = ν(T+q) ≤ 3 and T touches two unknowns: four distinct coordinate planes among three. ∎ Search, m = 3, 4, 5: 0. Control (her six plus G = e₄, q = e₄): a look shows which sets answer q, though none shows every dependency. (Her changed menu F = (3,1,1) has a look showing everything: basis c, a, b−c.)

## "What it says"
1. True by definition; "the answer itself" is the solution, not a representation that makes solving easy. The sentence on VC's N holds only if views are counted as partitions; with computation uncharged it says nothing about best ways *to reach* an answer. N names two things; rename one.
2. "Cannot be had before solving": tautological for one-answer tasks, false for one optimum in 24(d). "Needs the dependencies first" is shown only as: a look showing everything fixes the matroid.
3. Last sentence falls with 24(e); "no basis lists them right" extends to any number of unknowns.
4. Overreach. Only two kinds were compared, and "must" is unshown (frame views cover both). Keep it as a lead.

**Classical:** nothing is claimed new. The Lemma and 23(b)–(d) are classical in substance (transversal presentations, Brylawski, U₂,₄ not graphic). 24(e) contradicts the classical certificate/query gap.
