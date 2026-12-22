# Review of the I-2 / I-3 assessment and the first I-3 check
2026-12-22. Independent, adversarial review. I shared no context with the author. Reviewed: `research/ideas/I2_I3_ASSESSMENT.md` (unchanged since e14d378), `research/ideas/I3_CHECK.md`, `experiments/ideas/i3_check.py`, `experiments/ideas/score_i3.py`, `results/IDEAS/i3_{0..5}.json`, `results/IDEAS/score_i3.txt`. Repository HEAD 3a20752. No existing file was changed. Scripts and outputs are in `/private/tmp/claude-501/rev_i2i3.n0QR/` (listed at the end).

**Setting for every number below unless stated:** saved X14 `true` networks, unfamiliar (X14) families, 6 seeds × 66 pairs. The per-seed prior, temperature and label weight are read from the committed JSON. ± is a 95% t interval over the six seeds. My script first replays the check's own arms for every pair, with the same random calls. All 792 of 792 pair-population records match the committed values to 0.002. `score_i3.py`, rerun, gives a file identical to `score_i3.txt`.

## Verdicts
- **I-2 section: STANDS WITH CORRECTIONS.** Most cited numbers are right. The boosting claim overreaches for the owner's sharpened wording. Four citations need small fixes (findings 9–14).
- **I-3 section: STANDS WITH CORRECTIONS (major).** The exact form and the value-of-information framing stand. I read the internal links, and they match their sources: F010 (root needs zero price coordinates, the whole policy needs n), F015 (the recovered partitions are exactly the class that fixes optimal root choices), Q2 of the populations note, and Result 4. One caveat: the cost note's V(K) bounds typical tries (a geometric mean), not total tries (theory review, finding 3). The Proposition is correct only without noise, and it is standard (finding 7). Every empirical reading taken from the check has to be replaced (findings 1–6).
- **Exploratory I-3 check: DOES NOT STAND as read.** The code is correct. It reproduces exactly, and the forecasts are scored as written. But three of its headline readings fail controls:
  - "One pair carries several of the 5.6 bits that name one of 48 turns."
  - "The information is missing, not the way of using it."
  - "Selective = random because the interpretations disagree on most items."

## Findings, most serious first

### 1. Major. The labels do not identify turns (positive control).
I imposed a known wrong turn g on surface I of a practised pair. Items, labelled items and pool were all turned before the surface (`Tw['asym'][g]`). This keeps the pool's distribution exactly, so pools cannot see the turn, but labels can. The right member is h0 = the inverse turn.
- The imposed turn costs 19.8 ± 1.7 (78.7 → 58.9).
- The right fitted member brings back only 10.1 ± 1.1 of it (51%), reaching 69.0. So the family does not even contain a faithful copy of the right turn.
- The best of 48 members is h0 in only 11% of pairs. It scores 74.8, which is 5.8 ± 1.0 above the right member.
- The label step commits to h0 in these shares of pairs (chance is 2%):

  |labels|1|2|4|8|16|32|
  |---|---|---|---|---|---|---|
  |commits to h0, check's prior|1%|3%|6%|7%|9%|11%|
  |commits to h0, flat prior|4%|5%|5%|9%|10%|11%|

  The posterior mass on h0 after 4 labels is .06.
- With 32 labels it scores 72.8, which is 3.9 ± 1.0 *above* the right member.
- In the third of pairs where the right member does restore the level (within 5 points), the hit rates are 8% at 4 labels and 14% at 32.
- At home, where the truth is "no turn":
  - 32 labels keep "no turn" in only 23% of pairs (10% with a flat prior).
  - One to four labels do not help (−0.9 ± 1.1 with one label, −0.3 ± 1.0 with four).
- Selection by disagreement, by expected information gain, and by hindsight all hit h0 in 7–11% of pairs.

**Replacement** for "A little labelled information carries most of the gain: 4 pairs give 70% of what 32 give. One pair carries several of the 5.6 bits that name one of 48 turns.":
> "Four labels give about two thirds (66–70%) of the gain that 32 labels give **to this estimator**. The estimator chooses among 48 fitted maps and stops near that family's own ceiling (+8.1 when the choice is cross-fitted). It does not identify a turn. When a known turn is imposed, it picks the right map in 6% of pairs with 4 labels and in 11% with 32, and it then scores above the right map. The same 8, 16 and 32 labels give +10.5, +22.3 and +29.0 by plain kernel regression between raw readings. So the figure measures how fast a 48-map family saturates, not bits that name a turn."

### 2. Major. Forty-seven random rotations give the same gains as the 48 turns. Pure shrinkage gives none.
I built two control families, each put through the identical prior, gap and label steps:
- `rot`: 47 random orthogonal maps in Gaussianised rank space, fitted through the same kernel ridge as the turns, with the identity kept at HID. This is the gate 0 review's ori2.py construction.
- `scal`: the identity shrunk toward the training mean by 47 factors from .30 to .98.

Changed population, minus `net`:

|family|best of 48|best, cross-fitted|4 labels|32 labels|select 4|
|---|---|---|---|---|---|
|turns (the check)|+9.46|+8.06|+4.89|+7.37|+4.99|
|random rotations|+9.49|+8.11|+4.77|+7.50|+5.13|
|rotations minus turns|+0.03 ± 0.47|+0.05 ± 0.62|−0.12 ± 0.34|+0.13 ± 0.29|+0.14 ± 0.95|
|shrunk identity|+0.29|−0.34|−1.46|−2.72|–|

- The practised population shows the same pattern. Rotations minus turns is within ±0.2 for best, cross-fitted best, 4 and 32 random labels and the oracle. For selective asking it is +0.8 ± 0.9 (vote) and +0.6 ± 1.0 (information gain). Every interval covers 0.
- The fitted identity (computed by `turns()` and then overwritten) scores the same as `net` (+0.02 ± 0.02). So the gain does not come from kernel-ridge smoothing.
- With the shrunk-identity family, labels keep the unshrunk identity in only 8% of pairs at 32 labels, and the level falls by 2.7. So the label likelihood prefers shrunk descriptions even when shrinking hurts. That is an estimator bias, but it is not the source of the gain.
- **Reading.** The gain comes from choosing among smooth global re-alignments of the description. Any such family works. This agrees with the gate 0 review (finding 2 there).

**Add after the check's table:**
> "The 48 'interpretations' are interchangeable with 47 random rank rotations fitted the same way: the gains are the same at every label count. So this check does not test interpretations in I-3's sense."

### 3. Major. "The information is missing, not the way of using it" is not separated from estimator and architecture limits.
The owner asked for exactly this separation. The evidence does not give it.
- **Labelled side.** The binding limit is the 48-map family, not the information. Plain kernel regression between raw readings (leave-one-out penalty, as in the gate 0 review's known.py) gives the following on changed populations:

  |labels|regression level|regression gain|turn choice gain|
  |---|---|---|---|
  |8|77.0|+10.5|+5.9|
  |16|88.9|+22.3|+6.8|
  |32|95.5|+29.0|+7.4|

- **Unlabelled side: the pool statistic fails where the answer is known.**
  - At home it picks "no turn" in only 43% of pairs, though the truth is "no turn" in all of them. Committing to its choice costs 5.6 ± 1.2.
  - Over the 48 maps, the rank correlation between −gap and level is .12 at home and .05 on changed populations.
  - On the shrunk-identity family the same statistic tracks level with ρ = .87 and .75. So it mostly measures scale, not orientation.
  - The negative control behaves as it should: with the imposed turn, the right member's weight ratio is 0.86 ± 0.47, so no false information appears.
- **On the practised column, "pools cannot see the turn" holds by construction.** The 48 candidate maps were chosen to be invisible to the practised pools: every `Twist` keeps the practised population exactly (its docstring says so, since the attributes are independent). So do the random rank rotations. This is a tautology, not a finding. It does not carry over to the changed column: the asym-defined turns do not preserve the new populations, so there the question is open.
- **The populations note says the answer depends on the surfaces, not on the pools alone.** By Result 3 and its corollary, lopsidedness tells attributes apart only as far as the usual bends are limited. It depends on the pair (population, usual bends). This check does not vary the surfaces.
- **The project's own idealised model gives both answers.** `experiments/x16/orient_model.py` works on true attributes, with everything perfect except orientation. Its "paired" reader does not know the population, sees both pools, and takes the relative turn under which their distributions agree best. In `results/X16/orient_model_300.txt` (n 64), it beats the habit reader by 6.6 at bend 0 (86.0 against 79.4) and does not at bend .2 (76.7 against 78.1). The bend of the real surfaces is not measured.
- **"Fits the theorem" cannot be confirmed.** The `weighted` arm averages distance matrices scaled by the identity's median. That is not the Bayes action for the percentile-rank score. And the weight ratio of 1.18 ± 0.36 has an interval that covers 1 (rotations: 1.04 ± 0.50).

**Replacement** for "**Verdict for this testbed:** *the information is missing, not the way of using it.* Neither weighting nor selective asking can create information the pools do not have.":
> "**Verdict for this testbed: not discriminated.** This weighting draws almost nothing from the pools. But its pool statistic fails where the answer is known: it picks 'no turn' in 43% of practised pairs, and committing to it costs 5.6. On the labelled side the 48-map family, not the information, is binding: 32 labels give +7.4 here and +29 by plain regression. Whether the pools of a changed population carry the turn depends on the family of surfaces and its bends (populations note, Result 3), which this check does not vary."

**Replacement** for "The unlabelled pools carry almost no information about the turn: the truly best turn gets only 1.18 times its prior weight. This fits the theorem: weights cannot be better than their information.":
> "This weighting raises the best map's weight to 1.18 ± 0.36 times its prior, which is consistent with no information extracted. It does not show that the pools hold none, because the same statistic fails where the answer is known."

**Summary table row.** Replace "The information is missing, not the way of using it" with "not discriminated: the pool statistic fails its own check, and the 48-map family limits the use of labels".

### 4. Major. "Selective = random" is a property of the vote-disagreement criterion, not of the testbed.
I reran the selection with two more criteria, using the same likelihood. Changed population, minus random asking at equal budget:

|selection|4 labels|8 labels|16 labels|
|---|---|---|---|
|vote disagreement (the check's)|+0.10 ± 0.62|+0.68 ± 0.53|–|
|expected information gain (BALD, standard)|**+1.13 ± 0.39**|**+0.94 ± 0.46**|+0.54 ± 0.45|
|hindsight greedy oracle (uses scored items)|**+3.87 ± 0.87**|+2.85 ± 0.73|–|

- At home, expected information gain gives +0.93 ± 0.49 at 4 labels and +0.91 ± 0.32 at 8.
- The oracle uses the scored items, so it is biased upward, roughly by the best-minus-cross-fitted gap (1.4 ± 0.3). After that, choosing which 4 questions to ask is worth very roughly 2.5 points. The defensible lower bound is expected information gain, which uses no scored items: +1.1 ± 0.4.
- **Ties are not the cause.** Selection steps with a zero criterion: 0 at 4 and 8 labels. The posterior does not collapse either. On changed populations the top weight is .55 after 1 label and .54 after 4.
- **"Different partners for two thirds of items" is not decision relevance.**
  - The network's top choice is the true partner for only 4% of items (8% at home).
  - Two almost identical maps already disagree on 12% of items. The identity and the fitted identity differ in level by 0.02, yet choose the same partner for only 88% of items (93% at home). The identity and its 0.9 shrink agree on 87%.
  - The vote criterion uses hard choices among 32 candidates. It is not the value of information.

**Replacement** for the third bullet:
> "Asking where the votes of the weighted interpretations disagree is not better than random asking (+0.3, +0.6, +0.1 at 4, 8 and 16). A standard criterion, expected information gain under the same likelihood, is better by about one point at 4 and 8 labels (+1.1 ± 0.4 and +0.9 ± 0.5; reviewer's rerun). A hindsight choice of the 4 questions gains 3.9 more than random. So the choice of questions matters here, and the vote criterion is weak. The 'two thirds disagree' figure does not measure decision relevance: two almost identical maps already disagree on 12% of items, because the top choice is right for only 4% of items."

Delete "Selective asking pays only where most questions would not change the action": it was not shown.

**Summary table row.** Replace "no gain over random asking here, because the interpretations disagree on most actions" with "vote disagreement: no gain over random; expected information gain: about +1 at 4 and 8 labels".

### 5. Major. At home, the best-of-48 gain is mostly real, not selection bias.
The assessment says "choosing among 48 on the scored items gives +2.9. Most of that is the bias of taking the best of 48 noisy scores, not a real error of the habit." I chose the map on half of the 64 items and scored it on the other half. That keeps +2.0 ± 0.7; the bias is 0.9 ± 0.2. Random rotations give the same (+2.1). On changed populations, cross-fitting keeps +8.1 of the 9.5.

**Replacement:**
> "...gives +2.9. Choosing on half the items and scoring on the other half keeps +2.0 ± 0.7, so about two thirds is real. Some smooth global re-alignment beats the network's own description even at home, and 47 random rotations do the same (+2.1). So about 2 points of the gain on changed populations are available at home as well."

### 6. Minor. The practised population is missing from the assessment's table.
At home:
- Four labels do not help (select −0.3, random −0.5).
- 32 labels give +1.2 while keeping the true answer ("no turn") in only 23% of pairs.
- Q3 passes by 0.1 (−0.4 against a bar of −0.5, ± 0.5). Q2 misses by 0.1. Both are inside the noise.

**Add** a practised-population column, with the sentence: "At home four labels do not help, and 32 labels gain +1.2 while rarely keeping the true answer."

### 7. Minor. The Proposition is correct without noise, but it is standard, and "one labelled pair settles it" has narrow conditions.
- **It is the standard construction.** D(r) is the orbit of c_P(g⁻¹r) under a finite group, that is, the usual invariant obtained by dividing out the group. It is well defined because left multiplication by an element of Hol(P₀) permutes the orbit.
- **The fixed-point condition is in the wrong place.** It is not needed for "different items get different sets"; a distribution of c(r) without atoms is enough. Fixed points matter for |D(r)| = |Hol| and for the labelled pair.
- **Consequence (i) is already in the reviewed note.** The populations note's Setting, as corrected after finding 2 of the theory review, says that a one-surface reader has no ceiling for list matching when the closed chains at every P form a finite group. In the note's model, with one surface composed with bends and the 48 symmetries, at most 48 maps preserve P, so Hol is finite.
- **"Suffices for list matching" holds only without noise.** With noise, taking the closest of |Hol| namings raises false matches as |Hol| grows (multiple comparisons). So carrying |Hol| interpretations has a matching cost, not only a storage cost.
- **"One labelled pair settles it" fails in these cases:**
  - descriptions are noisy, so several pairs are needed;
  - the labelled item is fixed, or nearly fixed, by some non-identity element;
  - the label is an answer, not a partner. In rule transfer a yes/no answer carries at most 1 bit, so at least ⌈log₂|Hol|⌉ answers are needed in the worst case;
  - the maps are only fitted (finding 1);
  - the ambiguity is continuous or only approximate.
- **The check's "5.6 bits for 48 turns" counts the experimenter's family.** That is separate from the Proposition, whose Hol is finite in the note's model. In the check, 47 random rank rotations keep the practised population exactly, as the turns do, and give the same gains (finding 2). So the data do not single out the 48 turns. "5.6 bits" is the size of the hypothesis family, not the information needed.
- **Known concepts it should cite.** The number of labelled examples needed to identify a hypothesis is the teaching dimension (Goldman and Kearns 1995). Asking only until the decision-relevant class is known is equivalence-class or decision-region determination (Golovin, Krause and Ray 2010, EC²; Javdani et al. 2014). The latter is the strong active-learning baseline the owner asks for.

**Replacement** for consequence (ii):
> "...log₂|Hol| bits. Without noise, one labelled pair settles it, provided its item is fixed by no non-identity element of Hol. With noisy descriptions, or with labels that are answers rather than partners (at most 1 bit each), more are needed: at least ⌈log₂|Hol|⌉ answers in the worst case. With noise, carrying |Hol| namings also costs some matching accuracy."

### 8. Minor. Hidden costs and tautologies in the I-3 section.
- "Weights cannot be better than their information" is true of any weights. Used as an explanation, it cannot tell missing information from a weak estimator (finding 3).
- The `weighted` arm is not a Bayes action for the score (finding 3), so it cannot illustrate the calibrated-weights theorem in either direction.
- Labels carry a second hidden cost. The prior, temperature and label weight were set with true partners on ten other populations. That is legitimate, and it is stated, but "without labels" means "without labels on the test pair".

### 9. Major for the sharpened I-2. Boosting needs the target answers.
The assessment was written before the owner sharpened I-2, so this is a correction for the new wording, not an error at the time. "So in classification, I-2's constructive part is a theorem" holds for the ledger's first wording ("without being given that superior mechanism as a training target"). It does not hold for the sharpened one ("without access to the correct target answer"): boosting uses the true labels at every round. Two further points:
- Schapire 1990 combined learners by filtering (recursive majority of three). Reweighting is AdaBoost (Freund and Schapire 1995/97).
- The precise complementarity form is the minimax equivalence (Freund and Schapire 1996). Weak learnability on a sample holds exactly when some *weighted* vote of base hypotheses has margin at least 2γ on every example. This speaks directly to "the majority vote also fails": a weighted vote can succeed where the plain majority fails. If no weighted vote of the available mechanisms is right everywhere, vote-type combination is impossible, and new mechanisms must be built.

**Known work missing for target-free combination:**
- Unsupervised ensemble learning: Dawid and Skene 1979; Parisi et al. 2014 (spectral meta-learner); Platanios et al. 2014/2016; data programming (Ratner et al. 2016). Combination is identifiable, up to relabelling, when sources err independently given the truth and beat chance. It is not identifiable in general without such structure.
- Checkable solutions give target-free validation. X6 and X8 have checkers.

**Replacement:**
> "Constructing a strong classifier from weak ones without a strong teacher is boosting (Schapire 1990 by filtering; AdaBoost by reweighting). It uses the true labels at every round, so it answers the ledger's first wording, not the sharpened one. Its condition, by the minimax theorem, is that some weighted vote of weak hypotheses has positive margin on every instance: a precise complementarity condition. Without labels, combination is identifiable only under extra structure, such as errors that are independent given the truth (Dawid–Skene; Parisi et al. 2014), or solutions that can be checked."

**Summary table row.** Replace "**proved for classification** (boosting)" with "**proved for classification with labels** (boosting); target-free only under extra structure".

### 10. Minor. X16 Gromov-Wasserstein row.
"Gromov-Wasserstein started from the network's match: −9.5, … worse than either source." In `results/X16/both_summary.txt`:
- gw+net: −9.4 ± 1.5 (changed) and −9.8 ± 1.5 (practised).
- GW alone: −9.3 ± 2.2 and −10.3 ± 2.0.

So it is about as bad as GW alone, not worse than both sources. It also comes from the first `both.py`, which the gate 0 reading says "says little".

**Replace with:**
> "Gromov-Wasserstein started from the network's match: −9.4, about as bad as GW alone (−9.3). Starting it from the better source did not help."

The per-pair choice numbers (+2.6 best possible, +0.0 by forecast) match `score_g0.txt` line 185.

### 11. Minor. The X8 recount: right, but its wording overstates.
The recount is in no committed file. I redid it from `results/X8/run/order*.jsonl`, counting a cell as solved when the rule was found and passed its full audit. Training: 30 cells solved; memoryless search solved all 30; 5 were solved by one arm alone. Held out: 2 were solved by one arm alone, both by the random library. All three counts are reproduced. But:
- The 5 are one family (T7) in all five orders.
- The 2 are one rule (H4, order 3) counted at checkpoints 4 and 7.
- The textbook arm is excluded.

**Replace with:**
> "Training: memoryless search solved all 30 family-order cells that any search arm solved; the 5 it solved alone are T7 in every order. Held out: the only case solved by one arm alone is one random-library rule (H4, order 3), counted at two checkpoints."

### 12. Minor. The X5 caveat is understated.
The report says the mechanism, the relation and the places were all supplied, and that adder plus undo at the right place "is x−y by construction".

**Replace** "But we supplied where 'undo' may act" with:
> "But we supplied the parts, the relation and the three places. The system chose among three places and fitted symbols."

### 13. Minor. X9-R2c status.
Its section in `results/X9/READING.md` is headed "POST HOC, not independently reviewed". The numbers are right: +0.02, flexible combiner +0.11, positive control +4.88, and "about half" rescued by guessing. Add "(post hoc, not independently reviewed)".

### 14. Minor. E003 row.
E003's learned keep/partial/abandon selector was 5× worse than the best static choice. "About as good as a fixed rule" fits E002 only (1.10×). That strengthens the negative.

**Replace with:**
> "E002: saving only from one kind of instance; the learned selector was about as good as a fixed order. E003: the learned selector was 5× worse than the best static choice."

### Items checked and found right
- **The I-2 exact form is right for coverage value.** Add that coverage is the value under perfect per-instance selection, which the assessment itself says needs the answer. So it is the ceiling, and for any realisable combiner the marginal value is smaller and can be negative.
- **X6** (13–33-fold; composing two correct pieces not tested) matches its report. So does **X16's** per-pair choice.
- **Literature, from memory only:**
  - Fréchette, Kotthoff et al. 2016 (Shapley values for portfolios) and Xu et al. 2012 (marginal contribution) are described correctly. The Xu et al. link points to the 2016 paper.
  - Krogh and Vedelsby (NIPS 7, printed 1995) is described correctly. They also proposed asking where ensemble members disagree, an early form of I-3's selective asking that is not cited.
  - Wood et al. 2023 (JMLR 24) is correct.
  - Query by committee is correct (the original is Seung, Opper and Sompolinsky 1992). The Freund et al. remark fits my memory but is unverified.
  - Howard 1966 and Dym et al. 2024 (weighted frames) are correct.
  - Nothing is claimed as new without a "novelty unconfirmed" flag.
- **Forecast scoring.** Each of Q1–Q7 is scored as written in `I3_CHECK.md`: changed population by default, practised for Q3, ratio of mean gains for Q6. 3 of 7 are true; Brier .174. The rerun is identical. Q6 is true only because the 48-map family saturates (finding 1).

## Recommendations: justified?
- **I-3 → candidate X16 gate 3 on rule transfer, or an F010-type decision problem.** The direction is justified, but not for the stated reason: the check showed neither "information missing" nor "every question relevant". The stronger reason is that in the matching check the 48 interpretations are not singled out by the data: random rotations behave the same. So no lower bound or exact oracle is defined there. I recommend the F010-type problem first, because its hypothesis set and action partition are known exactly. That gives exact lower bounds and an exact optimal oracle. Any such test should include:
  - a known imposed interpretation, with its hit rate reported;
  - a random-family control;
  - a flexible-estimator ceiling on the same labels;
  - expected information gain and EC²/decision-region selection as comparators;
  - a hindsight oracle.
- **I-2 → an arm of X17.** Justified. Structured partial answers *with checkers* (X6, X8) are the lever for identifiability without the target. Boosting is a with-labels baseline only.
- **Recursion deferred.** Justified.

## What I could not check
- **Whether the pools carry the turn under a better estimator.** On the practised population they carry none, by construction. On changed populations the truth is unknown. A real test needs a population or surface family where the pools provably determine the correspondence (dependent attributes, or a known map that does not preserve the population), with the surfaces' bend varied.
- **A positive control on changed populations.** `Tw['asym']` turns do not preserve those populations. Not attempted.
- **The literature.** Checked from memory only; no paper was opened, since there was no network access. The Lancaster label-switching report was not identified.
- **The source of the X8 recount.** It is not in a committed file. I recounted from the raw records.
- **Later files.** `research/ideas/I2_I3_THEORY.md` and `experiments/ideas/i2_toy.py`, written after the assessment, were not reviewed.
- **Limits of my oracle.** The hindsight oracle uses the scored items (biased upward by up to 1.4) and is greedy, so it is not globally optimal. The rotation and shrinkage families reuse the turns' prior, temperature and label weight, without recalibration.

## Scripts I ran
All are in `/private/tmp/claude-501/rev_i2i3.n0QR/`. Python runs were nice 19, one at a time, about 1 minute per seed.
- `rep/`: `i3_check.py 0` rerun to scratch. Identical to the committed `i3_0.json`.
- `probe.py SEED` → `out/probe_SEED.json`. It runs `i3_check.py`'s definitions (`exec` of the file up to `RHO, BETA, LAMS`) and reads ρ, β, λ from `results/IDEAS/i3_SEED.json`. For every pair it:
  - replays the check's arms and asserts a match;
  - keeps the fitted identity;
  - builds the `rot` family (`ROTS[HID]=eye`, others `ortho_group`, fitted by the same kernel ridge) and the `scal` family (`mu + a*(d-mu)`, a = .30–.98);
  - for each family: cross-fitted best; gap diagnostics; random labels at k = 1, 2, 4, 8, 16, 32 with the check's prior and a flat prior; vote, BALD and greedy-oracle selection;
  - runs raw-reading and description-correction kernel regression with 8, 16 and 32 labels;
  - runs the positive control: `inst2(..., g)` turns x, l and the pool with `Tw['asym'][g]` before surface I, with h0 = `INV[g]`.
- `summ.py` → `out/summary.txt`; `diffs.py` → `out/diffs.txt`, the paired differences.
- `x8count.py`: the X8 recount.
- `score_rerun.txt`: `score_i3.py` rerun, identical to the committed file.
