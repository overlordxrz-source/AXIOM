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
