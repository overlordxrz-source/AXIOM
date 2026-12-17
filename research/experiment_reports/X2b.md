# X2b · Transfer needs fewer examples than learning from scratch, but not reliably enough to price; an exact solver needs far fewer than either — numeric, review pending

**Six of nine forecasts hit; B4, B6 and B7 missed.** On three abelian groups of order 48:

|Learner|Examples needed for ≥90% held accuracy in ≥8 of 9 fits|At 40% of the table (921 entries)|
|---|---|---|
|Exact symbolic solver, told "abelian group of order dividing 48"|**120 of 2,304 (5%)**, criterion ≥95% held in ≥95 of 100 trials|complete|
|Frozen learned body, new embeddings (ALIGN)|**not reached** at any tested budget up to 40%|mean 83%, 3 of 9 fits ≥ 90%|
|From scratch|1,612 (70%)|mean 4%, 0 of 9|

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

* **Transfer does buy examples.** At 40% the frozen body averaged 83% where learning from scratch averaged 4%, with one optimizer kept throughout. X2's optimizer flaw was not the explanation. Scratch learned at 55% in 7 of 9 fits and at 70% in 9 of 9.
* **On these domains the learned body is not needed**, neither to recognise the class nor to complete the table. An exact solver that is *told* the class does both with about an eighth of the examples or less. The network was told one member, Z_48, and had to generalise to the class. Whether that difference is worth its price depends on having domains where nobody can write the class down. These are not such domains.
* **Simple probes recognise false analogies.** At 230 entries a non-commuting pair exposed D24 and the isotope, and a non-associating triple exposed both isotopes, 100 of 100 each.
* **The exact solver is brittle.** With one altered 2×2 square (0.17% of entries) it refused everything in 74% of trials at 691 entries, where a useful approximate answer exists. Exact refutation and useful prediction are different goals, as X1 found. The learned body did not handle near48 well either (32–51%).
* The four accepted ALIGN fits had 87.1–96.5% held accuracy, so one accepted fit was below 90%; no target outside the class was accepted (0 of 9 at 40%).

## Limits

* Three bodies; X3 and X3b show how much that matters. Bodies here stopped early and then ran 1,000 more steps, 1,750–4,000 in all, so they may be weaker than X3's.
* Body early stopping and the validity gate used the same held half of Z48. Those entries are not counted in body examples.
* X3b, at 30%, reached 97% by choosing among nine bodies. Pricing that against scratch *with its own restarts* has not been done.
* "Complete" for the solver (≥95%) is stricter than the networks' 90%.
* Timings are unreliable: other heavy jobs ran at the same time.
