# X4a · Does a mechanism learned from a rotating object serve arithmetic it has never seen?

Stage 0 of the [X4 draft](X4_draft.md). One-layer transformer, **not HRLR**. Before registration only the sources were piloted, seeds 9001–9007 ([outputs](../../results/X4/pilot/)); one pilot is void because a comment had disabled the optimizer, and is kept. A 20-step preflight exercised the code on targets; its accuracies were not read.

**Sources** ([code](../../experiments/x4_src.py)). Two objects are seen only through 16 readings of a fixed random smooth map, new per seed. The network picks the reading of their composition among the 256 true answers in the batch. A small encoder stands in for tokens. No token, table or modulus exists. Training stops at the first 500-step checkpoint from step 2,000 to 5,000 with source competence ≥ .98.

|Arm (valid bodies)|Source|Role|
|---|---|---|
|rotor (8)|two turns of a wheel: angles add and wrap|the claim|
|mid (8)|midpoint of two positions|wrong law that cannot be solved by copying: **decisive control**|
|untrained (8)|random weights|floor: **decisive control**|
|line (8)|two lengths end to end: add, no wrap|near-miss law|
|Z48 (8)|token arithmetic on Z_48, X3 recipe|ceiling|
|level (4)|the higher of two levels: maximum|copying circuit, descriptive only|

Competence = choosing among 48 evenly spaced candidates. Valid: ≥ .95 for sources, ≥ .99 held for Z48. Invalid bodies are reported and replaced from the next seed, 16 seeds at most. Void if rotor, mid, line or Z48 has fewer than 6.

**Targets**, order 48, opaque relabelled tokens, 40% of entries given, a third of those for validation: Z48 and Z2×Z24, two relabelings each, all bodies; D24 and an isotope of Z48, one each, first four bodies per arm. The body is frozen; only new tied embeddings are learned, up to 2,000 steps, one initialisation per target, the same for every body. The checkpoint with the best validation accuracy is kept, ties going to the earliest; stop at ≥ .95.

**Measure.** Accuracy on entries not given whose mirror (y,x) was not given either; diagonal entries count. A body may know commutativity, and this removes that gift. A body's score on a group is its mean over two relabelings. **The body is the unit**; the test is the exact one-sided permutation test on body scores.

**Forecasts.**
* P1 (.50) On Z48 rotor beats mid **and** untrained, each with p ≤ .01 and by ≥ 20 points.
* P2 (.45) Rotor's mean on Z48 is at least half the Z48 bodies'.
* P3 (.50) Rotor is ≥ 15 points better on Z48 than on Z2×Z24. One circle carries cyclic groups only. A hit or miss is *not* diagnostic of what moved: a body that treats several harmonics independently acts on a torus, which can carry Z2×Z24.
* P4 (.50) Line falls ≥ 15 points short of rotor on Z48. If line does as well, that is more cross-domain transfer, not less, so it is not part of the kill.
* P5 (.90) No fit on D24 or the isotope reaches validation ≥ .9, in any arm.

**Kill.** If P1 misses, the library stage does not start on this source.

**What a hit would and would not show.** It would show that a body trained on a continuous physical-style law supports learning a discrete group table better than an equally trained body with the wrong law. The idea "same body, new embeddings" is supplied by us; nothing here discovers a correspondence. An exact solver told the class needs 5% of this table (X2b), so no cost advantage is claimed. Repeated attempts per body are not tested; all arms get the same number.

Code at registration (sha256): x4a_run.py 720dbfd4d8d812265d5c93a726bde6d0c7bcaf254225da58c1c154a4dd6181b6; x4_src.py cf3981de527462d6367623b12aa4c1c6834e7a5f984fbfb4c7a93e08b541b0a8; x2_run.py 752e1d20eb1618a7c7b863ed69ebbe67632a57ce271d1537a8220b81dc49f629; x2_groups.py e89d681fb3b52beabaea3c7ceb7f1bf952d8d3449132a77537a1c591aa9c837f
