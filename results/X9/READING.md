# X9 pilots: does experience change how a new problem is seen? (exploratory; [independently reviewed](../../research/reviews/REVIEW_X9_PILOTS.md), corrections applied 2026-12-19)

**In one paragraph.** Yes, within a narrow setting, and not enough to pay. A network that had learned ordering rules from several fields was frozen, its stored rules were removed, and a fixed simple learner read new problems through it. With 4 to 64 labels, new problems were answered more accurately than through a default untrained network of the same shape (+4.4 points at 16 labels). Raw attributes already beat that network; against them the gain is +2.5 ± 1.3, and against a wider, smoother untrained network about +2. By 256 labels the gain over untrained is gone, and no fewer labels were needed to reach 95%. Used as the only view, a network trained on one or two families was worse than an untrained one, because it collapsed to one or two scores; part of the measured gap came from the learner's penalty grid. With the raw attributes kept beside it, the loss was gone at 16 labels and about 2 points for one family at 64 to 256. At the same number of training labels, more *different* families helped, clearly at 64 or more labels and not clearly at 16. It never beat the best hand-made features at any label count by more than noise (it beat the 12 features at 16 labels and logs at 256, but not both at once), and it never paid back its cost.

**Scope.** Every item is three numbers, every answer is a ranking key, and the fact that a key exists is given to all arms. This is multi-task representation learning, of the kind studied by theory, whose assumptions were not checked here ([Tripuraneni et al.](https://arxiv.org/abs/2006.11650), [Du et al.](https://arxiv.org/abs/2002.09434)). No novelty. It is not a test across different instance formats. The author chose the held-out families, so it is not blind. The 11 named R0 rules were checked as optimal, 10 by brute force over orders and Weitzman by dynamic programming ([output](check_keys.txt)). R1's 256 curriculum keys are random formulas, not solutions of known problems. The hand-made features were written by someone who knew the held-out rules, which favours them.

## X9-R0: 7 families from different fields ([code](../../experiments/x9/repr_pilot.py), [scores](score_repr.txt), [paired](paired.txt))
Pair accuracy on three unfamiliar families (Johnson, Weitzman search, jobs with rework) after 16 labels, 8 seeds. The fourth, "two holding costs", is a disguised copy of a training rule and is reported only in the score file.

|representation read by the same fixed learner|accuracy|
|---|---|
|trained on scrambled answers|60.7|
|trained on 1 / 2 / 4 / 7 families|69.8 / 78.3 / 86.1 / **87.9**|
|trained on one family with 7× the data|69.1|
|untrained network|83.4|
|raw attributes|85.4|
|logarithms|88.8|

Exactness of φ₇: it orders 58 / 68 / 74% of 8-item Johnson instances optimally at 16 / 64 / 256 labels, and 7 / 15 / 30% of rework instances.

- φ₇ minus untrained: **+4.4 ± 1.2 points (8/8 seeds)**. On Johnson alone: +8.1 ± 4.0 (8/8).
- φ₇ minus logarithms: **−0.9 ± 1.1**. Level on Johnson too (−0.5 ± 3.2).
- Against 12 hand-made features: +1.4 ± 1.2 at 16 labels, but −1.6 ± 0.3 at 256.
- Against retrieval of the best stored rule, at 16 labels: +3.5 ± 1.9 on the three families, level on Johnson. On the disguised copy retrieval is perfect from 32 labels, as it should be: **memory wins when the problem is an old one, representation helps when it is not** (R0 only; R1 had no retrieval arm, and the reviewer's, with 256 stored keys, beats the network on Johnson at 16 and 64 labels).

**Forecasts:** 8 of 10 events came true; Brier .164. **G1's hit is withdrawn as support for H3-See.** It compared φ₇ with the kernel and the 12 features and left out logarithms, the strongest hand-made arm at 16 labels, which the draft itself calls the expert choice. With logs included, φ₇ beats no more than a practitioner already has. The kernel arm used one untuned bandwidth, and G1 and G2 were judged against it. Better tuned, its gap falls from 13 points to about 2.

**Fresh seeds (reviewer, 8–15):** φ₇ − untrained +4.9 ± 1.6. All 16 seeds: +4.7 ± 0.9 (16/16).

## X9-R1: up to 256 random families ([code](../../experiments/x9/diversity.py), [scores](score_div.txt))
The three families above are development data here. Plain arms are still standardised per feature; only the weighted arms use one global scale alone. So R0 and R1 numbers are not comparable.

|families, 2,000 labels each (readout-weighted arms)|1|4|7|16|64|256|untrained|logs|expert|
|---|---|---|---|---|---|---|---|---|---|
|accuracy at 16 labels|58.3|83.7|83.4|84.6|86.3|86.6|83.0|**88.9**|87.0|
|**plain arms** (the H3-See test)|71.2|83.4|84.6|84.9|85.9|86.1|83.0|88.9|87.0|

The readout-weighted arms with fewer than 32 families consist of the stored rule scores themselves, so they do not satisfy "stored rules removed". The plain arms are the H3-See test.

- ~~Diversity beats volume: +3.1 ± 1.3 points (8/8) at 16 labels.~~ **Withdrawn at that size. Diversity helps at equal labels, mainly with more evidence.** Plain arms, 64 against 7 families at about 14,000 labels: +1.0 ± 1.2 at 16 labels (not resolved), +2.4 ± 1.0 at 64. The weighted arms gave +3.1 ± 1.3 at 16, but D4 did not name the arm and eight fresh seeds gave +0.6 ± 2.6. Over 16 seeds, the plain arms at 64 labels give +2.4 ± 0.7 (15/16).
- **It levels off.** 256 against 64 families: +0.3 ± 0.5. Training steps were fixed, so each family got a quarter of the updates at 256 that it got at 64, and only about 174 of the 256 orderings are distinct. The plateau may come from the budget.
- **It never passes hand-made features at 16 labels.** At 256 it passes logs (+2.8 ± 0.4) and stays below the 12 features (−1.7 ± 0.3). Against logs −2.3 ± 1.3; on Johnson −5.8 ± 1.3. No labels saved at the 95% mark on any family.
- **Forecasts:** 4 of 8 came true (D1, D4, D6, D8); D2, D3, D5 and D7 missed. D6's hit is within noise (+0.4 ± 0.8). Brier .182. D8 was scored on k = 1, 4, 16, 64, 256 as registered; k = 7 sits slightly below k = 4. The stop rule (D1 **and** D2 miss) did not fire.

## What this says about H3-See
|requirement in HYPOTHESES.md|pilot|
|---|---|
|beats an untrained representation|yes against a default one at 4–64 labels; about half as much against a tuned one in R0, and little in R1|
|beats scrambled and undiverse experience|yes|
|gain grows with the number of different families|yes in the mean; the plateau is confounded with the training budget|
|beats the best hand-made representation|**no**|
|pays back its acquisition cost|**no** (no labels saved at 95%)|
|becomes "directly accessible"|**no** (at 2–4 labels it is level with raw attributes or logs)|

**A likely reason, not tested.** One fixed description of *items* has to serve every family. The more varied the families, the more it must become a general-purpose basis, which is what hand-made features already are. What could become directly accessible is a representation of the *problem*: a few observations place it in a learned space of problems, and that position changes how its items are described. That is the next design (X9-R2), tested with the same controls.
