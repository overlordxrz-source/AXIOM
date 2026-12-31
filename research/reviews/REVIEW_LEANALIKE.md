# Review of LEANALIKE (1 January 2027)
Fresh reviewer, commit 9bb9f2ba. No existing file changed. Programs and logs: `experiments/LEANALIKE_REVIEW/`.

**Verdict: stands with caveats.** The proof is sound and the four statements are what the note says. The checker can still be fooled, the guard is weak, and the last README sentence goes too far.

## Blind reading (written before anything but the two statement files, comments removed)
A world is n bits, a question is any yes/no table on the 2^n worlds, a representation is any permutation s of the worlds. Cost = single bits asked, summed over all worlds. *Cheapest* = reaches the least sum over all permutations and trees.
- **SameIdea** says only: the answer tables f∘s and f∘r are equal after reordering and flipping bits. The renaming q is forced (q = r p s⁻¹). No price or tree occurs in it.
- **AllBestAlike:** for every n and f, any two cheapest representations have the same table up to order and flips.
- **AlikeIsBest:** what is alike to a cheapest one is cheapest (the easy direction).
- **BestExists:** every f, constants and n = 0 included, has a cheapest one.
- **NotAllAlike:** at least one n, f, cheapest s and some r are not alike. One example, nothing on how common that is.

## Points
1. **Order of commits, rerun: PASS.** AlikeSpec came in at f3f3c68f without a proof and is unchanged, as is Spec. The four minutes between the commits show the order of the commits, not that no proof was tried before. check.py: exit 0, every line as recorded. The kept check_1.log shows that one control first failed for the wrong reason and was rewritten.
2. **Match with Theorem 2, D = 1: PASS.** It is the statement as corrected by the earlier review, and stricter (the whole answer may not be swapped). SameIdea is not empty. Own brute force, every question and every permutation for n = 1, 2, 3, and all tables for n = 4:

|n|ideas among ALL representations, by number of yes worlds 0, 1, 2, …|among the cheapest|
|---|---|---|
|1|1 1 1|1 always|
|2|1 1 2 1 1|1 always|
|3|1 1 3 3 6 3 3 1 1|1 always|
|4|1 1 4 6 19 27 50 56 74 56 50 27 19 6 4 1 1|1 always|

   - Same price does not make two representations alike: n = 3, 4 yes worlds, price 16 has 2 ideas and price 20 has 2. For n = 4, 8 yes worlds, price 48 has 25.
   - Cheapest ones are 3,456 of 40,320 (n = 3, 4 yes worlds), and .0006 of all for n = 4, 8 yes worlds.
   - **D = 1 hangs on the meaning of "same".** If q must be affine, as in the Setting of the note, n = 3 gives 8, 10, 16, 18, 4 (plane), 8 (no plane) ideas for 0, 1, 2, 3, 4, 4 yes worlds. The README names this as open; it should give these numbers or the reason.
   - For 0, 1, 2^n − 1 and 2^n yes worlds all representations are alike, so there the theorem says nothing.
3. **Stronger statements: PARTIAL.** Two are true and missing.
   - *Across questions:* if f and g have equally many yes worlds, a cheapest table of f is a cheapest table of g, turned. This is what "the build plays no part" needs. AlikeProof has it inside (`one_look`) but does not state it. I proved it in Lean (`across` in Extra.lean, three standard axioms).
   - *General guard:* NotAllAlike is one example. True: for **every** question with 2 ≤ m ≤ 2^n − 2 yes worlds some representation is not alike to a cheapest one. Proof on paper: turns keep the number of neighbouring yes pairs. For m ≤ 2^(n−1) take m worlds of even parity (no such pair), or m worlds with two neighbours among them; for larger m use the no worlds. Agrees with the table; not proved in Lean. So the one example hides nothing bad, but it does not show that.
4. **Checker: FAIL as a guard, with no effect on this proof.** `attack/views/AlikeProof.lean` states all_best_alike as "True or AllBestAlike", never proves AllBestAlike, and **passes everything: exit 0, "PROVED, each theorem of the fixed type", replay fine, all controls refused** (attack.log). The trick: AlikeTypes.lean is Lean text read *after* the proof file, so a `macro_rules` there gives `run_meta` another meaning. Types.lean has the same weakness. Audit.lean has no `example : AllBestAlike := all_best_alike` either (it could be bent the same way). *Repair, tested on both:* `Compare.lean` imports only Lean and loads the finished proof as data; it accepts the real proof and refuses the attacked one. The real proof contains no macro, notation or added declaration, and passes Compare. A proof file could still write to disk while it is built; I did not try that.
   **Wrong versions: PASS.** All four new wrong statements are really false, proved in Lean (`w1` to `w4`). For the flip control, all_best_alike is false, but the refusal shown comes earlier, at helper lemmas, so it says little. The fifth is a test of names, not a false statement.
5. **README: PARTIAL.**
   - Rows of the table: justified. The note "one representation is not alike to it" is right.
   - "The build of a question plays no part (only the number of yes worlds does)": **true, but not from the four statements**; it needs `across`. It is also nearly built in: with every permutation allowed, two questions with equally many yes worlds have the very same set of tables.
   - "With xor views only, there often are several ideas": supported by the count (D above 1 in 6 of 12 kinds for n = 4, 169 of 188 for n = 5).
   - "So VC's first half has content only once the allowed representations are named": **not justified; withdraw.** (a) It does not follow from one price rule. With every renaming allowed but the *worst* world as the price, there are again several ideas: 3 of 3 for n = 3 with 3 yes worlds, and more below. (b) N = 1 is itself an answer to "how many best ways". (c) Ways to *ask* stay several: the one best table has 2 cheapest trees for n = 2 with 1 yes world, 6 for n = 3. (d) Nothing here covers several questions at once, unequal worlds or prices, or more than two answers.
   - Small: EXPERIMENTS.jsonl still has status "not run" beside "Proved".

Ideas among the cheapest under the worst-case price (`worst.log`), "cheapest of all", by yes worlds:
```
2 {0: '1 of 1', 1: '1 of 1', 2: '1 of 2', 3: '1 of 1', 4: '1 of 1'}
3 {0: '1 of 1', 1: '1 of 1', 2: '1 of 3', 3: '3 of 3', 4: '1 of 6', 5: '3 of 3', 6: '1 of 3', 7: '1 of 1', 8: '1 of 1'}
4 {0: '1 of 1', 1: '1 of 1', 2: '1 of 4', 3: '6 of 6', 4: '1 of 19', 5: '27 of 27', 6: '10 of 50', 7: '56 of 56', 8: '1 of 74', 9: '56 of 56', 10: '10 of 50', 11: '27 of 27', 12: '1 of 19', 13: '6 of 6', 14: '1 of 4', 15: '1 of 1', 16: '1 of 1'}
```

## Strongest fair sentence
"Proved in Lean: for one yes/no question on n yes/no things, all 2^n worlds counted equally, price = average number of things asked, and every permutation of the worlds allowed as a representation, there is exactly one cheapest representation up to reordering and flipping the things and permuting worlds with the same answer. Which one it is depends only on the number of yes worlds (this last part: Lean proof by the reviewer, not among the statements fixed beforehand)."

**May not be said:** that problems in general have one best representation; that there is one best way to ask; that this holds for xor views, for a worst-case price, or for a stricter "same idea"; that structure never matters; that it supports VC, or shows VC's first half to be empty; that the checker cannot be fooled.

## Not checked
n above 4 by brute force; the general guard in Lean; the xor counts (taken from the note and its review); Lean's own kernel and exporter; attacks through files written during the build; novelty.
