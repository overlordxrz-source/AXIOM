# Review of Astra's tree world ("Routes from comparisons"), 2026-12-24

Reviewed: [the section "A world decided on paper first"](../external/2026-12-24_ASTRA_EXTEND1_REVIEW.md). Independent reviewer, own code only. Exploratory, nothing registered.
Scripts (temporary folder, not in the repository): `/private/tmp/claude-501/s/578582102183/scratchpad/tree_world/`, named in brackets below.
Words: *probe* = ask for one neighbour. *Tie category* = the turn that means "tied". *Proved* = argument given here; *exact* = full computation; *simulated* = random trials; *searched* = best or worst case found, not proved.

**Verdict.** I could not refute the section. Its probe bound and its control are correct as upper limits, and neither is tight. Three things to change: (1) the six assignments are only three routes; (2) the 2^b rule is far too generous here, 8 bits cannot give 100%, at least 13 are needed; (3) the world measures retained information and says nothing about inventing a representation.

## 1. The probe bound: valid, about 3 times too high

| Point attacked | Finding | Status |
|---|---|---|
| Disconnected simulation, adaptivity, randomness | Holds. The tree looks the same from every node, so before contact every remaining target gives the same replies. A random explorer is a mixture of fixed ones. | proved |
| Same, without assuming it | A game solver that tracks the solver's belief over all adaptive policies equals "best fixed exploration + 1 blind guess" at depth 1 (q ≤ 3), depth 2 (q ≤ 7), depth 3 (q ≤ 5), and never exceeds the formula. Example, depth 2, q = 4: true optimum 5 of 9, formula 9 of 9. [exact.py] | exact |
| Handle equality, cancellation, backtracking | Each pair of seen nodes fixes one reduced route; going back adds no node. | proved |
| Virtual colour 0 | Only removes one first edge. The 3^16 targets stay different and equally likely. | proved |
| Uniform, independent turns | Below, tied and above each hold 3 of the 9 level pairs, and the 16 pairs share no item. | proved |
| Final blind submission | Adds at most one target. | proved |

- **Size at q = 1,000.** Formula 0.583%. Tighter ceiling 0.259% (at most 111,457 routes covered: only node pairs whose depths add to 16 count, and levels grow at most threefold) [bits.py; proved, evaluated numerically]. Best exploration found: 82,377 routes, 0.191%, recounted by listing every covered route [big.py, contact.py].
- **Condition on the simulator.** Handles must be random. Numbering nodes in order of creation while building the true route first would leak it.

## 2. Retained bits

- **The factor 2^b is right** (union over messages; the cues come after practice) for at most 2^b different messages. In a toy (4 items, no probes, tie category known) one bit gives exactly the factor 2; for 2 to 5 bits the best found is below 2^b (3.67, 5.67, 7.30, 8.30) [toy.py; b = 1 exact, the rest searched].
- **It is not tight at q = 1,000.** It ignores that the message is written before the pairing is known. Take two tests on the same field whose pairings share no pair, with different tie categories. The message must cover both, so b ≥ H(both routes) − 2 log2(111,458) = 45.9 − 33.5 = 12.4 [info.py, bits.py; proved, entropy by enumeration].
- **Practice never shows the tie category.** The stored categories are independent of it. So even the full table without test probes succeeds at most 1/3 of the time. The table is sufficient only together with about 32 test probes.

| Goal at q = 1,000 test probes | Lower bound (whole bits) | Best construction found |
|---|---|---|
| 100%, every field and pairing | **13** (the 2^b rule alone, with the tighter ceiling: 9; with Astra's: 8) | **40**: leave out 7 items, search their turns from both ends. Worst case found 930 probes (searched, not proved). Leaving out 6: 42 bits, worst found 525. Leaving out 8 broke the limit (1,165). |
| 50% on average | **8** (with Astra's ceiling: 7) | **about 29 to 30**: one bit per item ("is it category 0?") for 29 or 30 items. 51.5% ± 1.8 and 53.1% ± 1.8 (800 trials each). 28 bits: 47.1% ± 1.9. |

- Full table: 50.7, so 51 bits. Storing only *which items belong together*, without names: 48.1, so 49 bits, at most 18 routes to check, 288 probes (counted, not simulated).
- Also tried: exact categories for some items (18 items, 29 bits: 45.0% ± 1.9; 20 items, 32 bits: 71.3% ± 1.7; 700 trials each) and error-correcting codes (20 bits: 14%; 24 bits: 25% to 27%; 150 trials each) [avg2.py, avg3.py].
- **What the numbers show.** The full table is not minimal. Which relation is worth keeping depends on the memory: near 29 bits a coarse bit for many items did better than exact categories for few, at 32 bits it did not. **What they do not show:** the minimum. Between 13 and 40, and between 8 and 29, nothing is decided. They hold for this generator, this q and 32 items only.

## 3. The control: 320 is a valid ceiling, 256 is enough

- 224 + 96 = 320 is right as a limit and success is exact, since a tree has one reduced route. Own simulator, 3,000 fields: success 100%, never more than 272 probes in total [control.py].
- **Only three routes exist.** Reversing the levels and swapping below with above changes no turn (all 54 cases checked). Only the tie category matters. Rule: equal categories give the tie category; otherwise, if the first item is not in the tie category, its own category; if it is, the third one.
- **Cheaper rival.** Check two routes, submit the third unchecked: at most 224 + 32 = **256**. With early stopping in practice: mean 207, largest seen 245, success 100% on 3,000 fields.
- One practice puzzle needs 28 probes for certainty in the worst case (exact, depth 4) [exact2.py], so 224 cannot fall if each puzzle must be solved for sure on its own. Whether skipping a puzzle can pay is not settled.
- Negative control: with new levels at test, success was 0 of 3,000 and all 320 probes were spent.

## 4. What this world can decide

- **It can decide** whether a learner carries field information through a channel, how much at least, and how close it comes to known hand-made codes.
- **Representation discovery: no.** The category *is* the turn seen in practice; nothing has to be constructed. A small table of category pairs solves the rest.
- **HRLR: no.** One domain, one relation, no link between domains. **Vagalinski Conjecture: no evidence either way.** The shared order is planted by the generator, so any "invariant" found holds by construction, which the owner's rule excludes. I see no small change to this generator that repairs that; it would need problems whose common structure nobody put in.
- **Smallest useful change (narrower question):** cap the memory hard, at 20, 24 and 28 bits, and do not tell the learner about levels. Bar: beat the best hand code at the same cap on fresh fields (now 14%, 25% to 27%, 47%; remeasure with more trials first). This asks whether a learner finds a better *compressed* relation than we did. It is still planted, and a pass would not show invention. If the cap cannot be enforced (weights, caches, logs), do not run it.
