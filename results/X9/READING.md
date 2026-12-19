# X9 pilots: does experience change how a new problem is seen? (exploratory, NOT independently reviewed, 2026-12-19)

**In one paragraph.** Yes, within a narrow setting, and not enough to pay. A network that had learned ordering rules from several fields was frozen, its stored rules were removed, and a fixed simple learner read new problems through it. New problems needed less evidence than through an untrained network of the same shape. Experience from one or two families made the network see *worse* than no experience. At the same number of training labels, more *different* families gave better seeing, levelling off near 64. It never beat the hand-made features an expert would use, and it never paid back its cost.

**Scope.** Every item is three numbers, every answer is a ranking key, and the fact that a key exists is given to all arms. This is multi-task representation learning, already covered by theory ([Tripuraneni et al.](https://arxiv.org/abs/2006.11650), [Du et al.](https://arxiv.org/abs/2002.09434)). No novelty. It is not a test across different instance formats. The author chose the held-out families, so it is not blind. All rules were checked as optimal by brute force (200/200 each; [output](check_keys.txt)).

## X9-R0: 7 families from different fields ([code](../../experiments/x9/repr_pilot.py), [scores](score_repr.txt), [paired](paired.txt))
Pair accuracy on three unfamiliar families (Johnson, Weitzman search, jobs with rework) after 16 labels, 8 seeds. The fourth, "two holding costs", is a disguised copy of a training rule and is reported only in the score file.

|representation read by the same fixed learner|accuracy|
|---|---|
|trained on scrambled answers|60.7|
|trained on 1 / 2 / 4 / 7 families|69.8 / 78.3 / 86.1 / **87.9**|
|trained on one family with 7× the data|69.1|
|untrained network|83.4|

- φ₇ minus untrained: **+4.4 ± 1.2 points (8/8 seeds)**. On Johnson alone: +8.1 ± 4.0 (8/8).
- φ₇ minus logarithms: **−0.9 ± 1.1**. Level on Johnson too (−0.5 ± 3.2).
- Against 12 hand-made features: +1.4 ± 1.2 at 16 labels, but −1.6 ± 0.3 at 256.
- Against retrieval of the best stored rule, at 16 labels: +3.5 ± 1.9 on the three families, level on Johnson. On the disguised copy retrieval is perfect from 32 labels, as it should be: **memory wins when the problem is an old one, representation helps when it is not.**

**Forecasts:** 8 of 10 events came true; Brier .164. **G1's hit is withdrawn as support for H3-See.** It compared φ₇ with the kernel and the 12 features and left out logarithms, the strongest hand-made arm at 16 labels, which the draft itself calls the expert choice. With logs included, φ₇ beats no more than a practitioner already has.

## X9-R1: up to 256 random families ([code](../../experiments/x9/diversity.py), [scores](score_div.txt))
The three families above are development data here. The learner was changed (one global scale), so R0 and R1 numbers are not comparable.

|families, 2,000 labels each (readout-weighted arms)|1|4|7|16|64|256|untrained|logs|expert|
|---|---|---|---|---|---|---|---|---|---|
|accuracy at 16 labels|58.3|83.7|83.4|84.6|86.3|86.6|83.0|**88.9**|87.0|

- **Diversity beats volume.** With about 14,000 labels in total, 64 families beat 7 by **+3.1 ± 1.3 points (8/8)**.
- **It levels off.** 256 against 64 families: +0.3 ± 0.5.
- **It never passes hand-made features.** Against logs −2.3 ± 1.3; on Johnson −5.8 ± 1.3. No labels saved at the 95% mark on any family.
- **Forecasts:** 4 of 8 came true (D1, D4, D6, D8); D2, D3, D5 and D7 missed. D6's hit is within noise (+0.4 ± 0.8). Brier .182. D8 was scored on k = 1, 4, 16, 64, 256 as registered; k = 7 sits slightly below k = 4. The stop rule (D1 **and** D2 miss) did not fire.

## What this says about H3-See
|requirement in HYPOTHESES.md|pilot|
|---|---|
|beats an untrained representation|yes|
|beats scrambled and undiverse experience|yes|
|gain grows with the number of different families|yes, then flat from about 64|
|beats the best hand-made representation|**no**|
|pays back its acquisition cost|**no** (no labels saved at 95%)|
|becomes "directly accessible"|**no** (at 2–4 labels it is level with raw attributes or logs)|

**A likely reason, not tested.** One fixed description of *items* has to serve every family. The more varied the families, the more it must become a general-purpose basis, which is what hand-made features already are. What could become directly accessible is a representation of the *problem*: a few observations place it in a learned space of problems, and that position changes how its items are described. That is the next design (X9-R2), tested with the same controls.
