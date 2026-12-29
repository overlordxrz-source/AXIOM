# Independent review of ORDERMAP

**Established as stated** for the explicit binary, additive-price model and the reported finite checks. No change to historical labels follows from this result. The source texts do not establish that physical price model. I did not assess publication priority or the history of the preregistration.

## Packet rows

|Row|Verdict|Evidence|
|---|---|---|
|Three transfer claims and repair bound|PASS|Distinct witnesses and a valid slack argument, detailed below.|
|Enumeration|PASS|All 21,824 rows reproduced. Independent totals in table order are 1,030, 3,510, 5,441 and 11,843.|
|Repair|PASS|12,696 optimal repairs. 564 cases attain the stronger bound with a positive gap. No positive gap attained the original bound.|
|Coverage|PASS|20 R24 pairs among 840 labelled jobs. 11 involved the plank, including five file pairs.|

I ran each packet command from the repository root with Python assertions enabled. All three returned zero. Standard output matched the corresponding files in results/ORDERMAP byte for byte and all three error streams were empty. Replay files and separate checks are under scratch/translate29/order/ref/.

## Attacks

1. **PASS — price and sources.** In merged.json R24 states the combined-size rule. union.json maps R24.1–4 to zero-based indices 98–101 of texts.json. The file text describes selecting list heads and the plank text counts cuts. Neither specifies the binary cost model. The INNER5 plank question leaves the price unspecified too. For (1,5,1) binary unrestricted cost is 2+7 = 9 and either ordered split costs 7+6 = 13. Unit cuts cost 2 regardless of order. With fewer than three leaves even the unrestricted model has only one tree up to flips.

2. **PASS — three levels and ties.** Any two lightest groups can occupy deepest sibling slots by exchanges with no price increase. Replacing them by their sum removes exactly that sum in cost. Each ordered subtree must cover consecutive positions, and the child intervals suffice by induction. For (2,1,1,1) the heap next selects leaf 4 and leaf 1 after pairing leaves 2 and 3. Their group breaks adjacency, but a balanced ordered tree retains the all-two depths at cost 10. The deliberately false preliminary draft predicted cost above 8 for (2,2,1) from the failed profile (2,1,2). Actual ordered cost is 8 via (1,2,2). The reviewed document handles this correctly.

3. **PASS — certificate and slack.** Using half-open slots, aligned dyadic cells tile the unit interval exactly, forcing a full ancestor tree. In the converse direction each root-to-leaf choice fixes an aligned prefix. The test takes linear arithmetic work, with a maximum-depth pass before the alignment scan in check.py. An aligned half-cell always fits inside an offending slot by rounding upward. Its ancestors and those of all other kept cells define a prefix tree. Every discarded point has a unique first missing edge and every such edge has a unary parent. Thus the missing widths sum to S, and carrying equal powers of two proves there are at least b(S) unary parents. Each contraction saves the total weight below that parent, at least the minimum. The source must be optimal to compare this bill against the unrestricted optimum. For (1,M,1), M>1, the costs M+4 and 2M+3 differ by exactly M−1 as claimed. For (2,2,1) the leftmost repair costs 9 despite optimum 8.

4. **PASS — coverage and meaning.** I traced the actual catalogue function on all seeds 129–148, mapping each shuffled gold pair through the saved at index to union.json. The original ASKSHELF log also replayed exactly. The plank occurs eight times as question and three as partner. Direct file pairs occur at seeds 131, 138, 140, 141 and 142. This counts pair appearances, including repeats, and establishes no solver error. See draw3.py and draw3.log. Two earlier reviewer probes failed, first by reading a global as a local, then by assuming all situation prefixes equal their merged law identifier. For example R32.2 belongs to R2. The R24 mapping is intact and coverage.py uses the enclosing law.

5. **PASS — implementations and independent calculation.** The subset recurrence fixes the last leaf on one side and exhausts all nonempty opposite subsets. The interval recurrence exhausts root splits. The repair code splits at the highest differing bit of extreme cell starts, skipping exactly unary stretches. Its slack integer is scaled by a power of two, preserving the binary ones count. The two legality assertions in check.py are logically identical, so they supply only one check. Independent count.py imports none of the project algorithms. It generates shapes by expanding one leaf at a time, minimizes over all ordered shapes and separately pairs descending weights with ascending depths for each unrestricted shape. It simulates adjacency on a live row, rebuilds repair with exact fractions and an explicit prefix tree, and counts branching levels. Per-size counts, largest gaps (3, 2, 4, 5, 7), repair hits and positive sharp cases all agree. See count.log and empty count.err.
