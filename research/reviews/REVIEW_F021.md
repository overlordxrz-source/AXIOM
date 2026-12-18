# REVIEW_F021 · Independent review of F021 (F020 decomposition on a discretised F010)

2026-12-18. Reviewer: a fresh agent with no shared context (Claude Opus 5.5). I read
research/preregistrations/F021.md, experiments/f021_f010_decomp.py, experiments/f021_trees.py, results/F021/*
(READING.md, run_small.jsonl, run_big.jsonl, run_g16.jsonl, trees.txt), Definition 2.1 and Corollary 2.8 of
research/papers/F010/adaptive_reading.tex, research/preregistrations/F020.md and the post-review section of
results/F020/READING.md (optional-skip class). No existing file was modified. All reviewer code and output is in
`scratch/review_f021/`.

## Verdict: **established with caveats**

The computations are correct and reproduce exactly. The qualitative central claim holds: in the K = 2 cells the
whole fine-grid remainder is one act, "after x2, skip x1 when x2 is small". On coarse grids the same act is an exact
(a) skip. But three statements in READING.md say more than was shown:
- the act in the K = 3 cells is a different coordinate;
- "graded predictability" is one of two equally valid descriptions of the act;
- the specific shares (63–100%) and the "≈ 1/4" threshold depend on the midpoint-t discretisation.

The prior-art pointer is also wrong.

## Item 1 · Replay: **PASS**
- I reran all 16 cells (the 15 preregistered ones plus (4,2,16)) with `experiments/f021_f010_decomp.py`, writing to
  `scratch/review_f021/replay.jsonl`. They are identical to the committed `run_small.jsonl`, `run_big.jsonl` and
  `run_g16.jsonl` in every field except `secs`. The stderr was empty.
- `f021_trees.py` for (4,2,4), (5,2,4), (5,2,8) and (4,2,16) reproduces `trees.txt` byte for byte
  (`scratch/review_f021/trees_replay.txt`).
- The commit order is: preregistration 1884c13 (13:40:00), then run 39d856e (13:41:27), then checks d33d002
  (13:42:51). The g = 16 cell and the tree check are post hoc, and READING says so.

## Item 2 · Independent reimplementation: **PASS**
`scratch/review_f021/rev_impl.py` has no repo imports. It builds the cost in exact `Fraction`s straight from
Definition 2.1: λ_i = 2^{-(i+1)}, a_i = A_i/g, t = (2m+1)/(2g). It then puts all costs on their least common
denominator and asserts that the results are integers. It also implements:
- the leaf loss max_t min_j max_a;
- the minimax adaptive value A;
- the fixed-set value N;
- the (a)/(a′)/(b) classifier;
- the F020 optional-skip one-list reader;
- an empty-rule reader (the negative control).

|cell|A|N|optional|remainder share|census a/a′/b/none|repo|
|---|---|---|---|---|---|---|
|(4,2,4)|3/128|9/256|3/128|0|72/0/0/172|match|
|(4,2,8)|5/256|9/256|15/512|.625|120/0/0/532|match|
|(5,2,8)|21/1024|9/256|35/1024|.933|290/0/0/1245|match|
|(4,3,8)|5/512|7/512|7/512|1.00|300/0/0/1012|match|
|(3,2,8), (5,3,8), (4,2,2), (5,2,4)|–|–|–|1.00, .625, 0, 0|–|all match|

- In all 8 cells the empty-rule reader equals N. This negative control shows that the optional class adds something
  only through skips.
- A ≤ optional ≤ N in every cell.
- The census confirms that (a′) and (b) never occur, so D2 holds.

## Item 3 · Central claim ("same act, exact on coarse grids, threshold on fine grids"): **PASS with caveats**

**K = 2 cells: fully supported, and the check is complete.** With K = 2 an optimal tree has only two levels, so
printing two levels covers the whole tree. I printed every alternative's minimax value at every branch, not just the
argmin (`scratch/review_f021/tables_K2.txt`):
- At the root, x2 is the unique acceptable first read.
- In (4,2,8) and (5,2,8), x1 is unacceptable (value > A) at x2 ∈ {0, 1/8, 2/8}, and x1 is the only acceptable read
  at x2 ≥ 3/8. So every optimal tree skips x1 exactly when x2 ≤ 2/8, and the act is forced.
- In (4,2,4), x1 is unacceptable only at x2 = 0 (an exact skip) and required elsewhere.
- **Targeted test** (`attack.py`): add a single extra skip to the F020 optional class, "x1 may be passed over when its
  range on S is ≤ ρ". This closes the entire gap at
  - ρ = 2/8 in (4,2,8) and (5,2,8),
  - ρ = 4/16 in (4,2,16),
  - ρ = 1/8 in (3,2,8),
  and no smaller ρ does. So no other change of order contributes to the remainder.

**Caveat C1: the K = 3 cells use a different act.** READING's tree check covers only K = 2. Its remainder range
"63–100%" also includes (4,3,8) at 1.00 and (5,3,8) at .625.
- In those cells, a graded skip of x1 never closes the gap, for any ρ.
- A graded skip of **x2** does: ρ = 1/8 in (4,3,8) and 2/8 in (5,3,8) (`attack_k3.jsonl`).
- Three-level tables for (4,3,8) (`tables_438.txt`) show the structure. After x1 = 0 the subproblem is exactly
  (3,2,8) on (x2, x3, x4), with identical values. The binding branch is x1 = 0, x3 = 1/8, where x2 must be skipped.
- So the K = 3 remainder is the same act transported to the tail (F010's prefix-reader shape): read x1, then x3, and
  skip x2 when x3 is small. The claim survives, but only in this rescaled form, and READING does not state it.

**Caveat C2: "graded predictability" depends on how the act is described.** The same order change can also be
produced by passing over the *other* candidate. A targeted skip of x3 when its range is ≤ 5/8 closes the gap in
(3,2,8), (4,2,8) and (5,2,8), and ≤ 11/16 does so in (4,2,16) (`attack_k2coords.jsonl`). In K = 3, x4 at ≤ 5/8 does
it.
- A range of 5/8 is not "small". Calling the act "skip x1 because it is nearly predictable" rather than "skip x3
  because x2 is large" is a choice of list order, not something the computation shows.
- READING item 3 says "the whole adaptive gain is *graded predictability*", tied to Corollary 2.8. That must be
  marked as an interpretation.
- What was shown is narrower: the fine-grid remainder is one branch-dependent binary choice, and the reading with the
  smallest range threshold is the x1 / small-range one.

**Caveat C3: the threshold is not unique.** In (3,2,8) both x1 and x3 are acceptable at x2 = 2/8. The skip is forced
only at x2 = 1/8, so "if x2 ≤ 2/8, skip x1" describes one optimal tree among several. Report the smallest closing ρ,
or the forced set, instead. The "x1 skipped iff x2 ≤ ~1/4" summary in the d33d002 commit message has the same issue.
In value terms the cut is < 1/4 at g = 4 (x2 = 1/4 must read x1) but includes 1/4 at g = 8.

## Item 4 · Integer scaling: **PASS**; midpoint-t disclosure: **PARTIAL**

**Scaling.** C(a,j,m) = Σ_{i≤j} 2^{n−i}·pos(2A_i − 2m − 1) + Σ_{i>j} 2^{n−i}·pos(2m + 1 − 2A_i) with scale
2^{n+1}·2g. This equals the Fraction cost exactly, because λ_i·(A_i/g − t) = 2^{n−i}(2A_i − 2m − 1)/(2^{n+1}·2g).
- My independently computed least common denominator equals 2^{n+1}·2g in every cell I ran (128 to 1024).
- My Fraction-based values match the repo's integer values in all 8 cells.

**Midpoint disclosure.** The preregistration discloses t ∈ midpoints, and READING calls the model "a coarsening of
F010, not F010". What is not disclosed is that the headline numbers depend on that choice. I reran with t on all
multiples of 1/(2g) and of 1/(4g), endpoints included (`tsens.jsonl`, `tsens2.jsonl`):
- **The qualitative pattern survives:** remainder 0 at g ≤ 4, positive at g = 8.
- **The g = 8 remainder shares fall** from .625–1.00 to **.50–.58**: (3,2,8) .5; (4,2,8) .5; (5,2,8) .58 / .5;
  (4,3,8) .5; (5,3,8) .5.
- **D3 (≥ 50%) then holds only at the boundary.**
- The smallest closing threshold for x1 at g = 8 moves from 2/8 to 1/8 under the 1/(4g) grid.
- (3,2,4) and (4,3,4) acquire gaps (A < N) with remainder 0. So D1's two failures are themselves midpoint artefacts.
- At the 1/(4g) grid, A(4,2,8) = 7/256, which is 95% of F(4,2), against 68% with midpoints. Most of the shortfall
  against F is therefore due to the t restriction, which agrees with READING's own explanation.

This **strengthens** READING's conclusion that the shares are not an invariant: they move with the t grid as well as
the input grid. But the numbers "63–100%" and "threshold stays near 1/4 in value" must be qualified as specific to
midpoint t.

Other controls I checked against the manuscript's formulas (U(m) = (2^m − 1)/(2(3·2^m − 2)) and F from equation
Fclosed):
- N at g = 8 is 87.5–93.75% of 2^{-K}U(n−K).
- A at g = 8 is 67.7–78.1% of F(n,K).
- The Brier score of .267 recomputes correctly.

## Item 5 · Prior-art wording: **PARTIAL**
- **The wording is modest and correct.** Item 2 is titled "known framing, not our hypothesis". The added contribution
  is limited to "the exact (a)/(c) boundary moves with the resolution of the domain". The "shares as invariant" next
  step is withdrawn.
- **The citation pointer is wrong.** READING says adaptive submodularity and the adaptivity-gap literature are
  "already listed in research/foundations/H1/F010_NOVELTY.md".
  - F010_NOVELTY.md lists adaptivity-gap papers (Dean–Goemans–Vondrák, stochastic probing).
  - It has **no** adaptive-submodularity entry.
  - Its only "Howard" is DeVore–Howard–Micchelli 1989 (nonlinear widths), not Howard's 1966 value-of-information
    paper.
  - The Howard-1966 / adaptive-submodularity sentence appears in F019_REV3_DESIGN.md:178, also without a source
    read.
  - Howard 1966 must be marked as cited from memory, and the pointer corrected.
- **Process note.** The run-commit wording of item 2 ("as a hypothesis") was replaced in d33d002 rather than struck
  through. Git keeps the history, but the owner's rule 6 asks for corrections on the record in the file itself.
- **Overclaims beyond item 2:**
  - Item 3, "the whole adaptive gain is graded predictability" (see C2).
  - Item 1, "the same act" stated without the K = 3 qualification (see C1).

## Required corrections
1. **K = 3 (C1).** In "What it means" item 1 and the checks section, state that in (4,3,8) and (5,3,8) the remainder
   comes from the same act on the tail: after x1, read x3 and skip x2 when x3 is small. Skipping x1 does not explain
   it. Cite the targeted test.
2. **Interpretation (C2).** Mark item 3 ("whole adaptive gain is graded predictability") as an interpretation. Add
   that the same order change is equally produced by a graded skip of x3 (range ≤ 5/8), so the "predictability"
   label depends on the list order.
3. **Threshold (C3).** Replace "if x2 ≤ 2/8, skip x1" for (3,2,8) with the forced set (x2 = 1/8, ties at 2/8), or
   with the smallest closing ρ.
4. **Midpoint dependence.** Add that with t on multiples of 1/(2g) or 1/(4g) the g = 8 shares are .50–.58, the
   closing threshold is 1/8, and (3,2,4) and (4,3,4) have gaps. Qualify "63–100%", "near 1/4" and the D1/D3 scoring
   as midpoint-specific.
5. **Prior-art pointer.** Correct it: adaptive submodularity and Howard 1966 are not in F010_NOVELTY.md, and both are
   cited from memory.
6. **The two-level caveat.** "Only two levels were printed; other changes of order are not excluded" can be replaced
   with: complete for K = 2; for K = 3, three levels and the targeted test exclude other order changes.

## Reviewer artefacts (scratch/review_f021/)
- `replay.jsonl`, `trees_replay.txt`: the replay.
- `rev_impl.py`, `rev_impl.jsonl`: the reimplementation.
- `attack.py`, `attack.jsonl`, `attack_k3.py`, `attack_k3.jsonl`, `attack_k2coords.py`, `attack_k2coords.jsonl`,
  `targ.py`: the graded and targeted skip tests.
- `tables.py`, `tables_K2.txt`, `tables_438.txt`: full alternative-value tables.
- `tsens.py`, `tsens.jsonl`, `tsens2.py`, `tsens2.jsonl`: t-grid sensitivity.

## Addendum: two further checks (`checks_ab.py`, `checks_ab.jsonl`)
- **Entrywise cost check.** This compares the repo's `C/scale` with my Fraction cost, entry by entry. It found 0
  mismatches in 19,800 entries for (n,g) = (4,8), in 61,776 for (5,8) and in 560 for (3,4). The scaling is
  confirmed directly. Item 4 is unchanged: PASS.
- **Does the graded threshold shrink to one grid step?** No. I ran (4,2,16) with t on multiples of 1/32. There,
  A = 7/256, N = 19/512, the optional value is 9/256 and the remainder share is .80. The smallest x1 threshold that
  closes the gap is **3/16**, not 1/16.
  - Together with 1/8 at g = 8 (t on 1/(4g)), this means the threshold stays at a positive value as the grid refines.
  - So the skip on fine grids is a genuinely graded one, not an exact skip shrinking with the grid.
  - This supports READING's "same act" reading. I did not check it against Lemma R2's threshold in the manuscript.
  - It also shows again that the share is not stable: .667 at g = 16 with midpoints, .80 with t on 1/32.
