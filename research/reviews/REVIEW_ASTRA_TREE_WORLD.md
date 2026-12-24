# Review of Astra's tree world ("Routes from comparisons"), 2026-12-24

**Status: COMPLETE.** The first author was cut off; a second reviewer reran the scripts, re-derived the three main claims by hand and corrected the text. Changes are listed in section 6.
Reviewed: [the section "A world decided on paper first"](../external/2026-12-24_ASTRA_EXTEND1_REVIEW.md). Own code only. Exploratory, nothing registered.
Scripts: `/private/tmp/claude-501/s/578582102183/scratchpad/tree_world/`, outputs in its subfolder `rerun/`. That is a temporary folder, not in the repository, and it can be cleared.
Words: *probe* = ask for one neighbour. *Tie category* = the turn that means "tied". *Proved* = argument given here; *exact* = full computation; *simulated* = random trials; *searched* = worst or best case found, not proved.

**Verdict.** I could not refute the section. Its probe bound and its control are correct as upper limits, and neither is tight. Three things to change: (1) the six assignments give at most three routes; (2) the 2^b rule is far too generous here: 8 bits cannot give 100%, at least **14** are needed for true 100% (the draft's 13 is also valid); (3) the world measures retained information and says nothing about inventing a representation.

## 1. The probe bound: valid, between 2.25 and 3.05 times too high

**Derivation by hand (proved).** Before the two sides touch, every reply is the same for all targets still possible, because the tree looks alike from every node and handles are random. So a fixed explorer sees one fixed pair of node sets, with a+1 and b+1 nodes, a+b ≤ q. A node from each side fixes one reduced route, so at most (a+1)(b+1) ≤ floor((q+2)²/4) targets cause contact. Without contact the final submission is one fixed route: +1. A random explorer is a mixture of fixed ones. The 16 turns are independent and uniform, because below, tied and above each hold 3 of the 9 level pairs and the 16 pairs share no item. So the 3^16 routes are equally likely.

| Attack | Finding | Status |
|---|---|---|
| Adaptivity | A game solver over all adaptive policies equals "best fixed exploration + 1 blind guess" at depth 1 (q ≤ 3), depth 2 (q ≤ 7), depth 3 (q ≤ 5), and never exceeds the formula. Depth 2, q = 4: true optimum 5 of 9, formula 9 of 9. [exact.py] | exact |
| Backtracking, cancellation, handle equality | Going back adds no node; each pair of nodes still fixes one route. | proved |
| Virtual colour 0 | Only removes one first edge; the targets stay different and equally likely. | proved |

- **Size at q = 1,000.** Formula 251,002 / 3^16 = 0.583%. Tighter ceiling 0.259%: at most 111,456 routes covered plus one guess. Reason: explored sets are connected to their roots, so any contact implies one between two nodes on the route itself, whose depths add to 16; levels grow at most threefold (fourfold at the goal's first step). [bits.py; proved, evaluated numerically]
- Best exploration found: 82,377 routes, 0.191%, recounted by listing every covered route. [big.py, contact.py; searched]
- **Condition on the simulator.** Handles must be random. Numbering nodes in order of creation while building the true route first would leak it. The bound is for a solver with no practice information.

## 2. Retained bits

- **The factor 2^b is right** (union over at most 2^b messages, written before the cues come). In a toy (4 items, no probes, tie category known, so the factor cannot pass 9) one bit gives exactly 2; for 2 to 5 bits the best found is 3.67, 5.67, 7.30, 8.30. [toy.py; b = 1 exact, the rest searched]
- **Practice never shows the tie category (proved).** Practice shows a category table; given any assignment of outcomes to turns, all 3^32 tables are equally likely. So the table is independent of the tie category.
- **Lower bound of 14 bits for 100% (proved, with an exact count).**
  1. Fix the practice order, the handles and the solver's random seed, the same in both fields below; true 100% must hold for every such choice. The message then depends on the table alone. Fix a table. It fits a field with tie category 0 and a field with tie category 1. Practice looks the same in both, so the message is the same.
  2. For one message and one test pairing the solver can win at most K = 111,457 routes, whatever the tie category is.
  3. Take two possible tests, pairing P1 in the first field and P2 in the second, sharing no pair. All route pairs that can occur must fit: number of pairs ≤ 2^b · K².
  4. With pairings that form cycles of 8, 6, 6, 6 and 6 items there are 3,553 · 461⁴ = 2^47.19 different route pairs. So b ≥ 47.19 − 33.53 = 13.66, that is 14. [rv_support.py, rv_direct.py]
- **The earlier 13** used entropy in place of the count: 45.92 − 33.53 = 12.38 [info.py, bits.py]. It is valid and remains the better guide for scores just under 100%: the count needs true 100% on every field, while entropy weakens only gradually with rare failures. But its wording ("two tests on the same field with different tie categories") was wrong, since one field has one tie category. With the same tie category in both tests, entropy gives only 9 bits and counting 11.
- Toy control: the same counting asks for 6 bits where the 2^b rule asks for 4. The search reaches 100% at 6 bits and did not at 5.
- Without test probes even the full table succeeds about 1/3 of the time (above 1/3 by less than 10^-10). It suffices together with at most 32 test probes.

| Goal at q = 1,000 test probes | Lower bound (whole bits) | Best construction found |
|---|---|---|
| 100%, every field and pairing | **14** (2^b rule alone: 9 with the tighter ceiling, 8 with Astra's) | **40, a candidate only:** leave out 7 items, search their turns from both ends. Worst case found 930 probes, the maximum in 4 of 4 runs of the strongest search; other searches stopped at 735 to 910 (searched, not proved). Leaving out 6: 42 bits, worst found 525. Leaving out 8 broke the limit (1,165). |
| 50% on average | **8** (7 with Astra's ceiling) | **27:** say which category is the most common, then one bit for each of 25 items ("is it that one?"). 52.5% ± 1.8. The same with 26 items, 28 bits: 56.0% ± 1.8 (800 trials each, two seeds). 26 bits was not tried. |

- Upper bounds that hold by argument: full table 50.7, so **51 bits**. Storing only *which items belong together*, without names: 48.1, so 49 bits, at most 18 routes, 288 probes. The same for 31 items with one left out: 46.55, so **47 bits**, at most 54 routes, 864 probes. The true route was among the candidates in 3,000 of 3,000 random fields for both. [rv_check.py, rv_47.py]
- **Other codes, by size** (one bit per item means "is it category 0?"; *common* means the code in the table) [avg2.py, avg3.py]:

| Bits | Common-category code | Others tried |
|---|---|---|
| 20 | 18.0% ± 1.9 | error-correcting 13.3% ± 2.8 |
| 24 | 34.3% ± 2.4 | eight error-correcting layouts, 18.7% to 32.7% (± 3.2 to 3.8) |
| 28 | 56.0% ± 1.8 | one bit each for 28 items 46.3% ± 2.5 |
| 29 | 60.8% ± 2.4 | one bit each for 29 items 49.6% ± 1.8; exact categories for 18 items 42.3% ± 2.6 |
| 32 | 71.5% ± 2.3 | exact categories for 20 items 71.7% ± 2.4; one bit each for 32 items 63.1% ± 2.6 |

- Trials: 150 for error-correcting codes, 350 to 800 for the rest.
- **What the numbers show.** The full table is not minimal (47 bits suffice). At 29 bits a coarse bit for many items did better than exact categories for few; at 32 bits the two are level. **What they do not show:** the minimum. Between 14 and 40, and between 8 and 27, nothing is decided. An untried simple code beat the draft's best within minutes, so the best codes here are weak evidence about the limit. All of it holds for this generator, this q and 32 items only.

## 3. The control: 320 is a valid ceiling, 256 is enough

- 224 + 96 = 320 is right as a limit, and success is exact, since a tree has one reduced route. Own simulator, 3,000 fields: success 100%, never more than 272 probes in total. [control.py]
- **At most three routes (proved).** The reference has level 1, so an item's category is the turn for "its level against 1". Equal categories: the turn is the tie category. First item not tied with the reference: comparing it with any different level gives the same sign, so the turn is its own category. First item tied with the reference: the turn is the one that is neither the tie category nor the second item's. Only the tie category is unknown, so there are three cases. All 54 combinations agree. [info.py]
- The three routes can coincide only with probability about 10^-10; that makes checking cheaper, never dearer.
- **Cheaper rival (proved).** Check two routes, 16 probes each, submit the third unchecked: at most 224 + 32 = **256**. With early stopping: mean 207, largest seen 245, success 100% on 3,000 fields.
- 256 suffices; it is not shown to be the least. One practice puzzle alone needs 28 probes for certainty in the worst case (exact, depth 4) [exact2.py], so 224 cannot fall if each puzzle must be solved for sure on its own. Whether skipping a puzzle can pay is not settled.
- Negative control: with new levels at test, success was 0 of 3,000 and all 320 probes were spent.

## 4. What "smallest sufficient relational structure" would mean here

1. It is the least number of retained bits, b*(q, success), from which the test can still be solved. It belongs to a probe budget and a success rate, not to the world alone.
2. The comparison rule is public. What must be retained is information about how the 32 items group; the bound counts bits and does not fix their form; the tie category cannot be retained and must be found at the test.
3. At q = 1,000 and 100%: 14 ≤ b* ≤ 47 by argument, and b* ≤ 40 if the searched worst case of 930 holds. The table of 51 bits is sufficient but not smallest.
4. More probes can only lower the bits needed, so the smallest structure is a trade-off curve. No single object has been shown to be "the" structure.
5. A learner at 100% below 40 bits would beat our best code; a measured score near 100% well below 13 bits would be a reason to look for a leak.

## 5. What this world can decide

- **It can decide** whether a learner carries field information through a channel, how much at least, and how close it comes to known hand-made codes.
- **Representation discovery: no.** The category *is* the turn seen in practice; nothing has to be constructed. A small table of category pairs solves the rest.
- **HRLR: no.** One domain, one relation, no link between domains. **Vagalinski Conjecture: no evidence either way.** The shared order is planted by the generator, so any "invariant" found holds by construction, which the owner's rule excludes. I see no small change to this generator that repairs that; it would need problems whose common structure nobody put in.
- **Smallest useful change (narrower question):** cap the memory hard, at 20, 24 and 28 bits, and do not tell the learner about levels. Bar: beat the best hand code at the same cap on fresh fields (now about 18%, 34%, 56%; search for better codes and remeasure first). It is still planted, and a pass would not show invention. If the cap cannot be enforced (weights, caches, logs), do not run it.

## 6. Record of this completion

- **Before:** only `exact.py` had a saved output. Now every figure above has one in `rerun/`, or is arithmetic shown here.
- **Withdrawn from the draft:** "about 3 times too high" (proved is 2.25; 3.05 is against the best found); "only three routes" (at most three); the wording of the 13-bit argument; 13 as the best lower bound (now 14); "at 32 bits a coarse bit did not do better" as a sign that the useful relation changes with memory (the common-category code is level there); 49 bits as the best proved size (now 47); 29 to 30 bits as the best for 50% (now 27).
- **Replaced, because the draft's run had no saved output:** 51.5% (29 bits), 53.1% (30), 47.1% (28), 45.0% (18 items), 71.3% (20 items), 14% (20-bit code). The reruns agree within error. **Layouts not recorded:** 25% to 27% for 24-bit codes. Of eight layouts I tried, two gave 24.0% and 24.7%, one 32.7%, five 18.7% to 23.3%.
- **Proved:** the probe bound, the tighter ceiling (numerical evaluation), at most three routes, 256 probes, 14 bits (with an exact count), 47, 49 and 51 bits. **Recomputed exactly:** the small games, the 82,377 routes, 28 probes, the 54 cases, the route-pair counts. The function behind the 930 agreed with plain enumeration in 120 of 120 random cases [rv_check.py]. **Measured:** all percentages with ±. **Searched only:** 930, 525, 1,165, and the best codes. **Assumed:** random handles, no timing leak, an honest count of all retained bits.
- **Limits:** the second reviewer started from the first one's scripts, so this is a check, not a second build from nothing. The new 14-bit bound has not been seen by a third person.
