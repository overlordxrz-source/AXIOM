# Review of SHARED_WORK.md (28 December 2026)
Fresh reviewer. Own code and outputs: `scratch/review_shared/mine/` (mm.py, cube.py, astra_la.py). **Replays:** note logs 1 and 2, Astra's check/pairs/joint: byte-identical.

## Verdicts
- **25(a) PASS.**
- **25(b) theorem PASS, proof PARTIAL.** Holds for "name some" tasks too. The product is needed (26a) and is enough. The induction on D(f)+D(g) is not well-founded, since D(f | x=b) can equal D(f) (x irrelevant to f). *Fix:* induct on the depth of the joint tree. Astra's 102 is a case only after "find one optimum" is replaced by the equivalent "name h": her optimal-plan set also depends on c.
- **26(a) PASS.**
- **26(b) PASS** (192 recomputed). "None of 3,000 random pairs on 4 bits" is a sampling artefact. An exact search of every possible case finds **79,488** ordered pairs that share a bit and save nothing (78,720 genuinely 4-bit; 1.9·10⁻⁵ of all pairs, so 0.06 expected in 3,000). Example: f = ¬a∧¬b, g = d?¬a:¬c cost 2, 2 and 4 together.
- **26(c) PASS** (19 of 81). Stronger: **6 groups contain both the max and the sum.** f = ¬a with g = a?b:c costs 2 together, with g = c?¬a:¬b it costs 3: Astra's 51/102 inside one free family.
- **26(d) PASS** (2, 2, 2, 3).
- **27(a): N(f,g) = min|S_f ∪ S_g| PASS** (relations too). **Free-entries formula PASS for one-answer questions, FAIL for "name some":** "tell a or tell b" has two least settling sets. **Astra's examples: PASS** (A nested: any L−a+1 or L−g+1 entries; B disjoint).
- **27(b) PASS in the model, but it hides four things:**
  - "Before any inspection" is not "before solving": knowing D(f,g) means having built the joint tree.
  - **Both questions must be posed before the first inspection.** f = ¬a∧¬b, g = b∧¬c cost 2, 2 and 2 together. An f-solver that optimally starts with a, then learns g, pays 3. 384 of 65,536 ordered 3-bit pairs; loss at most 1.
  - It is worst-case only.
  - Free bits given as tables have a polynomial minimax (3ⁿ·n states), so the hardness needs succinct inputs. Hyafil–Rivest concerns expected cost (recalled).
- **28(a) PARTIAL.** As worded it is false: a and b are functions of the answer (a,b), yet cost 2 together. *Say* "functions of the hardest question's answer".
- **28(b) PASS.**
- **28(c) PASS for all k ≥ 2, n ≥ 1.** The other block's entries are parities, so "they are free" gives no lower bound. Counting the 2^{|G|n} answers does. Own minimax k=3, n=2: 2, 4, 4; free control 6.
- **28(d) example PASS** (1,2,1; 3,3,2; 3), and 96 of 104 recomputed. **"Fixed order cannot hide": PASS for one-answer questions, FAIL for "name some":** f_i = "tell x_i or tell (a,b)" cost 1 each, 2 per pair, 2 for all three, fixed and adaptive alike.

## Section 0
- **The leak is real: PASS.** It holds relative to FACTS_AND_METHODS **line 9** (not 12) and EXIST_PAY line 7. The 24(d) and (e) corrections are right. **Propagation is incomplete:** MINIMAL_VIEW point 3 (line 47) and its Status line still quote 24(d) uncaveated.
- **The mux counterexample: PASS.** A non-degenerate version: f = mux, g = a∧c cost 2, 2 and 2 together; mux has fixed-order N = 3.
- **Astra's formulas: PASS.** Exact linear algebra on A (L=5, K={2,5},{3,4}; L=6, K={2,4}) and B ((2,1),(3,2),(2,3)) matches her tables, and B has one look. The note's part 2 checks only an abstract encoding of B.

## "What it says"
1. **Half tautology, half overreach.** 26 rules out only invariants of each question alone. The note missed an exact necessary and sufficient condition:
   **D(f,g) = min over trees T for f of max over leaves ρ of (|ρ| + D(g | ρ)).** Proof: cut any joint tree where f first becomes settled. Relations are included, with 0 exceptions in all 65,536 3-bit pairs. Hence:
   - Saving = D(f) + D(g) minus that minimum.
   - **Some saving** iff some route for f ends only where g's cost has fallen by more than the route's detour.
   - **Full sharing** iff an optimal f-route leaves g within the slack (A).
   - **None** iff every route has an end where g is untouched (B).

   This is the relational property asked for, though no cheaper to compute.
2. **Hides costs** (see 27(b)). "Not asked here" should read **"not answered here"**.
3. Stands after the fixes to 28(a) and 27(a)/28(d).

**Classical:** 25(b) and the fixed-order identity are flagged. 28(c) is the standard XOR/secret-sharing synergy and is unflagged. The identity above is folklore. No novelty is claimed.

## Overall: established with caveats
Wording changes: the 25(b) induction; "name h"; the one-answer scope in 27(a) and 28(d); the 28(a) hypothesis; the 4-bit remark; 27(b)'s "both posed first"; point 1 replaced by the identity; "not answered"; MINIMAL_VIEW line 47.
