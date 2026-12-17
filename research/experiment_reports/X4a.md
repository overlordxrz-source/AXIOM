# X4a · Bodies trained on a rotating wheel served modular arithmetic in 7 of 16 fits; bodies trained on the wrong law never did — numeric, review pending

**All five forecasts hit; the kill did not trigger.** On opaque relabelled Z_48, counting only entries that symmetry could not give away:

|Body learned from|Mean of body scores|Single fits ≥ 90%|On Z2×Z24|
|---|---|---|---|
|arithmetic itself (ceiling)|92.6%|14 of 16|83.6%|
|**rotating wheel: turns add and wrap**|**48.5%**|**7 of 16**|12.5%|
|midpoint of two positions (decisive control)|7.8%|0 of 16|2.5%|
|lengths end to end: add, no wrap|2.2%|0 of 16|1.4%|
|higher of two levels|1.5%|0 of 8|1.4%|
|untrained (decisive control)|0.0%|0 of 16|0.0%|

[Signed protocol with code hashes](../preregistrations/X4a.md) · [runner and frozen scorer](../../experiments/x4a_run.py) · [sources](../../experiments/x4_src.py) · [score](../../results/X4a/main/score.json) · [recount from saved predictions, 224 of 224 equal](../../results/X4a/audit.stdout). One-layer transformer, **not HRLR**.

|Forecast|Result|
|---|---|
|P1 (.50) beats midpoint and untrained, p ≤ .01, ≥ 20 points|hit: p = .0025 and .00008; 40.7 and 48.5 points|
|P2 (.45) at least half the ceiling|hit, **barely**: ratio .524|
|P3 (.50) ≥ 15 points better on Z48 than Z2×Z24|hit, 36 points|
|P4 (.50) line ≥ 15 points below rotor|hit, 46 points|
|P5 (.90) nothing accepted on D24 or the isotope|hit|

All 44 bodies were valid; none was replaced. Every source body picked the right answer among 48 in ≥ 95% of fresh trials, so the controls learned their own laws.

## What the successful fits learned (post hoc, exploratory)

All 16 rotor fits were [repeated exactly](../../results/X4a/explore_map.stdout) and the learned symbol embeddings examined, after undoing the relabelling.

* **All 7 successes placed the 48 symbols around one circle**, 87–88% of the embedding power on one frequency, against 10–17% after shuffling the symbols. The frequencies were 1, 1, 1, 5, 5, 7 and 13: all coprime to 48, so every symbol has its own place.
* **All 9 failures had a dominant frequency sharing a factor with 48** (3, 4, 8, 9, 12, 15, 15, 16, 21), where different symbols land on the same place.
* This would also explain why Z2×Z24 was never solved: one circle can separate at most 24 of its 48 elements. The best rotor body pair of fits reached 43%.

So in the failures the search for the symbols' meaning seems to go wrong, not the mechanism. If so, a few restarts should nearly always succeed. Not tested.

## The main rivals

1. **Two dimensions against one.** A wheel's state lies on a circle; the other sources vary along a line. The rotor body may win because it handles circular states at all, not because it learned *addition*. No arm has a wheel with the wrong law. **This is the next experiment**: a body trained on the *difference* of two turns, tested on both addition and subtraction tables. If the law matters, each body should serve its own table and not the other's.
2. A wheel obeying addition *is* the circle group, and Z_48 sits inside it. The shared structure is exact; we chose the source knowing that.
3. One recipe, one size, two relabelings shared by all bodies, two initialisations. The second target was easier for rotor bodies (5 of 8 against 2 of 8).

## What it does not show

* **Nothing was discovered by the system.** "Reuse this body with new symbols" was our idea, and the mechanism was supplied, not chosen.
* Not a cost advantage: an exact solver told the class needs 5% of the table (X2b), this used 40%.
* No novelty claim. Circular representations of modular addition are well known (Nanda et al. 2023; Zhong et al. 2023). Prior art on frozen bodies trained on continuous group actions has not been searched.
