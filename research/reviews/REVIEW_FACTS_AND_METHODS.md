# Review of FACTS_AND_METHODS.md (28 December 2026, independent)
Own programs: `scratch/review_methods/`. **Replay:** seeds 1 to 3 identical to the logs. Defect: the bridging control re-draws its columns per coordinate (bridges in 50% of draws); it still shows the test can fail.

## Verdicts
**Inspection model: PARTIAL.** Coherent. Free: supports, names, the question's weights, all computation. Unsaid: facts' weights; whether the solver must *know* its plan is cheapest; that one inspection reveals a reading of any size (used below). "Used only once inspected" is right even for one-unknown readings (scale needed), but *recognising* such a plan is free; 15(a) rests on that difference.

**13(a) PASS** (definition restated). **13(b) PASS only with the exact condition:** every element, readings included, may be asked, and *every set of elements, questions included*, may be known. Otherwise it fails: if only q is asked, readings x, y, 2y against x, y, z give f(q) = 1 in both, with different matroids. If K holds readings only, q₂ = q₁ + e₂ against 2q₁ gives equal prices, different matroids. **13(c) PASS:** 150 worlds with facts, 8,400 prices, 0 differ. Write "can change" for "changes every support". **13(d) PASS.** K always splits, as facts are elements of M; the condition matters only if M omits them. Facts inside blocks: 0 of 586 fail; crossing: 247 of 574. **The following sentence FAILS:** readings x+u, u, y+v, v with known u+v cost 2, 2 and 3 together (4 without the fact), and no reading holds unknowns of both. Write "no reading, question or known fact".

**14(a) PASS as an upper bound.** a = f(q₂) if "same form" states q₁ ↦ q₂ (write it); an answering candidate has a readings, so is cheapest. p is not the deciding count (gadget below); with three readings a place the twin needs 3m, not a·p = 6m.
**14(b) PASS.** Exact game over F₃, all adaptive strategies, L = 3 to 5, eight patterns: fresh W = 2L, E = L+1; twin W = 2m, E = m+1. No cleverer order exists. Yao holds if single readings carry no hint. Several live places: same W, lower E. Hanging paths: "no *minimal* plan". **14(c) PASS.** Worst-case extra: 0.
**"Exactly as much as appearance shows" (title of 14): FAIL in general.** *Gadget:* a broom with all places alike (p = L) plus readings A, B on {y₁…y_L, g}. In the twin, B = λA + c·e_{y_ℓ}, so x₀ ∈ cl{A, B, r_k} exactly at k = ℓ, a matroid property. Inspecting A and B shows ℓ: **4 inspections against 2L**. Checked: p = L; same matroid under the renaming 40 of 40 (controls 0 of 20); live pair the only cheapest plan 40 of 40; decoding 100 of 100 (L ≤ 32); game over F₃, L = 3: fresh 6, twin 4.
**15(a) PASS.** 300 worlds (190 with several cheapest plans, 199 with plans wider than q): all as claimed. "Visible": certifiable as a plan, not as cheapest. With a known fact, q is exact in 23 of 100 (outside the statement). **15(b) PARTIAL:** in general only the immediate D ≥ W − a; the rest is the broom.

## "What it says"
1. **It renames question 3.** Best reading-plans are matroid data by definition; the converse needs 13(b)'s condition; thinking depends on more than M; nothing says whether unrelated fields share matroids. Drop "completely".
2. **"Where to look, and no more" is shown for the broom only.** Read as p, the gadget refutes it; read broadly, it is empty.
3. **The conjecture fails both ways.** Twin: in the gadget, L look-alike candidates and thinking a + 2. Fresh: n readings on one support give n(n−1)/2 look-alike pairs, yet n inspections suffice and are needed (game, n = 3 to 6), against a × candidates = n(n−1).
4. **Fair only against "always helps".** The gadget has the same appearance symmetry; its twin is worth L/2. The broom's twin is worthless because there the structure carries nothing off the plan, not because p = L. HRLR: "homogeneous" must mean structure, not appearance.

**Hidden cost.** Even in the broom the twin must find its look-class: Θ(L + Σc) support entries. At a price ε per entry the gain is at most about 1 + 1/(2ε). "A factor L" needs ε ≲ 1/L. The full-cost line should charge matching k − 1 times, and the fresh route for reading appearance.

**Wording.** Retitle 14 "a solved twin: upper bound a·p, tight for the broom". Define the worth as the ratio of inspection complexities: the fresh family against the renamings of M₁.

## Overall
13, 14(a) to (c), 15(a): **established with caveats**, with the wording above. 15(b): partial. The headline "appearance decides what knowing it is worth", points 2 and 3, and the generality of 4: **not established; refuted in general.**
