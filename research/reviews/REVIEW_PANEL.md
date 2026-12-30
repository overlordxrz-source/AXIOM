# PANEL independent review

**Verdict — established as stated** for §§1–3 of research/foundations/H1/PANEL.md and the four fixed-table replays in results/PANEL/REVIEW_PACKET.md. Independent agent review. No proof or count discrepancy found. The deliberately flawed calibration failed on the three-row ring below.

## Replay

Forecast before replay, 95% that every comparison matches apart from elapsed trial time. Scored yes in scratch/panel_review/predictions.jsonl. Commands from root, scripts in experiments/PANEL/. Exact fresh lines are in the same-named logs under scratch/panel_review/. Each log ends in PASS. Zero error or warning lines in each. See compare.py and compare.log there. The comparator caught an in-memory mutation of the first hit count from 435 to 436.

| Packet row | Verdict | Exact comparison against results/PANEL/ |
|---|---|---|
| python3 -B experiments/PANEL/control.py | PASS | controls.log lines 1–12 identical, including `minimal cycle length 8 requires 16` |
| python3 -B experiments/PANEL/rectangles.py | PASS | rectangles.log lines 1–17 identical, including `12 by 12 36 (225, (6, 6, 6, 6, 6, 6))` |
| bash scratch/heavy.sh PANEL_REVIEW python3 -B experiments/PANEL/run.py | PASS | trials.log lines 1–257, all four headers including hashes, 252 trial records and PASS. Only elapsed time changed on 244 records |
| python3 -B experiments/PANEL/summary.py results/PANEL/trials.log | PASS | summary.log lines 1–59 identical, ending in `653 [368, 0, 484, 306] True`, `654 -301 False`, `PASS` |

Both trial files have SHA256 `2fa9fd26f8ad473698cafa6b5c0fd4dfa0fb3e6f2f68225f9610d71d1e6f0de7` after stripping only the final field on trial lines, retaining LF endings. Detached run exited 0 in 10.85 s, peak sampled process-group RSS 99,824 KiB (rss.log), below 300 s and 2 GB. Summary replay used original times as requested.

## Attacks

1. **PASS, completion and size.** In any candidate order each observed interval needs a point at least as large as every earlier lower endpoint. This is feasible iff the prefix maximum never exceeds the current upper endpoint. A violation is precisely a backward strict arrow. Fill unobserved gaps constantly from their left, extend backward from the first observation and use zero on an empty row. This preserves the actual observations while exhibiting a compatible completion. A refuting transcript therefore contains a simple directed cycle. In a shortest such cycle, two edges using the same row are either opposite (impossible), successive (a two-step shortcut), or disjoint. In the last case the smaller tail can point to the other head using only inspected cells. That arrow skips at least one vertex and the remaining path returns to its tail. Thus all rows differ. The resulting 2L cells suffice, and deleting observations cannot shorten the shortest cycle. Even for probability-zero exceptions in randomized soundness, on a fixed input only finitely many inspected subsets exist and each acyclic one has a fixed compatible completion.

2. **PASS, rectangles and equality.** A planted reversal has only two opposite arrows. All other differences are at most the threshold. Only a panel containing its four cells can reject. Averaging over placements gives the upper bound, and independent uniform permutations of an extremizer attain it. Intersecting two rows gives at most the smaller degree in common columns, attained simultaneously by nesting. For a selected cell of degrees d,e either d+e exceeds 2t and there are fewer than (t−1)² opposite corners, or (d−1)(e−1) ≤ (t−1)² with equality only at d=e=t. Global equality requires every cell to attain this and every neighbor pair to close. One such complete neighborhood uses t² edges. Smaller plans cannot attain equality by padding since deleting any square cell loses a rectangle. Uniform coverage of every placement is necessary by equality of the minimum and mean. This applies to planned panels before early stopping.

3. **PASS, arbitrary lengths.** Distinct rows and columns form a simple alternating cycle. Each support has 2L descriptions starting on a row by either traversal direction. A ring planted on any support has only its intended arrows, since every filler lies exactly at the strict threshold from either extreme. This upper-bounds performance separately for every length by averaging placements. Relabeling a random shape simultaneously realizes each coverage fraction for every particular support. The longest ring yields the adaptive lower bound on reads. Uniform sampling attains positive probability from that budget. At r=1 the rows (0,4,2), (2,0,4), (4,2,0) force exactly a three-cycle. Independent DFS tested all 512 subsets. Of 84 six-cell panels, 72 contain one rectangle, six contain three, and six are six-cycles without rectangles (all degrees two). Hence rectangle count plus three times six-cycle count is at most three. Equal coverage g requires 9g + 3·6g ≤ 3. Giving two tickets to each six-cycle and one to each double row or double column covers each witness twice in 18 tickets, attaining 1/9. The scratch script check.py also detected a planted reversal and lost it on replacing one gap by equality.

4. **PASS, access and thresholds.** Schedule sees dimensions, permutations, and target support updated only after reads. Each yielded cell is charged before comparisons. New edges alone can change cyclicity, and the final budget cell is checked before stopping. The separate graphlib oracle checks the first five seeds per group including the prefix before a hit. CSV parsing uses exact rational literals, with a common denominator divisible by four. Half, base and double additive thresholds use exact comparisons. Positive Grunfeld values justify squaring for the half-log gap. Independent CSV reconstruction used calendar parsing for monthly means, complete five-year fertility sequences, monthly El Niño rows, and distinct firm-year keys. Row-pair intersections of opposing arc sets and a separate DFS with binary search for first failing square prefix yielded the following exact lines (python3 -B scratch/panel_review/check.py, check.log, zero errors or warnings).

```
trial elnino 2 36 square 1000 369 351 30825
elnino 61 12 half/base/double reversals [3028, 827, 122]
trial co2 2 36 square 1000 0 0 36000
co2 42 12 half/base/double reversals [0, 0, 0]
trial fertility 2 36 square 1000 484 472 28141
fertility 193 11 half/base/double reversals [62504, 24597, 4655]
trial grunfeld 2 36 square 1000 330 305 32112
grunfeld 11 20 half/base/double reversals [442, 46, 0]
```

Independent DFS also found CO2 acyclic at the smallest gap, hence all three, and Grunfeld acyclic at double gap (closure.py, closure.log, PASS, zero errors or warnings).

5. **PASS, aggregation and rivals.** Shared row and column permutations and identical caps. The random pair rival uses the same initial panel, pool and row rotation as the target. Where no forced pair is available the target takes the first tied pair by permutation. Both can revisit rows with unused cells. The contrast includes tie handling. Failure costs the cap. Primary square hits sum to 1183 versus scatter 25, rows 1010, columns 309, target 882. The three gains above 100 and the target deficit of 301 reproduce the coded outcomes. Primary El Niño favors rows over squares, 435 to 369. Timings include checks and are machine-specific.

**Premises and remaining limits.** Exact arbitrary real cells, r>0, no side information or constraints on uninspected cells, sound rejection on every compatible input, fixed oblivious adversary and nonadaptive planned shapes for both optimum formulas. Empirical results are descriptive on these CSV bytes and seeds. No independent audit of forecast chronology, source measurement accuracy, priority, or adaptive optimality. No outstanding technical suspicions within the packet.

## TURN supplement — established as stated

**Replay PASS.** python3 -B experiments/PANEL/turn.py reproduced results/PANEL/turn.log lines 1–6 byte for byte in scratch/panel_review/turn.log, including `enumeration PASS, forecast 655 True`. Independent signed.py there reproduced every bin in signed.log. Zero warnings or errors in both. Forecast of matching both checks at 96% scored yes.

1. **PASS, types and observations.** Record signs around 01,12,20. Strict transitivity permits only the empty type, six single arrows, six two-arrow forks, and six total orders. Triples of values drawn from {0,2,3,6} realize all 19 at r=1, scalable to arbitrary positive r. The policy sees only comparisons against already inspected cells in a row. Its full-input truth label never enters selection.
2. **PASS, path bound.** Two arrows on distinct pairs continue a path exactly for equal nonzero cyclic signs. Each such pair determines one column ordering per row ordering. The maxima of C over opposing types in increasing size order (11,12,13,22,23,33) are 0,1,2,2,3,4 by direct sign enumeration. Equivalently a total order has a 2+1 split and two aligned majority parts overlap in at least one arrow. Thus 2(s+t−C) ≥ 4 completions.
3. **PASS, disjointness.** Opposing row-pair events have different unordered first-two row sets. A neutral third row first likewise excludes the original two-row event. With no reversal each of the six row orderings fixes a distinct successful trial by placing each edge intersection at its prescribed column.
4. **PASS, interleaving.** Uniform assignment of the three pairs and independent orientation hide the assignment until a row receives its second read. The first pair must match (1/3). On a match the two remaining allocations give identical transcripts through choosing the next pair and exactly one can match (1/2). Repeats, third visits, and stopping early cannot gain a missing endpoint.
5. **PASS, scope.** The comparison-only upper bound uses blank singleton feedback. The policy gives the same lower bound with numeric feedback. The nonadaptive proof uses only comparisons for rejection.

For an independent check I enumerated all ordered triples of signed vectors and all permutations of the three unordered pairs. Cyclic orientation reversal flips all signs together. Zero first sign requires opposite remaining signs at that position, matching nonzero first and second signs require a matching third sign on the remaining pair, otherwise the first two vectors must oppose somewhere. Flipping one edge of the isolated ring changed six hits to zero. Exact bins (hits, triples) follow.

```
compatible [(0, 1675)]
reversal [(8, 972), (10, 864), (12, 702), (14, 684), (16, 126), (18, 576), (20, 252), (22, 144), (24, 216), (26, 144), (28, 216), (30, 120), (32, 72), (34, 72), (36, 12)]
ring [(6, 12)]
```

## OFFSETS supplement — established as stated, proof only

**PASS, deferred sampling.** Fix the strategy's random seed and hidden triangle. For each newly visited row the first column and thus base v are chosen before that row's independent auxiliary randomness is used. Each of the M eligible answers has unconditional mass 1/M, since the common part contributes (M−2)/M divided by M−2 and the residual part contributes (2/M)/2. Subtracting v therefore gives a fresh uniform offset conditional on the past. One may assign independent uniform offsets to never-visited rows afterwards. Induction gives exactly the original fixed-table law for each strategy seed before conditioning.

**PASS, conditioning.** Pre-draw three independent flags and three independent common answers. Their joint success event is independent of the hidden triangle and solver seed, even when some rows remain unvisited. Conditional on it, one can fix all common answers too. The first pair choice then sees identical singleton transcripts on every triangle. Among the 12 oriented assignments, four match it. For each of the two resulting directions the two remaining assignments have identical second answers and identical singleton transcripts until the next pair is committed. At most one of each two can work. Therefore at most two of 12 succeed. This argument needs no independence of the *offsets* after conditioning. If soundness holds almost surely, the finite support for each M and finitely many observed subsets let one exclude all exceptional solver seeds at once using compatible completions.

**PASS, infimum.** For every strategy and integer M ≥ 3 the unconditional mean on a fixed finite prior is bounded by 1 − (5/6)((M−2)/M)³. The infimum over all incompatible inputs is bounded by each such mean, hence by their limiting upper bound 1/6. Taking the supremum afterwards is valid. The selected hard input can vary with M and strategy. Assumes arbitrarily large independent row translations are allowed. No attainment assertion or extension to a bounded range is needed.
