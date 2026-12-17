# X4a · Does a mechanism learned from a rotating object serve arithmetic it has never seen?

DRAFT until stamped. Stage 0 of the [X4 draft](X4_draft.md). One-layer transformer, not HRLR. Exploratory so far: one source-only pilot (seed 9001, [output](../../results/X4/pilot/src.stdout)); no target was touched.

**Sources** ([code](../../experiments/x4_src.py)). The network sees two objects only through 16 readings of a fixed random smooth map (new per seed) and picks the reading of their composition among 768 in the batch. A small encoder replaces tokens. 3,000 steps, batch 256, weight decay 1. No token, table or modulus exists.

|Arm (5 bodies each)|Source|Role|
|---|---|---|
|ROTOR|two turns of a wheel: angles add and wrap|the claim|
|LINE|two lengths laid end to end: add, no wrap|near-miss law|
|LEVEL|the higher of two water levels: maximum|wrong law, equally learnable|
|Z48|token arithmetic on Z_48, X3 recipe|ceiling|
|UNTRAINED|random weights|floor|

Validity: source competence ≥ .95 (1 of 48 evenly spaced candidates), Z48 body ≥ .99. Fewer than 4 valid in any trained arm voids the run.

**Targets**, order 48, relabelled, 40% of entries (a third of them for validation): Z48 and Z2×Z24, two relabelings each; D24 and a random isotope of Z48, one each. Body frozen, new tied embeddings, X3's procedure, 2 initialisations per body and target. The embedding initialisation depends on target and repeat only.

**Measure.** Held accuracy on entries whose mirror (y,x) was **not** given. Every body may know commutativity; this removes that gift. A body's score on a group is its mean over relabelings and initialisations. The body is the unit.

**Forecasts.**
* P1 (.60) ROTOR beats LEVEL on Z48: one-sided exact permutation p ≤ .01 over bodies, and by ≥ 20 points.
* P2 (.50) ROTOR reaches ≥ half of Z48-body accuracy on Z48.
* P3 (.60) ROTOR is ≥ 15 points better on Z48 than on Z2×Z24. One circle can carry any cyclic group but not Z2×Z24.
* P4 (.55) LINE falls at least 15 points short of ROTOR on Z48.
* P5 (.90) No accepted fit (validation ≥ .9) on D24 or the isotope in any arm.

**Kill.** If P1 fails, Stage 1 (the library) does not start on this source.
