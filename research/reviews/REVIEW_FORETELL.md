# Review of FORETELL.md (28 December 2026, independent)
Programs: `scratch/review_foretell/`. **Replay:** seed 1 identical to log 1.

## Theorems
**19, rank = ν: PASS, proved** (classical: Edmonds; transversal matroids). Distinct matchings give distinct monomials; along the fixed row, cofactors of different columns use different column sets; a one-unknown row picks one cofactor. The bad set depends on the fixed vector too. *Own check:* 120 worlds, 1–3 unit vectors (weights 1–3) plus one fixed vector (weights 1, 2): 63,176 sets, 0 differ. *Controls:* two fixed vectors: 10 of 120 worlds differ, also non-proportional ones (f₁ = (1,1,1,0), f₂ = (1,1,2,0), two generic rows on {3,4}: rank 3, ν 4); two random: 0; all weights in {1,2}: 33 of 120.
Prices from the look: PASS. **Consequence: PARTIAL.** "No search" holds for inspections only: computing f from the look is a minimisation whose complexity is open (Theorem 3's hardness uses fixed weights). 18's bound also holds in generic families (shared reading on {x₀, y₁…y_p}, one reading per y_i), as the cost of reading the plan.

**20: PASS.** Write "every ν(X) × ν(X) minor"; exceptions *lie in* a proper algebraic subset (constructible, not always closed). Over F₃ no generic weighting may exist (three readings on one 2-unknown support).

**21: PASS** (generic point; analytic laws on a connected domain too). Fails for reducible families (parameters on {a = b} ∪ {a = −b}, r = (1,a), s = (1,b), t = (1,−a): r ∥ s on one line, s ∥ t on the other), non-analytic laws (r = (1,1), s = (1, 1 + max(θ,0)): two matroids, positive measure each, one look), small integers, small fields (r = (1,θ), s = (1,θ^P) over F_P: always dependent). **"Necessary and sufficient": PARTIAL, near-empty:** with "almost every member" it restates the generic point; with "certain for this problem" it is false. "At the costs of EXIST_PAY 18": 18 needs (S), (C), (L).

**22(a): PASS. 22(b): PASS, proved and checked.** Only t, t′ hold u, v, so they give only ρ = t′ − λt; a partial bundle gives nothing; e_i follows through ρ only with all other bundles. Needs n ≥ 3 and every coefficient of ρ nonzero. *Own brute force*, whole group: (k, n) = (2,3) 5 of 6, (3,3) 8/9, (4,3) 11/12, (5,3) 14/15, (3,5) 12/15, (4,4) 14/16; smaller groups n|A|; generic worlds: look prices = true. *Controls:* n = 2: no saving; ρ's e₁-coefficient zero: {e₂, e₃} drops to 5.
**22(c): refuted as worded.** If r₂ ∥ r₃, det(r₁; r₂; r₃) vanishes whatever r₁'s free weights. True form: weights whose cofactor is nonzero at the actual point.

## Section 0
Arithmetic: PASS (best symmetric rule's guarantee = G(r), r = 1 … 6 by 1/8). **Threshold proved, exact:** one free label, population known, is worth at most **max(0, min(r − 2, 4/3))**, attained (rows cost ≥ min(2, r); witness d = (−12, +12, 0); 753,571 populations, 41 prices). **"Window narrower": PARTIAL.** relation.md's comparison, paid pair against the best one-free-label strategy, holds by exactly G(r) on all of (3/2, 3) (1/4 at 9/4, 1/6 at 5/2). In G's frame (rule fixed before the population) one label guarantees ≤ 0 at every r. Only "each alone saves nothing for every known population" needs r ≤ 2. Shares mod 3: PASS; the escape from CLUES_TOGETHER is that each label is independent of the type (hinge row). "Circuits": K ∪ {q}, and only where help is clear-cut.

## What it says
1. **FAIL as worded.** Exact linear readings only; a law covers almost every member, not this one, and is itself a relationship handed over; what a connection could add is unforetold by definition. *Proposal:* "In exact linear readings the look fixes the generic value of every price (computing it uncharged); anything else needs coincidences the look cannot show; a known law foretells its generic part for almost every member."
2. **Refuted.** Renamed copies of a solved broom (EXIST_PAY 16, reviewed) realise every live place, the rival's matroids: no coincidence settled, yet L + 1 readings against 2L, from shared numbers. Counting equalities with known numbers as coincidences leaves "a useful hint shrinks the family". "Nothing to pay for if generic": inspections only.
3. **PASS** (inspecting t, t′ shows the coincidence).
4. **PARTIAL.** The matroid decides (13); looks depend on coordinates (13c, 15a), so "coincidence" moves with the representation; "pays exactly where" refuted as in 2; "a matching" is an optimisation.

**Free computation** hides computing prices and M_law (exponentially many sets); "no search", "nothing to pay for" hold in inspections only. **Beyond classical:** 22(b), the threshold, that 14's and 18's search needs coincidences.

## Overall
19, 20, 22(a), 22(b), section 0 arithmetic and threshold: **established with caveats.** 21 established; its "N&S" adds nothing. 22(c), points 1, 2, 4: **not established; refuted as worded.**
