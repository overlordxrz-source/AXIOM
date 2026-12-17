# X7 draft (NOT registered, nothing run) · A learned mechanism the toolbox does not contain

**Owner's direction (2026-12-17):** after X6, an experiment where learned representations hold useful knowledge that the supplied elementary arithmetic cannot replace; a hybrid of continuous latents, discrete experimentation with candidate transformations, verification, consolidation, reuse in unfamiliar domains, and partial transfer when an analogy holds only locally. Symbolic mathematics, algorithms and learned mechanisms are all tools.

**Why the wheel cannot carry this.** On order-48 tables the learned parts equal ±x±y (X6 proper, Check 4). Any test there measures search, not learned knowledge.

**Idea.** Source: **3-D rotations** seen only through a fixed random smooth map to 16 sensor readings (X4's recipe with a sphere instead of a circle). The body learns to compose them. No matrices, no quaternions, nothing discrete is given. The supplied toolbox (wheel arithmetic ±x±y with shifts, the X6 finder) can express rotations about **one** axis only. So the wheel is a *locally valid analogy* for rotations, and wrong in general.

**Targets: opaque token tables, 40% given** (the X5 / X6 format, so every earlier tool applies):
* **O, the 24 rotations of a cube** (≅ S4). Inside SO(3), not expressible by the wheel toolbox. Here only learned knowledge, or a general group solver, can help.
* **O × Z2 = full cube symmetry with reflections** (≅ S4 × Z2; the X6 finder stopped at .45–.49 on it). Needs the learned rotation part *composed with* a wheel Z2 (parity) part. Composition of a learned mechanism with supplied arithmetic.
* **D12 and Z24** (also rotation subgroups; the wheel solves Z24 and, with a switch, D12): where both tools work, which is cheaper?
* **Near-false controls:** an order-24 Latin square one cell-swap away from O; a random order-24 Latin square; the X6 near-false order-48 groups.

**System.** Continuous: token codes in the frozen body's latent space, fitted by gradient (X5's align). Discrete: candidate transformations tried and verified one at a time (undo at a place; parity split as a switch, as in X6 Pilot 3); acceptance by validation and a description-length price. Consolidation: an accepted adapter or composition is stored and offered first on the next table; reuse measured as in X6 reuse.

**Arms.** SO(3) body (test) · wheel body + X6 finder (the supplied toolbox) · untrained body and a body trained on a wrong continuous law (controls) · from scratch on the table · **exact group-completion solver told "group of order 24/48"** (reference point; expected strong, and also available to the system as a tool).

**Measures.** Unseen entries right; refusals of near-false tables; what was found (which tokens map to which rotation class, verified post hoc against the true isomorphism); full costs including source training.

**Gate G0, cheapest decisive, before any registration (practice seeds only):**
1. Can the X4 body learn SO(3) composition through sensors to competence ≥ .95 within 10,000 steps?
2. *Built*: with tokens placed at their true rotations, does the frozen body answer O's table at ≥ .95? (as X6 proper pilot A).
3. Can align find O's token codes from 40% of entries in ≥ 1 of 6 tries?
Stop if 1 or 2 fails: the learned mechanism does not hold the knowledge. If 3 fails, the search, not the knowledge, is the obstacle (X5 limit 9), and discrete experiments must take over.

## Amendments after advisor review (2026-12-17, before G0)

* **No double cover.** Sensors are a smooth random function of the **rotation matrix** (9 entries), never of a quaternion, so q and −q give identical readings; G0 checks this on 1,000 pairs. Otherwise the body learns the double cover and the built test fails for a representation reason.
* **Tools counted as supplied, fixed now:** wheel arithmetic ±x±y with shifts, the X6 finder, and an exact group-completion solver ("this is a group of order n"). The solver completes O from 40% of entries without any learned knowledge, so O alone cannot show that the learned body matters. Added targets the solver refuses but a rotation prior could handle: **O with 10% wrong given entries**; **O at very sparse givens** (below the solver's forcing threshold, measured in G0); **a non-group table built from rotations** (e.g. x ∘ y = rotation x·y·x⁻¹... chosen in G0 so that it is not associative).
* **Check-4 analogue in G0.** Read the frozen body on the 24 cube rotations and compare with exact composition. If they agree at about 99%, the honest statement is: the body holds knowledge the system was not given, equivalent to a few lines of code it was not given. That meets "already supplied" in the owner's wording, and is stated that way.
* **Primary measure added: choosing among several learned or remembered parts with distractors present** (rotation body, wheel body, a wrong-law body, a remembered adapter), not an arm per part. X6 reuse did not test this: the memory was chosen by us.

## G0 forecasts, written before G0 ran ([code](../../experiments/x7_g0.py), practice body seed 7700; smoke checks only so far: cube group has 24 elements and closes, q and −q give identical readings, untrained body .04 on the cube table and .015 competence, both at chance)
* G0.1 (.60) the SO(3) body reaches competence ≥ .95 (choose u·v among 48 candidates u·v·R(2πk/48) about a random axis) within 10,000 steps.
* G0.2 (.60) built: with the cube's 24 rotations as tokens, the frozen body answers ≥ .95 of the 576 entries.
* G0.3 (.30) align finds codes for a relabelled cube table from 40% of entries with validation ≥ .95 in ≥ 1 of 6 starts.
