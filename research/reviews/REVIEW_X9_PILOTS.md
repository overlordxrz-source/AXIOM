# Independent review: X9 pilots R0 and R1 (packet items 8-11), 2026-12-19

Reviewer: fresh agent, no shared context. X8 items (1-7) were not reviewed. No existing file was changed. Reading-level
claims refer to [READING.md](../../results/X9/READING.md). "+-" is a t 95% half width over seeds. Unless stated, accuracies are
the mean of Johnson, Weitzman and rework, in points.

## Verdicts

|item|verdict|one line|
|---|---|---|
|8 (R0)|**established with caveats**|Numbers exact and replicated on 8 fresh seeds (+4.9 +- 1.6). About half of the gain is a weak "untrained" baseline; about +2 survives a better one at 16 labels.|
|8, "narrow is worse than none"|**established with caveats**|True when the trained network *replaces* the inputs. With raw inputs or logs kept beside it, the harm is gone at 16 labels and 1.6-2.4 points at 64-256.|
|9 (R1), recorded numbers|**established**|All recompute exactly.|
|9, "diversity beats volume by 3.1 at 16 labels"|**direction established with caveats, size not established**|Fresh seeds give +0.6 +- 2.6 (4/8). Over all 16 seeds it is +1.8 +- 1.4 (weighted) or +1.1 +- 0.9 (plain). The clearer effect is at 64 labels: +2.4 +- 0.7 (15/16).|
|9, "flat after 64", "below logs", "no label savings"|**established with caveats**|Flatness is confounded with a fixed training budget. "Below logs" holds at 16 labels and reverses at 256.|
|10, "stored rules removed"|**fair for R0; not satisfied by R1's weighted arms with k = 1, 4, 7, 16**|Those arms are exactly k stored rule scores. They include phi7w, the comparator in the +3.1 headline. The 64 and 256 weighted arms are full rank.|
|10, leakage|**none that changes a result**|Two disclosures needed.|
|11|**HYPOTHESES.md: yes. X9_DRAFT.md: small fixes. READING.md: no, stronger than the evidence in several places**|See corrections.|

## Evidence

### a. Recomputation from raw files (own code)
3,328 R0 and 4,032 R1 values, seeds 0-7, no duplicates. Reproduced: phi7 - untrained +4.45 +- 1.19 (8/8); Johnson +8.07 +- 4.05;
phi7 - logs -0.88 +- 1.11; 64 families/14k - 7 families (weighted) +3.13 +- 1.26 (8/8); 256 - 64 +0.26 +- 0.49;
256 - logs -2.29 +- 1.31. On regenerated R1 data my learner reproduces the recorded logs and untrained arms with zero deviation (R0: logs arm, zero deviation).

Not in the reading, and it should be:
- **Raw attributes beat the untrained network at 16 labels** (R0 85.4 against 83.4; R1 85.2 against 83.0). "No experience" is best represented by raw. phi7 - raw = **+2.5 +- 1.3** (8/8).
- **The gain over untrained fades with evidence**: +1.7 +- 1.2 at 64, +0.35 +- 0.55 at 256.
- **At the 95% mark phi7 does not need fewer labels than untrained.** Medians: Weitzman 256 against 192, rework 256 against 256, Johnson never for either. Mean over the non-copies: 8 labels *more*.
- In R1, seven random families do **not** clearly beat untrained: +1.6 +- 1.7 at 16 labels, -1.65 +- 0.85 (0/8) at 256.
- `score_repr.py` counts 0 when phi7 fails to reach 95% even if the baseline reached it. Counted symmetrically (512 for "not reached"), savings are -68 per family, not -40.4. The conclusion is unchanged.

### b. Fresh seeds 8-15
R0 and R1 training functions from the repo, with my own learner and scorer.

|comparison|seeds 0-7|seeds 8-15|all 16|
|---|---|---|---|
|R0 phi7 - untrained, 16 labels|+4.4 +- 1.2|+4.9 +- 1.6 (8/8)|+4.7 +- 0.9 (16/16)|
|R0 phi7 - raw, 16|+2.5 +- 1.3|+2.6 +- 1.4 (8/8)|+2.6 +- 0.9|
|R0 phi7 - logs, 16|-0.9 +- 1.1|-0.6 +- 1.5|-0.7 +- 0.8|
|R1 64 fam/14k - 7 fam, **weighted**, 16|+3.1 +- 1.3 (8/8)|**+0.6 +- 2.6 (4/8)**|+1.8 +- 1.4 (12/16)|
|same, **plain** arms, 16|**+1.0 +- 1.2 (6/8)**|+1.1 +- 1.6 (6/8)|+1.1 +- 0.9 (12/16)|
|same, plain, 64|+2.4 +- 1.0|+2.4 +- 1.3|+2.4 +- 0.7 (15/16)|
|same, plain, 256|+1.9 +- 1.0|+1.5 +- 1.1|+1.7 +- 0.6 (15/16)|

D4 did not say which arm would be scored. `score_div.py`, first committed with the reading, uses the weighted arm. That is a natural choice (D1 and D8 name the weighted arms), but the reading should show both, because at 16 labels the recorded gap is three times larger in the weighted arm.

### c. Is "narrow is worse than none" a learner artefact? (R0, 8 fresh seeds)
One-family network minus untrained network, same treatment for both:

|treatment|16 labels|64|256|
|---|---|---|---|
|original (per-feature scaling, penalty 1e-3 to 1)|-11.7 +- 7.2|-10.3 +- 2.8|-8.2 +- 2.2|
|same, penalty grid 1e-5 to 10|-6.8 +- 6.7|-3.6 +- 1.8|-2.9 +- 1.5|
|one global scale, wide grid|-7.0 +- 6.9|-3.4 +- 2.0|-3.1 +- 1.6|
|PCA whitening, variance floor 1e-3|-7.7 +- 9.3|-19.5 +- 8.1|-23.8 +- 8.2|
|PCA whitening, floor 1e-6|**+9.1 +- 3.7**|+3.0 +- 1.8|-4.1 +- 2.0|
|raw inputs appended|**+1.0 +- 1.5**|-2.0 +- 1.3|-2.4 +- 0.9|
|logs appended|**-0.2 +- 1.5**|-1.6 +- 0.7|-1.7 +- 0.5|

- **Per-feature standardisation is not the cause**: one global scale gives the same deficit.
- **The penalty floor inflates it**: 1e-3 is too strong for a collapsed representation. Widening the grid removes about 40% of the gap at 16 labels and about 65% at 64 and 256.
- **The main cause is collapse**: one component holds 99% of the variance of the one-family network (8 to 10 components for the untrained one). It has become one stored score.
- The +9.1 under deep whitening does not rescue it: whitening hurts the untrained network more (83 to 69). The best one-family result without other inputs (78.1) is still below untrained (83.0).
- So the network does see worse *if it is the only view*. A system that keeps its old view beside the new one loses nothing at 16 labels.

### d. Is the gain just a better-conditioned generic basis? Partly
Untrained variants (width 64 or 256, one or two layers, input scale 0.25 to 4, five kernel bandwidths). The variant was chosen per seed on the **training families only**; it always chose width 256 with input scale 0.25.
- phi7 - chosen untrained variant (seeds 8-15): **+2.0 +- 1.1** at 16, +1.4 +- 1.1 at 64, +0.1 +- 0.4 at 256. With that variant fixed, 16 seeds: +2.3 +- 0.7 (16/16), +1.5 +- 0.7, +0.1 +- 0.3.
- So roughly half of +4.4 is baseline weakness. A real part remains at 16-64 labels.
- **The kernel arm was badly tuned.** At bandwidth 0.2 instead of 1.5 the same kernel learner scores 86.0 at 16 labels, not about 75. phi7's lead falls from 13 to +1.9 +- 0.8 at 16 and +0.2 +- 0.5 at 64. Tuning on the training families alone would have avoided this: there bandwidths 0.1, 0.2 and 1.5 score 90.5, 89.8 and 76.0.
- **In R1 the gain nearly vanishes** against the width-256, scale-0.25 untrained network: 64 families/14k +0.5 +- 0.6 at 16, +1.45 +- 0.5 (16/16) at 64; 256 families (weighted) +1.1 +- 0.7 and +1.5 +- 0.7. Seven random families are level or worse (-0.6 +- 0.75 at 16, -1.0 +- 0.55 at 64).
- Dropping Smith's rule (nearest relative of Johnson) costs phi7 1.3 +- 1.1; phi6 - untrained is still +3.6 +- 1.5. The R0 gain is not one rule.

### e. Leakage, seeds, fairness
- **R1 weighted arms keep the stored rules.** `R = V sqrt(eig(W'W))` with W of size k x 32 has rank at most k. phi1w is one number, a monotone function of the one learned key; phi7w spans exactly the seven learned scores (the network's approximations of the stored rules). H3-See requires "all stored memories removed", so phi1w, phi4w, phi7w and phi16w do not qualify. I tested whether this rank limit creates the diversity result: cutting the 64-family arm to 7 directions changes it by 0.0 at 16 and -0.2 at 64. It does not.
- **No retrieval arm in R1.** The best of the 256 *true* stored keys, chosen on the same evidence (seeds 0-7), scores 84.9 at 16 labels against 86.6 for the 256-family network (+1.6 +- 2.9, not resolved), and is above it on Johnson (84.6 against 81.4 at 16, not resolved: 3.3 +- 7.6; 89.9 against 87.3 at 64: 2.6 +- 2.2). At 4 and 256 labels the network wins on the three-family mean (+8.3 +- 6.1, +3.5 +- 0.7).
- **Copy filter works**: no curriculum key exceeds 94.2% agreement. But near relatives remain: up to 15 of 256 keys agree with a held-out key on 90% or more.
- **"256 families" are about 174 distinct orderings** (keys that agree, or exactly reverse, on 99% of pairs counted as the same); "64" are about 52.
- **Seeds**: `len(h)` gives Johnson and "two holding costs" the same stream, hence the same items. Harmless because the copy is excluded. No stream is shared between training and held-out data.
- **"7x the data"** matches labels, not work: both arms take 3,000 steps, but phi7 sees seven batches per step. Its scores are within 1 point of the plain one-family arm up to 16 labels and 1.4 to 2.1 points lower after, so the extra labels of one family add nothing.
- **Hand-made features**: the 12 include log(1-x), which makes rework exactly linear, and they were written by someone who knew the held-out rules. That favours them. Taking the best hand-made arm at each label count favours them again. Not unfair to the negative conclusion, but it must be said.
- **Inference** is over seeds with three fixed, author-chosen families. Nothing generalises to new families.

### f. Documents
- **HYPOTHESES.md**: H3-Search and H3-See are definitions and claim no evidence. No correction required. Recommendation: the "untrained representation" control should also be tuned on the training families.
- **Exactness** is required by H3-See and was measured in R0, but the reading omits it. Share of 8-item instances ordered optimally at 16 / 64 / 256 labels, Johnson: phi7 58 / 68 / 74, untrained 33 / 52 / 67, logs 59 / 67 / 68, 12 features 46 / 66 / 78. Rework: 7 / 15 / 30, 3 / 16 / 29, 5 / 9 / 9, 7 / 29 / 60. On Johnson at 16 labels this favours phi7 over untrained more strongly than pair accuracy does. Nothing is near exact. R1 did not measure it.
- **Papers** (from memory, no network): 2006.11650 and 2002.09434 fit the use made of them. 2202.03483 is, as I recall, a proof for MAML and ANIL in a linear setting. These theorems assume a shared representation that covers the new task. Nobody checked that here.

## Required corrections (exact wording)

READING.md
1. First paragraph, replace "New problems needed less evidence than through an untrained network of the same shape." with: "With 4 to 64 labels, new problems were answered more accurately than through a default untrained network of the same shape (+4.4 points at 16 labels). Raw attributes already beat that network; against them the gain is +2.5 +- 1.3, and against a wider, smoother untrained network about +2. By 256 labels the gain over untrained is gone, and no fewer labels were needed to reach 95%."
2. First paragraph, replace "Experience from one or two families made the network see *worse* than no experience." with: "Used as the only view, a network trained on one or two families was worse than an untrained one, because it collapsed to one or two scores; part of the measured gap came from the learner's penalty grid. With the raw attributes kept beside it, the loss was gone at 16 labels and about 2 points for one family at 64 to 256."
3. First paragraph, replace "It never beat the hand-made features an expert would use" with: "It never beat the best hand-made features at any label count by more than noise (it beat the 12 features at 16 labels and logs at 256, but not both at once)".
4. R0 table: add rows "raw attributes | 85.4" and "logarithms | 88.8", and add the exactness figures above.
5. Scope, replace "All rules were checked as optimal by brute force (200/200 each)" with: "The 11 named R0 rules were checked as optimal (10 by brute force over orders, Weitzman by dynamic programming). R1's 256 curriculum keys are random formulas, not solutions of known problems."
6. R1 table: add the plain arms (71.2 / 83.4 / 84.6 / 84.9 / 85.9 / 86.1 for k = 1, 4, 7, 16, 64, 256) and the note: "The readout-weighted arms with fewer than 32 families consist of the stored rule scores themselves, so they do not satisfy 'stored rules removed'. The plain arms are the H3-See test."
7. Replace the "Diversity beats volume" bullet with: "**Diversity helps at equal labels, mainly with more evidence.** 64 against 7 families at about 14,000 labels, over 16 seeds (8 of them run by the reviewer): +1.1 +- 0.9 at 16 labels and +2.4 +- 0.7 at 64 in the plain arms; +1.8 +- 1.4 and +2.4 +- 0.7 in the weighted arms. The first 8 seeds gave +3.1 +- 1.3 (weighted, 16 labels); 8 fresh seeds gave +0.6 +- 2.6."
8. Add to "It levels off": "Training steps were fixed, so each family got a quarter of the updates at 256 that it got at 64, and only about 174 of the 256 orderings are distinct. The plateau may come from the budget."
9. Replace "The learner was changed (one global scale)" with: "Plain arms are still standardised per feature; only the weighted arms use one global scale alone."
10. "It never passes hand-made features": add "at 16 labels. At 256 it passes logs (+2.8 +- 0.4) and stays below the 12 features (-1.7 +- 0.3)."
11. H3-See table: "beats an untrained representation" -> "yes against a default one at 16-64 labels; about half as much against a tuned one in R0, and little in R1"; "gain grows with the number of different families" -> "yes in the mean; the plateau is confounded"; "beats scrambled and undiverse experience" -> "yes: by a wide margin over scrambled answers or one family (R0), by 1 to 2 points over seven families at 16 labels (R1)". In the R0 table, label the one-family row "7x the data: equal labels, not equal updates".
12. "memory wins when the problem is an old one, representation helps when it is not": add "(R0 only. R1 had no retrieval arm; the reviewer's, with 256 stored keys, is level with the network on the three-family mean at 16 and 64 labels and ahead on Johnson at 64, by 2.6 +- 2.2.)"
13. State that the kernel arm used one untuned bandwidth, and that G1 and G2 were judged against it.
14. "already covered by theory" -> "of the kind studied by theory, whose assumptions were not checked here".

X9_DRAFT.md
15. "A linear readout is the registered meaning of 'direct'" -> "the proposed meaning": the file is headed NOT registered.
16. "is already a theorem" -> "is already a theorem under stated assumptions (diverse tasks sharing a low-dimensional structure that also covers the new task)".
17. The link text "Baxter 2000; Maurer et al. 2016; Tripuraneni et al." points only to Tripuraneni et al. Give the other two their own references.

For X9-R2: tune the untrained, kernel and penalty choices on the training families; add a retrieval arm and a "new view beside raw inputs" arm; name the scored arm in each forecast.

## Not checked
- X8 items. Any paper's text, including GOAL.
- Whether more steps, a wider output or log inputs to the network would move the R1 plateau.
- Fresh seeds for the 256-family arms, the scrambled arm, phi4 and retrieval in R0.
- My training used the repo's `train` functions, so a bug inside them would be shared. I read them and found none.
- Optimality of the R0 rules was read in `check_keys.txt`, not rerun.

Scratch code and outputs: `/private/tmp/claude-501/s/757690537273/scratchpad/x9rev.U86W` (temporary).
