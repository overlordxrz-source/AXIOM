# Review of the Lean proof of BEST_VIEWS, Theorem 2 (31 December 2026)
Fresh reviewer, read-only, commit 3b8c1ddf. Shortened by the author from the reviewer's report.

**Verdict: the proof is sound, and Spec.lean says what the price part of Theorem 2 says.** Spec unchanged since 8a5fd087.
1. **Two "wrong versions" in the checker were true** (proved by the reviewer in Lean): constant questions included; only `back_to` dropped, since `to_back` implies it on finitely many worlds.
2. **The checker could be fooled** by a notation that bends the name of a statement; every line passed. The real proof has no such trick (types compared by constant name).
3. README: Corollary 3 is only partly covered (the floor is not a renaming); the condition 0 < m < 2^n was missing.
4. Cosmetic: `to` maps new names to old worlds, the comment in Spec reads the other way. Harmless, inverses exist. *(Left as it is: the statement file is fixed.)*

**No trap found:** no truncated subtraction (v < n), repeated questions allowed, n = 0 covered by constants_free, hypotheses satisfiable. **Brute force** agrees: all questions and renamings for n up to 2, all 256 placements for n = 3; the floor bound also holds for n = 3. Other cheats (sorry, extra axiom, native_decide, changed Spec) are refused.
**Not checked:** D = 1, Lemma 1, the counts, the Knuth-Yao claim.
**Done by the author:** points 1 to 3 corrected; the checker now has the reviewer's trick among its controls.
