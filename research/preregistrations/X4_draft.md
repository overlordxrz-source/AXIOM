# X4 draft (NOT registered, nothing run) · A library of learned mechanisms: activate, test, reject, reuse, consolidate

**Owner's question (2026-12-16).** Can a system meet a problem in one domain and activate a reasoning mechanism it acquired in a different one, without the correspondence having been taught; reject misleading analogies; and strengthen what worked through reuse?

**Retrieval.** E002/E003/E004 and X1/X1c select among *supplied* solvers. H3-E1 and AX22/23 train one network on related carriers. X2/X2b re-target *one* learned body among finite tables. None has several learned mechanisms, a continuous source domain, or reuse that changes the library.

## Stage 0: one decisive gate (cheap, exploratory)

**Physics to arithmetic.** Source: composing rotations of a rotor. A state is an angle θ; the network never sees θ, only 16 sensor readings from a fixed random smooth nonlinear map of (cos θ, sin θ). It learns to pick the reading of θ₁+θ₂ among the readings in the batch. Same one-layer body as X2, with a small sensor encoder in place of the token table. Nothing in the source is discrete, and no table, token or modulus appears.

Target: relabelled Z_48 at 30% and 40%, new token embeddings, body frozen.

|Control|Purpose|
|---|---|
|Body trained on Z_48 tokens (X2b)|ceiling|
|Body trained on a wrong continuous law: the larger of two sensor-encoded levels|does any *generalizing* body work? (X2 review's open question)|
|Untrained body|floor, the mirror share|
|Same rotor body on D24 and a random Latin square|false analogies|

Kill: if the rotor body is no better than the wrong-law body on Z_48, there is no cross-domain transfer to build on and Stage 1 does not start.

## Stage 1: the library (register only if Stage 0 passes)

* **Mechanisms, each learned from its own source domain:** rotor (angles add), additive (two masses on a scale), maximum (later of two arrival times), and one that matches no target.
* **Target domains, described only by opaque tokens and examples:** modular arithmetic; multiplication of powers; joins in a ranking; D24 and a random Latin square, which match nothing in the library; near misses.
* **Propose:** short trial of every mechanism on the target. **Test:** validation. **Reject:** stop losers early. **Fall back:** learn a new body from scratch. **Consolidate:** add that body to the library. **Reinforce:** order trials by past success, so later targets should cost less. The measured quantity is the cost curve over a *sequence* of targets.
* **Charged:** source training, every trial including failed ones, adaptation, validation examples, fallback.
* **Baselines:** from scratch; fine-tuning; one network trained on all sources together, with new embeddings; try-everything without memory; exact symbolic identification (X2b's solver plus order and idempotence probes), expected to be far cheaper wherever its class is supplied.
* **Ablations:** no rejection, no consolidation, shuffled library order.

**Not HRLR yet.** Stage 1 uses the X2 transformer body. If it works, replace the body by HRLR's iterated workspace at matched compute and ask whether mechanisms *compose* (a target that needs two of them in sequence), which a single body cannot do by construction.

**What is still supplied by us:** the idea "same body, new embeddings", the source domains, and the trial rule. The correspondence is not supplied.

**Prior art to audit:** modular meta-learning (Alet et al.), neural module networks, progressive networks, expert-gate continual learning, frozen-transformer transfer with new embeddings, clock/pizza circuits for modular addition, platonic representation hypothesis, structure-mapping theory.
