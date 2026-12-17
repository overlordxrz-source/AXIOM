# X2b · With one attempt per target, transfer beats this scratch recipe at 40% of the table but is not reliable; an exact solver told the class needs 5% — numeric, [reviewed with caveats](../reviews/REVIEW_X2b.md)

**Read first: two findings by the reviewer (exploratory, post hoc; no registered result changes).**
1. *Transfer becomes reliable with repeated attempts, and then saves no steps.* Nine embedding initialisations per target, best validation kept: 9 of 9 fits ≥ 90% at 40% (mean 95.1%, lowest 91.1%). Cost 2.92M example-steps per target, against 2.90M for scratch at 70%.
2. *Scratch's 4% at 40% is this recipe, not a limit.* One fit reached 96.5% when continued to 23,000 steps, another 92.0% at weight decay 3. Only 2 of 10 such runs succeeded, both on one data split, so no reliable scratch recipe at 40% is known.

**Do not cite 4% or 70% as what direct learning needs, nor 83% and 3 of 9 as the limit of transfer.**

**Six of nine forecasts hit; B4, B6 and B7 missed.** On three abelian groups of order 48:

|Learner|**Target** examples needed for ≥90% held accuracy in ≥8 of 9 fits|At 40% of the table (921 entries)|
|---|---|---|
|Exact symbolic solver, told "abelian group whose exponent divides 48"|**120 of 2,304 (5%)**, criterion ≥95% held in ≥95 of 100 trials|complete|
|Frozen learned body, new embeddings (ALIGN)|**not reached** at any tested budget up to 40%, with one initialisation|mean 83%, 3 of 9 fits ≥ 90%|
|From scratch, at most 10,000 steps, weight decay 1|1,612 (70%)|mean 4%, 0 of 9|

Each body also used 1,152 source entries, and 1,152 more to decide when to stop. A third of every network budget is validation. The solver's success rule differs from the networks'.

Since ALIGN never met the reliability criterion, **the registered break-even cost is undefined**. X2b does not show that the learned mechanism saves total cost.

[Signed protocol](../preregistrations/X2b.md) · [runner](../../experiments/x2b_run.py) · [solver](../../experiments/x2b_sym.py) · [frozen scorer](../../experiments/x2b_score.py) · [score](../../results/X2b/main/score.json) · [recount](../../results/X2b/audit.stdout). Transformer only; not HRLR. No novelty claim.

|Forecast|Result|
|---|---|
|B1 (.90) solver completes at 160 entries|hit, 100/100 on each group|
|B2 (.95) solver refutes D24 and both isotopes at 230|hit, 100/100 each|
|B3 (.80) wider solver completes isotopes, refutes D24 at 460|hit|
|B4 (.75) ALIGN reliable at 40%|**miss**, 3 of 9|
|B5 (.65) scratch not reliable at 40%|hit, 0 of 9|
|B6 (.55) break-even within 4 targets|**miss**, undefined|
|B7 (.90) solver needs at most half of ALIGN's examples|**miss as registered**: the scorer compares with ALIGN's threshold, which does not exist. In substance the solver used 120 entries where ALIGN failed with 921. Recorded as a miss|
|B8 (.80) near1 refuted in ≤ half, near48 in ≥99% at 230|hit, 33 and 100 of 100. The near1 half was nearly guaranteed: about a third of samples contain an altered entry|
|B9 (.60) ALIGN rejects near48|hit, 3 of 3|

## What it says

* **Transfer buys accuracy at a fixed number of examples and steps.** Whether it lowers the number of examples needed is open. *Withdrawn: "transfer does buy examples".* At 40% the frozen body averaged 83% where learning from scratch averaged 4%, with one optimizer kept throughout. X2's optimizer flaw was not the explanation. Scratch learned at 55% in 7 of 9 fits and at 70% in 9 of 9.
* **On these domains the learned body is not needed**, neither to recognise the class nor to complete the table. An exact solver that is *told* the class does both with about an eighth of the examples or less. The network was told one member, Z_48, and had to generalise to the class. Whether that difference is worth its price depends on having domains where nobody can write the class down. These are not such domains.
* **Simple probes recognise false analogies.** At 230 entries a non-commuting pair exposed D24 and the isotope, and a non-associating triple exposed both isotopes, 100 of 100 each.
* **Used once on all entries, the exact solver is brittle.** (In a post hoc review test, solving random sub-samples recovered 99.8% on near1.) With one altered 2×2 square (0.17% of entries) it refused everything in 74% of trials at 691 entries, where a useful approximate answer exists. Exact refutation and useful prediction are different goals, as X1 found. The learned body did not handle near48 well either with one initialisation (32–51%; one body reached 81% with nine).
* The four accepted ALIGN fits had 87.1–96.5% held accuracy, so one accepted fit was below 90%; no target outside the class was accepted (0 of 9 at 40%). But 5 of 9 targets *inside* the class were rejected too, so a refusal is weak evidence of recognising the class.

## Limits

* Three bodies; X3 and X3b show how much that matters. Bodies here stopped early and then ran 1,000 more steps, 1,750–4,000 in all, so they may be weaker than X3's.
* Body early stopping and the validity gate used the same held half of Z48. Those entries are not counted in body examples.
* X3b, at 30%, reached 97% by choosing among nine bodies. Pricing that against scratch *with its own restarts* has not been done.
* "Complete" for the solver (≥95%) is stricter than the networks' 90%.
* Deviation: the bodies' extra 1,000 steps started a new optimizer, against "one optimizer per run". The symbolic samples are nested, so cells are not independent. The stamped protocol has no code hashes.
* The three ALIGN successes at 40% all come from one body.
* Timings are unreliable: other heavy jobs ran at the same time.
