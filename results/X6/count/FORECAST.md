# X6 count · What can the given entries separate? Written before running (exploratory, no network)

**Prior art here.** X2b: exact solver refutes or completes; its reviewer recovered near1 at 99.8% and near48 at 88.5% by solving random sub-samples. X1: when answers are cheap to check, rejecting the analogy costs more than it saves. X5: the validation gate accepted a near miss and cannot use a 75% analogy. **New here:** learning *where* a borrowed law holds. Searched: near, corrupt, sub-sample, quotient, scope, partly true, RANSAC, cocycle.

**Settled by argument.** Let a true table have some given entries mistyped at random, and let a false table be the same law with the same random cells really changed. The given entries have the same distribution in both cases, so no method separates them from one look at each entry. The right answers on unseen cells differ. Only structure in the changes, or a second look at a flagged entry, can help. So "typo or exception?" is dropped as a goal for scattered changes.

**Question left.** When a law holds only in part of a table, can the given 40% show where, so that a system answers there and stays silent elsewhere?

**Tools, no training.** (1) *Robust deduction*: for each of three laws, place symbols on the 48-wheel by voting from a seed pair, improve by coordinate ascent, keep the best agreement with 614 fit entries. (2) *Scope*: two hidden row groups and two column groups with one success rate per block, fitted to the hit/miss pattern of those entries. (3) *Shift*: per block, the commonest residual.
Rival: X2b's exact solver, told "abelian group whose exponent divides 48".

**Tables** (ten relabellings each, seeds 6600–6609): clean x+y; typos in 1, 5, 10, 20% of given entries; 2, 18, 48 swapped squares; Z2×Z24; D24; *region* (a random 24×24 block follows another Latin square); *scattered* (25% of cells changed at random); isotope and a random table as floors.

**Forecasts**
* P1 (.80) with 10% typos, unseen accuracy ≥ .99 in ≥ 8 of 10. At 20%: .60.
* P2 (.70) on Z2×Z24 a map agreeing with ≥ 70% of unseen cells in ≥ 8 of 10.
* P3 (.75) on Z2×Z24 and region, scope predicts hit or miss on unseen cells with accuracy ≥ .95 in ≥ 8 of 10 each.
* P4 (.95) on scattered, scope is no better than always saying "hit" (within .02, on average).
* P5 (.70) law plus shift answers ≥ .95 of all unseen cells of Z2×Z24 in ≥ 8 of 10, without being told the class.
* P6 (.95) the rival completes Z2×Z24 exactly and refuses typos, region and scattered.

**Stop.** If P2 is met in < 5 of 10, or scope reaches < .90 on both Z2×Z24 and region, the information is not usable by a cheap method: no X6. If these tools solve everything, a network can at most match them, and X6 must be justified by something they cannot do, or not be run.

**Amendment, before any result (2026-12-17).** Only three smoke runs on seed 6590 have been seen, and they exposed a bug: the tool put all symbols on one position, where every equation holds. Answers now count only if a position names one symbol. *Owner's direction the same day:* prioritise autonomous structural discovery over beating specialised solvers. So the last sentence of "Stop" is replaced: if cheap tools find the scope, they become tools inside X6, and X6 asks whether a system can discover structure it was not told (where the law holds, and what the leftover obeys). The first stop condition stays.

* P7 (.60), new: on Z2×Z24 the leftover, after the borrowed law is removed, is one constant on one block (the map's law fails by the same shift everywhere it fails) in ≥ 8 of 10. That would make the leftover itself a simple relation, so the same step could be applied to it again.

**Second amendment, before any seed 6600–6609 is run.** The tool was rebuilt on practice seeds 6590 and 6591 only (one control also used 6592); those numbers are tuning, not results. What changed: credit only for one-to-one positions; 12 to 40 starts; *unseam*, which reads the commonest leftover shift from the map's own misses and tries moves along it (typos 20%: agreement .60 to .79, unseen 1.000); *peel*, in which each symbol re-chooses position, row group and column group together; *simplest*, which prefers the map whose law plus one shift per block explains most.

Practice also showed this on both tables compared: the best-fitting map of Z2×Z24 is wrong and fits *more* given entries than the correct one (.770 against .757; .743 against .733), while law plus leftover explains 1.000 under the correct map and .875–.893 under the found ones.

* **P8 (.80), new, the principle.** On Z2×Z24: (a) the best map found by fit alone agrees with at least as many fit entries as the correct map in ≥ 5 of 10, so fit alone would not choose the correct one; and (b) law plus leftover ranks the correct map above the best found in 10 of 10, unless the search found an equally complete one. This plants the correct map; it tests the choice rule, not discovery.
* Where I now expect the old forecasts to land (the registered probabilities stay for scoring): P1 .90, P2 .40, P3 .25, P5 .05, P7 .10.
