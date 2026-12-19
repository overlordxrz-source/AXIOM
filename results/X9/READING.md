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

**A likely reason, not tested.** One fixed description of *items* has to serve every family. The more varied the families, the more it must become a general-purpose basis, which is what hand-made features already are. What could become directly accessible is a representation of the *problem*: a few observations place it in a learned space of problems, and that position changes how its items are described. That is the next design (X9-R2), tested with the same controls. *(Run since: see X9-R2 below. It did not bear out this hope.)*

## X9-R2: can experience compile a search into one look? ([code](../../experiments/x9/amortise.py), [scores](score_amort.txt); [independently reviewed](../../research/reviews/REVIEW_X9_R2.md), corrections applied 2026-12-19; [own check](check_review_r2.txt))
**Answer: partly, and only for problems of the kind it trained on.** A network was trained on up to 16,384 ranking rules. Given a few answered comparisons from a new rule, it answers new questions in one forward pass: no fitting, no search, no stored rules. On unfamiliar rules from the same grammar it beat logarithms slightly. On Johnson's rule, which the grammar cannot express, it lost clearly. On unfamiliar rules it stayed below the search it was meant to replace at every label count.

Pair accuracy, 3 seeds, 120 unfamiliar rules per seed. Training rules that agreed with a test rule (same column order) or with Johnson, Weitzman or rework (any column order) on 95% or more of 1,500 sampled pairs, either sign, were removed. On fresh pairs the closest rule left agrees up to 96.4%. Copies of a test rule with its columns renamed were not removed: 253 of the 360 test rules have one. Without those rules the lead over logarithms is +1.8 ± 1.2 (over rules, networks fixed).

|arm|unfamiliar rules: 4 / 16 / 64 labels|Johnson: 4 / 16 / 64|
|---|---|---|
|**network, 16,384 rules**|78.7 / **87.3** / 90.4|72.6 / **80.3** / 82.6|
|network, 1,024 rules|78.2 / 87.1 / 90.6|73.2 / 80.6 / 82.4|
|network, 64 rules|78.1 / 86.4 / 89.6|73.8 / 80.2 / 82.1|
|vote among the same 16,384 stored rules|78.9 / 89.4 / 92.2|76.0 / 88.4 / 92.7|
|vote among all 90,150 rules (knows the grammar; ceiling)|79.9 / 94.0 / 99.7|75.9 / 88.1 / 94.1|
|logarithms + fixed learner|77.0 / 85.2 / 88.7|79.9 / 86.8 / 89.4|
|12 hand-made features + fixed learner|78.8 / 88.2 / 93.8|73.9 / 82.8 / 88.7|
|network given another problem's evidence (control)|50.2 / 50.8 / 51.7|50.7 / 50.0 / 49.6|
|untrained network; constant key (controls)|47.6–48.0; 50.2|51.1–51.6; 49.5|

- **Against logarithms at 16 labels: +2.1** (seeds +2.1, +2.8, +1.3). It meets the 2-point bar narrowly, and one seed falls below it. The bar is not resolved: the 95% interval over seeds is ±1.8, and with a fourth seed (reviewer) the mean is +1.96 ± 1.0. Giving the network logarithms as inputs did not help. **Against the 12 features: −1.0**, negative in all three seeds.
- **More experience barely helped in this run.** 64 → 1,024 → 16,384 rules: 86.4 → 87.1 → 87.3. One seed of three goes the wrong way between 64 and 16,384. This does not show that more experience is worthless. The network scores only about 84 at 16 labels on the rules it was trained on, where a vote among them scores about 93. It is limited by its form or its training, and doubling the steps did not help (reviewer, one seed). The 16,384 rules are also only about 4,300 distinct orderings by the reviewer's count (about 6,200 by ours, which treats a reversed rule as different).
- **With many stored rules, remembering beat compiling; with few, compiling won.** At 16 labels on unfamiliar rules a vote among the same rules is 2.1 points better at 16,384 rules and 1.4 at 1,024, but 2.6 *worse* at 64 (±3.2 over seeds; all three seeds agree in sign at each size). On Johnson the vote is better at all three sizes (8.1 at 16,384). The vote is essentially the best possible answer on the rules the network was trained on, so this measures how far the network falls short of its own target. *(Corrected: this first read "remembering the rules beat compiling them", without the 64-rule case.)*
- **On Johnson, outside its grammar, it loses to plain logarithms:** −6.5 at 16 labels, and negative in all three seeds at every label count. A vote among the same trained rules beats logarithms there (88.4 against 86.8), so the grammar alone does not explain the loss. Weitzman and rework can be written exactly in the grammar, so they are removed rules and not outside tests. On Weitzman the network is below logarithms at 16 labels (87.9 against 89.9); on rework the two are level (87.7 against 88.1, one seed of three the other way).
- **It really reads the evidence.** With another problem's evidence it falls to chance. On Johnson, Weitzman and rework this control is contaminated: in 26 of 171 cases the "other" problem was the same rule in the same column order.

**Forecasts:** 4 of 9 came true (E1, E2, E8, E9); E3, E4, E5, E6 and E7 missed. Brier .208. The stop rule (E1 misses) did not fire, but E1 should not be read as more than it is: it names logarithms only, and the 12 features did better. E7's miss depends on what the timer covers; counted as a hit, the score would be 5 of 9 and Brier .152.

**Cost.** About 50 million training labels per network. E7 (pays back within 20,000 problems) was scored a miss at 65,794 problems, but **it is not decided**. The search timer left out answering the questions, while the network's included it. Re-timed by the reviewer with answers included, break-even is about 4,600 to 14,200 problems, which would be a hit. If the search skips duplicate rules, which changes no answer, it is about 59,000 to 189,000. Against a vote among the 16,384 stored rules it is about 21,000 to 74,000. None of these is a like-for-like payback: at 16 labels the network is 6.7 points less accurate than the full search and 2.1 less than the stored-rule vote. *(Our own re-timing, 20,441 to 26,461, repeated the same timer fault and is withdrawn.)*

**Limits.** "Unfamiliar" means a new rule from the same grammar, not a new kind of problem. One network shape, one training length (12,000 steps), 3 seeds; a larger network or longer training was not tried, so the plateau may come from the network or the budget. The smoke test was read before the run. A scoring leak found in it (constant rules counted as always right) was fixed first.

**For H3-See.** A network can learn to turn a few answered comparisons into answers in one pass, without fitting or search. On new rules from its own grammar it was about 2 points better than logarithms and no better than 12 hand-made features; on Johnson it was clearly worse than logarithms. By the standard used for R0 and R1 it is **not** "directly accessible": at 2 to 4 labels it is level with the 12 features. With 64 rules it did better than a vote among them; with 1,024 or more it did worse. Scrambled or undiverse experience was not tried here. This is not evidence of seeing a new kind of problem better.

## X9-R2c: does the network know things the stronger baselines do not? ([code](../../experiments/x9/complement.py), [scores](score_complement.txt), [flexible combiner](complement_gate.txt); POST HOC, not independently reviewed)
**Answer: almost nothing that can be used.** R2's verdict is unchanged. R2's weights were not saved, so the largest network was retrained with the same seeds and code and asked fresh questions. It scores 87.1 at 16 labels on unfamiliar rules (R2: 87.3), and every single answer was kept.

|unfamiliar rules, 16 labels, 3 seeds|value|
|---|---|
|the stored-rule vote's errors that the network gets right|34.8%|
|the same, for an untrained network (guessing)|about half|
|logarithms + 12 features + stored-rule vote, combined|89.66|
|adding the network to that combination|**+0.02** (+0.01, +0.09, −0.06)|
|adding an untrained network (negative control)|−0.01|
|adding the full search (positive control)|**+4.88**|

- The gain is between −0.10 and +0.11 in every cell: four kinds of problem, at 4, 16 and 64 labels. The positive control works on unfamiliar rules at every label count. It does not help on Johnson, Weitzman and rework at 4 labels or on Weitzman at 16, so the null is weakest there.
- **A flexible combiner that can learn when to trust the network** (boosted trees, cross-fitted, unfamiliar rules) gives +0.11 (+0.02, +0.23, +0.10) at 16 labels and +0.08 at 64. The sign is positive in all seeds and the size is of no practical use. The full search adds +5.2 and +6.0.
- **The share of rescued errors is not evidence.** A network that guesses rescues about half of any method's errors. The trained one rescues *fewer*, because its errors overlap with the baselines'.
- **Forecasts:** 1 of 4 (C4); C1 missed narrowly (34.8 against 35), C2 and C3 missed. Brier .169.
- **Scope:** this one network, which underfits its own training rules. It does not show that learned representations in general carry no complementary knowledge.
