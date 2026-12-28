# Review of LOCAL_LINKS.md (Theorems 11, 12, "What it says"), 28 December 2026
Fresh reviewer. Programs and outputs: `scratch/review_local/`. Arithmetic mod 2^61−1, exact over the rationals for small weights.

## Verdicts
- **Decomposition: PASS, proved.** Components have disjoint unknowns, so the span is a direct sum.
- **11(a): PASS, proved.** It holds for every minimal plan, over any field.
- **11(b): PASS, and it can be sharpened.** I proved **dist ≤ f(q₁,q₂) − 1**.
  - If dist = |S|, S is one shortest chain c₁…c_m. For the last c_J used by q₁ with J ≥ 2, an unknown it shares with c_{J+1} (or q₂) lies outside q₁ yet gets a nonzero coefficient. So q₁ = λc₁, and then the chain was not shortest.
  - The arms example attains f₁₂ − 1, for any nonzero weights. "Nearly sharp": PASS. Converse false: PASS.
- **11(c): PASS, proved,** for both thresholds. Subadditivity holds because two plans put together are a plan. The threshold f(Q) − 1 also works.
- **12(a): PASS with wording.**
  - Treating q as a node is correct.
  - Exact bound: at most D/((D−2)n+2)·C((D−1)n, n−1) sets, n = k+1 nodes (the D-regular tree's count, via the universal cover). This is ≤ (e(D−1))^k for **D ≥ 2**; it fails for D = 1.
  - **k counts readings.** D must bound every degree, q's and the edges to q included.
  - The group version holds with D = max(D, the number of readings touching the group).
- **12(b): FAIL as stated.** It needs bounds on the questions per unknown (c) and the unknowns per question (s).
  - Counterexample: q_i = x₀ + y_i, with readings x₀ and each y_i alone. Here w = d = 1, yet all n(n−1)/2 pairs save.
  - With c and s: ≤ c·s·Σ_{j≤R}(d(w−1))^j candidates, R = f+f′−2. Each still needs a joint price.
- **12(c): PASS with wording.**
  - The reduction and "never below B" are correct. RX3C (Gonzalez 1985) matches my memory, unverified; "at most three" suffices.
  - t has 3B unknowns, so q's degree is unbounded and outside 12(a)'s regime.
  - **The open case closes.** Put a binary tree of new unknowns over the x's (readings z_j − z_left − z_right) and ask q = z_root. Every tree reading is forced in, so f(q) = 3B − 1 + f(t). This needs one unknown in the question, readings of ≤ 3 unknowns and unknowns in ≤ 4 readings. It held in 64 of 64 instances (B = 2, 3).
  - "Exactly the long relations" should be "only long relations".

## My numbers
1,090 worlds: readings of 1–4 unknowns, weights ±1, ±2 or generic, repeated readings, questions of 1–3 unknowns.
- 11(a): 5,661 cheapest plans, all connected.
- Decomposition: 9,810 subsets, no disagreement.
- Local search equals brute force for 3,270 questions and 1,090 groups. No count exceeded the tree count; the 3-regular tree attains it.
- 11(b): 2,754 saving pairs plus 6,918 from an adversarial search, none with dist ≥ f₁₂; 372 at f₁₂ − 1.
- 11(c): additive at f(Q), Σf and f(Q) − 1 in 1,090 of 1,090. The control at threshold 0 fails in 858.
- Point 4: the radius-f(q) ball keeps all cheapest plans (3,270 of 3,270); radius f(q) − 1 differs in 1,464.

## Replay
Part 2 and the arms are identical. Parts 1 and 3 stop on time: worlds 43/77/56 against 20/54/30, and 323/311/356 against 233/232/266. No violations. The note's far control tests only the connectivity routine.

## What it says
1. **PARTIAL.** "Without answers" holds by construction: the world gives what each reading measures, as INTERACTING_QUESTIONS §3 already says. What the point adds is the cost of thinking.
2. **PARTIAL.** "Never readings" is proved, with far measured against the price. "Saves thinking" is only illustrated.
   - Checking a transferred set takes one elimination. Certifying it cheapest needs the neighbourhoods (~(wd)^a readings) to match. Finding the match costs as much as 12(a)'s search unless given. SAME_MAP is not linked.
3. **FAIL as worded.** 12(a) gives an upper bound, so λ·Σ(e(D−1))^k < b − a is a sufficient condition ("guaranteed to pay"), not "only while". Real counts reached 0.09 of the bound (0.62 in my worlds).
4. **PASS**, from 11(a), with the radius counted in readings, the reading itself included. "Unrelated fields = far in G" is interpretation.

## Wording proposals
- 11(b): "dist ≤ f(q₁,q₂) − 1, attained".
- 12(a): add D ≥ 2, count q in D, give the exact count.
- 12(b): add c and s; say "candidates".
- 12(c): give the gadget (to be reviewed); "only".
- Point 3: "guaranteed to pay when".
- Point 2: call it a conjecture.

## Overall
- 11, 12(a) and 12(c): **established with caveats.**
- 12(b): **not established as stated.**
- Points 2 and 3: **not established.**
