# X4a · Bodies trained on a rotating wheel supported learning opaque Z_48 tables far better than equally competent bodies trained on the midpoint — numeric, [reviewed with caveats](../reviews/REVIEW_X4a.md)

**Established (registered):** rotor beats midpoint and untrained bodies on two relabelled targets under one recipe. **Suggested only (reviewer's exploratory test, four bodies per rival):** it is the law and not just the circle. Wheel bodies trained on −(u+v) scored 9.8% on addition and 74.9% on their own table; those trained on u−v, 5.9% and 36.7%. The same four rotor seeds scored 74.8% on addition; all eight, 48.5%. Against all eight, p = .024 and .006. Learned bodies are not law-exact: rotor bodies scored 40–71% on a midpoint table that an exact wheel law forbids.

*Update: [X4b](X4b.md) registered the law question. Matching laws win, but only because one symbol table serves both inputs and the answer.*

**All five forecasts hit; the kill did not trigger.** On opaque relabelled Z_48, counting only entries that symmetry could not give away:

|Body learned from|Mean of body scores (registered)|Single fits ≥ 90% (post hoc count)|On Z2×Z24|
|---|---|---|---|
|arithmetic itself (ceiling)|92.6%|14 of 16|83.6%|
|**rotating wheel: turns add and wrap**|**48.5%**|**7 of 16**|12.5%|
|midpoint of two positions (decisive control)|7.8%|0 of 16|2.5%|
|lengths end to end: add, no wrap|2.2%|0 of 16|1.4%|
|higher of two levels|1.5%|0 of 8|1.4%|
|untrained (decisive control)|0.0% (below the 2.1% chance level: memorised answers are always wrong on these entries)|0 of 16|0.0%|

[Signed protocol with code hashes](../preregistrations/X4a.md) · [runner and frozen scorer](../../experiments/x4a_run.py) · [sources](../../experiments/x4_src.py) · [score](../../results/X4a/main/score.json) · [recount from saved predictions, 224 of 224 equal](../../results/X4a/audit.stdout). One-layer transformer, **not HRLR**.

|Forecast|Result|
|---|---|
|P1 (.50) beats midpoint and untrained, p ≤ .01, ≥ 20 points|hit: p = .0025 and .00008; 40.7 and 48.5 points|
|P2 (.45) at least half the ceiling|hit, **nearly a coin toss**: ratio .524, bootstrap interval .29–.78. Do not cite as "half the ceiling"|
|P3 (.50) ≥ 15 points better on Z48 than Z2×Z24|hit, 36 points|
|P4 (.50) line ≥ 15 points below rotor|hit, 46 points, but line had a real handicap: its operands used half the sensor range|
|P5 (.90) nothing accepted on D24 or the isotope|hit|

All 44 bodies were valid; none was replaced. Every source body picked the right answer among 48 in ≥ 95% of fresh trials, so the controls learned their own laws.

## What the successful fits learned (post hoc, exploratory)

All 16 rotor fits were [repeated exactly](../../results/X4a/explore_map.stdout) and the learned symbol embeddings examined, after undoing the relabelling.

* **All 7 successes placed the 48 symbols around one circle**, 87–88% of the embedding power on one frequency, against 10–17% after shuffling the symbols. The frequencies were 1, 1, 1, 5, 5, 7 and 13: all coprime to 48, so every symbol has its own place.
* **All 9 failures had a dominant frequency sharing a factor with 48** (3, 4, 8, 9, 12, 15, 15, 16, 21), where different symbols land on the same place.
* This would also explain why Z2×Z24 was never solved: one circle can separate at most 24 of its 48 elements. The best single rotor fit reached 43%, the best body mean 26%. (*Corrected; the first version gave 43% as a body mean.*) Conjecture: no Z2×Z24 fit was examined.

So in the failures the search for the symbols' meaning seems to go wrong, not the mechanism. In review, nine restarts fixed 3 of 3 failed cells (bodies 4104, 4105). About one try in three succeeds (9 of 27). *Withdrawn: "a few restarts should nearly always succeed".* A dominant frequency sharing a factor with 48 makes symbols collide, so failure is then forced; what was observed is that rotor fits settle on one frequency, and that all 16 successes known so far had a coprime one.

## The main rivals

1. **Two dimensions against one.** A wheel's state lies on a circle; the other sources vary along a line. The rotor body may win because it handles circular states at all, not because it learned *addition*. No registered arm has a wheel with the wrong law; the exploratory review test above ran two. **This is the next experiment**: a body trained on the *difference* of two turns, tested on both addition and subtraction tables. If the law matters, each body should serve its own table and not the other's.
2. A wheel obeying addition *is* the circle group, and Z_48 sits inside it. The shared structure is exact; we chose the source knowing that.
3. One recipe, one size, two relabelings shared by all bodies, two initialisations. The second target was easier for rotor bodies (5 of 8 against 2 of 8).

## Corrections to the protocol's text (the stamped file is unchanged)

* "No token, table or modulus exists" is inaccurate. No target table or token reaches a source, but the stopping and validity rule scored choices among **48** candidates. No visible effect: every rotor stopped at the first permitted checkpoint.
* Pilot seeds 9005–9007 were run without saving the output; [transcribed afterwards](../../results/X4/pilot/src3_TRANSCRIBED.txt).

## What it does not show

* **Nothing was discovered by the system.** "Reuse this body with new symbols" was our idea, and the mechanism was supplied, not chosen.
* Not a cost advantage: an exact solver told the class needs 5% of the table (X2b), this used 40%.
* No novelty claim. Circular representations of modular addition are well known (Nanda et al. 2023; Zhong et al. 2023). Prior art on frozen bodies trained on continuous group actions has not been searched.
