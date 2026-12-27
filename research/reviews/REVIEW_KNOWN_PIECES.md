# Review of KNOWN_PIECES (27 December 2026)
Own code and logs: [results/PIECES_review](../../results/PIECES_review/).

|point|result|evidence|
|---|---|---|
|1 Replay|PASS|Four outputs identical, two hash seeds. Other seeds: thresholds .187 to .195, .006, .0016; "works" at 30%: .60 to .85 (40 worlds each).|
|2 Theorem 1|PASS, wording PARTIAL|True by composition, if "work" means a class of questions. It gives D >= saving: *at least* as hard, *proof included*. (ii) is no exception: over the whole batch, being told r also saves at most D. Missing: unproved links with checkable answers.|
|3 Theorem 2|PASS only if steps start at places already reached; else **FAIL**|Exhaustive best play, 6,378 tiny questions: no violation. Knowing d is harmless. **Counterexample if the goal, known by name, may be looked up too** (forward reading, bare names): search one part from the start, the other from the goal, until a name coincides. 1,000 symbols, d = 10, g > G: 1,892 steps; "proved least" 53,783; memory 363,736. Factor 192, allowed 12. The Limits exclude only *backward* reading; 3(b) itself looks up unreached places.|
|3 Tree solver|PARTIAL|Allowed, not best: worse than the optimum in 1,202 of 6,378, up to 1.56 times. It sees one new place per step, so the 9,602 cases could not fail: they test the code, not the theorem.|
|3 Corollary 2b|PASS for g >= G|"Still grows" is weaker. If all b operations commute, G/g = d/b: it holds only up to d = b.|
|4 Theorem 3|PASS as arithmetic|Own thresholds .191, .0061, .0016. But c is there the cost of a *false* link (31 at every depth, not growing "like the sum"), M that of worlds where the link *holds*. True links cost 33, 48, 78. Exact: c_F/(M_T - c_T + c_F). Depth 9 is capped by the 14 symbols; with 60: .00012.|
|4 "About M/c candidates"|**FAIL**|Independent candidates of equal chance: try all or none. One right among 100, present with chance .5, M/c = 150: try none. Surely present: lists up to 2M/c pay.|
|4 Finder|saving bound PASS, "only if" **FAIL**|If the right link may be missing (chance .1, L = 100, M = 500 = 5cL), only the finder makes looking pay: 451 against 500.|
|5 Table of parts|numbers PASS, reading **FAIL**|See below.|
|5 "Trying all orders"|**FAIL**|Assumes one successful word; many orders succeed. Counted on five rows: 1.3 to 2.0 times too high.|
|6 Link true at 70%|PASS for this build|Not caused by short walks: goals by lot give .74 to .81. But it belongs to 3 operations per part and 3 parts: 2 operations .28, 10 parts .31. At 60% the fallback gains little: +4 ± 3, +83 ± 27, +123 ± 38 steps.|
|7 BOXES|PARTIAL|Pieces 0 of 8, form 0 of 8, both 7 of 8: right. "Neither" is 0 of **4**. Omitted correction: the sentence also pointed to the notes; form and pointer were not separated.|
|7 Test in section 1|**FAIL**|"Only both enough" also occurs when both pieces are missing *information* (hinge in CLUES_TOGETHER). Check whether the pieces settle the answer.|

**Point 5.** Rivals that see the parts but never find out who touches what (steps):

|parts x operations, depth|memory, bare names|finding + parts|best-first by parts right|keep only new symbols|
|---|---|---|---|---|
|3 x 4, 3|563|44|34|22|
|2 x 3, 8|32,472|155|566|539|
|3 x 4, 9|3,055,706|178|**908**|1,169|
|6 x 3, 24|not run|481|31,138|14,628|

At depth 9 *seeing* the parts saves a factor 3,400, the link a further 5. The link's own share is 3.5 to 30 from depth 8 on, more with more parts; at depth 3 it costs more than it saves.

## Verdict
**Theorems 1 to 3: established with caveats** (2: steps only from reached places, g >= G for 2b; 3: separate costs, false links show themselves). **Not established: the conclusion of section 3 and what section 5 builds on it.** Most of the saving comes from visible parts without the link; and with the goal known by name, the cut saves dramatically without visible parts.

Not checked: X1, X1c, E001, novelty.

## Sentences to change
1. "yes, dramatically, but only by links that make partial success visible": withdraw.
2. "With the same operations and bare names the cut is worth at most 2b": false as written; the note's own output has 370 with at most 9 operations (g < G).
3. "no solver, whatever links it knows": add "that steps only from reached places".
4. "as long as the world still grows": "while g >= G".
5. "Checked: 9,602 questions": could not fail.
6. "just as hard to find": "finding *and proving* it costs at least the saving".
7. "About M/c candidates may be tried": withdraw.
8. "A finder decides only if": add "if the right link is surely in the list".
9. "a test that tells them apart", "neither 0": correct as above.
10. "trying all orders": mark as an upper estimate.
