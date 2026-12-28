# Review of EXIST_PAY.md (28 December 2026, independent)
Own programs: `scratch/review_exist/`. **Replay:** seed 1 identical to log 1.

## Verdicts
**Game model: PARTIAL.** D is well defined once the cheapest task's stopping rule is stated ("the read weights show, in every world still possible, a plan of size f(q)"). *Proved:* for "a plan", stopping depends only on what was read, so a hint never lets anyone stop earlier on a target; verifying is inside. For "a cheapest plan" the promise can replace checking minimality (289 of 6,431 class tests): a false hint then yields a wrong plan. Free computation hides the game evaluation, matching, class-finding, cheapest-plan computing and solving the source; supports stay free.

**16(a) PASS as stated (near-definitional); refuted without "shares no weights":** exact renamed copies of a generic solved broom need L + 1 readings (exact, L = 2 to 4) against 2L for the form class, and L + 3 entries (exact L = 2, 3; a solver to L = 64) against 4L: one entry tells which twin place it is. "0 of 1,057" is an F₃ artifact. **16(b) PASS**, same condition. **16(c) PASS** for a covering library; a partial one plus a promise is worth up to a twin.

**17, inequalities and condition: PASS.** My engine, 8,506 cases (both costs, tasks, form and random partitions): both bounds always held; the left one in 927 of 927 cases meeting the condition, failing in 5,031 of 7,579 others. Control: D(F) > max D(C_j) in 509 of 5,506.
**(i), (ii) refuted with s(C) = D(F) − D(C).** *Shortcut + broom:* readings a, b on {x₀, u} beside a broom; C₁: b independent of a. D_π = 1, D(C₁) = 2, D(F) = 2L, s(C₁) = 2L − 2, and the minimax rival really pays 2L on C₁'s targets (exact game, L = 3: D_π 1, s 4, rival 6). Tiny worlds: s > D_π in 26 form-class tests. Checking first costs the rival one look of worst case. **(iii) "exactly when" refuted both ways:** the shortcut is cheap to learn and pays; an irrelevant costly class (a disconnected part) is told free by the source and pays 0. **(iv) PARTIAL:** worst-case numbers never depend on the target; computing them needs the source's form and a game evaluation.

**18 PASS (proved).** An entry touches at most one place. Exchange: earlier entries touch neither ℓ (invariant) nor j (untouched), so σ fixes them; σW is possible by (C); plans move with σ, so j is live. (L) covers plans with shared readings and one live reading. Per-reading variant, randomized remark (one live place): right. For the cheapest task read (L) as "every cheapest plan". My adversary: 1,524 runs, none below p, no answer changed, no plan refused; controls refused.

## Numbers
**2L + 6 is not the best:** comparing B/A at the y's without g, last place by elimination, gives **2L + 2** for L ≥ 4 (L = 4 … 64, every live place, and against the adversary); probably exact (adversary sketch). **4L** is exact for a rival whose family leaves A, B free (exact L = 2: 8); the exchange adversary forces only L. A rival knowing the gadget family: 2L + 2 (16b). **"Factor under 2": PASS** (2L/(L + 1)); a copy gives 4L/(L + 3) → 4, even in the plain broom.

## Ring
The bit is a rank, so a matroid property: PASS. Exchanging two places alone moves a fixed signpost's support: no automorphism, PASS. Counts PASS for L ≤ 128 (exhaustive); **refuted at L = 256: 32 readings, 64 entries** (the note's own solver; the log sampled). The rival's 2L: asserted, provable for unconstrained signposts, a rival not knowing the family. Witness for (S): PARTIAL: for "a plan" (L) fails (12 three-reading plans avoid the live place, L = 8); it witnesses only the cheapest-plan variant.

## "What it says"
1. Right; per entry the twin needs ≥ L, at best 2L + 2.
2. Overstated: shared numbers buy looks (copies).
3. Not a useful law: the right half is the composition bound of adaptive search; "about" fails both ways; it predicts nothing without the source's form.
4. "Saves looks only where hidden" refuted (shortcut); the half resting on 18 stands.

## Wording
Say against which rival a saving counts; true replacement: "a rival that first learns the class pays at most D_π more than any hint, on every class". Add "no shared weights" to 16(a) and point 2; withdraw the copies check; 2L + 2 for 2L + 6; L = 256: 32 and 64; "exists, never found" (D_π = 0) is "exists, worthless".

## Overall
16 and 18: **established with caveats**. 17's inequalities: established. Consequences (i) to (iii), points 2 to 4, the L = 256 count: **not established; refuted as worded.**
