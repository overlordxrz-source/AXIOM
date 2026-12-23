# Review of X16 gate 2 (results/X16/READING_G2.md)
2026-12-23, at commit 6db5872. Independent, adversarial; no context shared with the author. Brackets are 95% intervals (seeds and families resampled together, populations too when there are more than three). "Own population" means the changed population a `spec` network practised.

|question|verdict|
|---|---|
|1 Integrity|**Sound.** Right networks, right seeds, right populations; interruption and new runner changed nothing. Gap at 6db5872: 9 of the 18 networks not in git and no hash recorded; a hash list added since matches all 18|
|2 Scoring|**Reproduced** with my own code; fixed verdicts applied as written|
|3 Is the main negative real?|**The number is real and I found no code fault. The reading of it is too strong.** From a random start `spec` settles into a description that is about 90% blind to turns. Started from `home`'s weights instead, the same network reaches a lower value of the same training loss in two of three seeds (a tie in the third) and matches better on trained kinds. So the starting point matters, and `spec` did not reach the best its own objective allows|
|4 After-the-fact claims|**Figures right, two sentences wrong.** "Pays off in one population only" fails on trained kinds. "Easier even without practice" holds for conventional methods, hardly for networks trained without pairs|
|5 Consequences|**Closing is allowed by the plan's table, but the reading leaves out rule (c) of the same section**, one rescue attempt per negative. The sentence on X14's scope is unfair to X14|
|6 Claims|Nine replacements below|

**Overall: the registered verdicts stand. The interpretation and the closing argument need correction before anything is built on them.**

## Final version. It replaces drafts 712a2b6 and 78479ee
**My mistake:** I removed the "in progress" line before my last checks, and `READING_G2.md` was corrected (2927240) from that draft. These sentences, taken from it, are wrong or too strong and need changing again:
1. Header, `"easier even without practice" (true for one method only)` → `"easier even without practice" (true for the conventional methods, hardly for networks trained without pairs)`.
2. Point 3 → the text under replacement 5 below. X14 found the same fall for Isomap and PCA, and "methods that use orientation" was my guess, not a result.
3. Point 6 → "**The "price at home" is not shown to be a trade-off** between breadth and precision. It is most of what pairs are worth there (11.2 of 12.3 points; 14.0 of 23.6 on trained kinds), and `varied` hardly learned to orient."
4. "The likeliest cause now is optimisation from a random start." → "A likely cause is training from a random start; how much is optimisation, and how much the objective or the populations, is open."

**For the rescue run:** practice on the changed population made the warm networks *more* turn-blind than `home` was (finding 1). So look at orientation as well as the matching score, and compare the total training loss with `spec`'s.

## Findings, most serious first

**1. "Cannot learn it" depends on where training starts (new runs, exploratory).** I took X14's `home` networks for seeds 0, 1, 2 (16,000 steps at home) and trained each for 1,050 more steps on `spec`'s population (peak rate 5e-4, the same loss, data generator and rules).

|own population, 66 pairs per seed|`home` before|`spec`, 16,000 steps|warm, 16,000 at home + 1,050|warm − `spec` (seeds 0, 1, 2)|warm − `home`|
|---|---|---|---|---|---|
|trained kinds|73.1|78.2|**81.0**|+2.9 [0.8, 4.8] (+1.0, +3.6, +4.0)|+7.9 [5.1, 10.8]|
|X12's spent unfamiliar families|64.3|66.0|67.7|+1.7 [−0.2, 3.8] (+0.8, +2.9, +1.2)|+3.4 [0.9, 6.0]|

|training quantities on identical batches (150 steps, no updates; seeds 0, 1, 2)|`spec`|warm|
|---|---|---|
|total loss|3.008 / 3.110 / 3.220|3.001 / **3.014** / **3.138**|
|pair loss|2.488 / 2.585 / 2.663|2.438 / 2.419 / 2.500|
|energy term|.048 / .054 / .058|.091 / .118 / .142|
|nearest of 24 correct|.159 / .148 / .138|.190 / .208 / .201|

- **`spec` stopped above a loss that is reachable** in seeds 1 and 2; seed 0 is a tie. That is a failure of training from this start, at least there, not a limit of the network.
- Extra steps are not the reason: `spec` continued for 1,050 steps on the same schedule moves by −0.1, −0.1 and −0.2 (trained kinds). `varied_long` ends at .153 to .154 after 48,000 steps.
- **It is no cure.** The gain over `home` is about a fifth of the loss on X12's families and under half on trained kinds, so it would not reach "practice is the main cause". The lead over `spec` on X12's families is not established.
- **Practice there still pushes towards turn-blindness.** Share kept in a wrong turn (finding 2): `home` .84, .65, .64; warm .90, .71, .72; `spec` .94, .88, .91. On X12's families the best of 48 turns falls in all three seeds (77.2 → 74.1, 74.6 → 73.3, 73.1 → 70.6). So part of the pull may lie in the objective or in the populations. How much is optimisation is open.
- *Limits:* three seeds; not the registered families; not registered. The warm networks lose 5 to 8 points at home on trained kinds. I had predicted at least 3 above `spec` (.45 trained, .30 unfamiliar): both missed.

**2. What `spec` learned: matching without orientation.** I showed the true partner in each of the 47 wrong turns (trained kinds, 6 seeds, 40 pairs each).

|network, population|natural partner|partner in a wrong turn|share kept above chance|
|---|---|---|---|
|`home`, home|90.6|61.5|.28|
|`spec`, own|77.9|75.1|**.90**|
|`spec`, home|74.5|66.9|.69|
|`varied`, `spec`'s populations|77.1|74.4|.90|
|`home_none`, `spec`'s populations|66.4|64.5|.89|

- This explains three things the reading leaves unconnected: rules on the other surface at chance for `spec` (50.7) although matching is above chance; almost no gain from the best of 48 turns on trained kinds (+0.9, against +9.7 for `home` there); and no fall for `spec` between populations.
- The share depends on the population as well as on the network (`home_none` .89 there, .63 at home), so it is not all learned.
- **I found no cheap reading of `spec`'s description that matches well on its own population.** On trained kinds the best of 48 turns gives 79.3 and the best of 48 rotations 78.6, against 78.4 as it stands; for `home` there 83.3 and 83.0 against 73.6.
- Training curves agree. In a 4,000-step pilot `home` passes .16 at step 2,000. In the counted runs it stands at .23 to .24 by step 6,500 (earlier lines are not kept) and ends at .39 to .41. `spec` ends at .135 to .163, and `varied_long` stays there for 48,000 steps.
- **So gate 2 did not test the habit explanation.** That needs a network that has learned to orient on the changed population, and `spec` barely did (the true partner leads a wrong turn by 2.8 points).

**3. The reading leaves out trained kinds, where the picture differs.** Same files, same scoring:

|contrast|unfamiliar families|trained kinds|
|---|---|---|
|`spec` − `home`, own population|+1.2 [−1.5, 3.8], 8% of the loss|**+4.8 [2.2, 7.6], 28% of the loss**|
|`spec` − `home_none`, own population|+1.8 [0.5, 3.2]|**+12.6 [8.0, 17.1]**|
|`varied` − `varied_none`, fresh (seeds 0–2)|+2.2 [0.7, 3.6]|**+10.5 [6.3, 15.0]**|
|`home` − `home_none`, home|+12.3 [9.5, 15.3]|+23.6 [19.5, 27.8]|

The pair term does pay off on changed populations. What fails is carrying that to unfamiliar families. Also, the registered interval reaches +3.7, so a gain of 3 is not excluded; the verdict is a rule on the point estimate.

**4. The closing argument is incomplete.** Section 8's outcome table does say "Close the testbed" for "cannot be learned". The same section, "Restructure" (c), says: "Every negative gets one rescue attempt aimed at its likeliest cause, then closes." The reading cites the first and not the second. The table's reason, "this network or its reading of 64 numbers is the limit", is also not what was shown: the registration lists optimisation too, and finding 1 shows that the starting point matters. Closing for priority is a fair choice, but it must be stated as one. **The natural rescue is cheap:** start from `home`, practise on `spec`'s population for the full 16,000 steps, six seeds, about 2.5 hours in one lane at the speed logged here.

**5. "X14's population is easier even without practice" holds for conventional methods, hardly for networks without pairs.** Home population minus `spec`'s populations, unfamiliar families: Gromov-Wasserstein **+12.2 [5.0, 18.6]**; `home_none` +2.2 [−0.9, 5.2]; `varied` +1.4 [−1.9, 4.6]; `spec` +0.6 [−2.2, 3.4]. On trained kinds `spec` finds home *harder* (−3.6 [−6.4, −0.8]). X14's reading already reported this pattern for its changed populations (Gromov-Wasserstein −10.7, Isomap −8.3, PCA −7.1, `none` −1.0), so it is not new. My guess, untested: these methods depend more on orientation.

**6. Missing information is played down by selective quotation.** 95 to 98 is the unbent case. The registration also gives 90, 96 and 86 for moderate bends, and the [calculation it links](../../results/X16/orient_model_300.txt) gives 84.5, 92.5 and 80.0 for stronger ones. There the informed reader orients 55, 75 and 46% of pairs alike, against 99% at home. Orientation is much scarcer in these populations.

**7. The "price at home" is not shown to be a trade-off.** On unfamiliar families it is 11.2 of the 12.3 points that pairs are worth there; on trained kinds 14.0 of 23.6. `varied` at home (67.0) is only 1 to 2 points above networks without pairs (65.8 and 65.6). It hardly learned to orient, so nothing shows that breadth was bought with precision. The plan's row "a price at home → keep several specialised descriptions" must not be drawn from this. Questions 4 and 5 are limited in the same way.

**8. The +1.8 survives a fairer comparison.** Against `varied_none`, which did practise changed populations: +1.6 [0.2, 2.9], seeds 0–2. The `ci` function in `after_g2.py` draws six seeds where only three exist and does not resample populations, so the reading gives two intervals for one quantity (+2.2: [0.7, 3.6] and [1.0, 3.3]). Use the first.

**9. A simpler account, as far as it goes.** I tabulated five properties of all 16 populations. Home is the most extreme on two: all three attributes clearly lopsided (smallest skewness .69, next .29), and shape furthest from its own mirror images and relabellings after scaling (.051, next .030). That fits "home is the population where orientation is easy to read, so training finds it". But **among the other 15 populations no property tracks the pair gain on unfamiliar families** (rank correlations at most .23 in size; on trained kinds one does, equal spread of the three attributes, +.59), and raw asymmetry does not single out home (fourth largest). It rests on one population and is a hypothesis. The average spread of the attributes does track the level of `home_none` and `varied` (−.83).
Home is also special as a place to *practise*, not to be tested: `varied` − `varied_none` there is +2.0 [0.2, 3.7], as everywhere else.

**10. Provenance.** Untracked: `3,4,5_varied`, `0,1,2_varied_none`, `0,1,2_varied_long`. X14 had a hash list; at 6db5872 X16 had none. **Fixed since:** `results/X16/NETWORKS.sha256` matches all 18 files. It was written after scoring, so for the time before that my replay is the evidence. The registration's table also omits `x14.py`, `test14.py`, `x12.py` and `align.py`, on which everything depends; git shows them unchanged since registration.

**11. A registration sentence says too much.** "Reproduces X14's networks bit for bit": `check` compares two functions over 12 steps, not X14's saved networks. My replay supports the intent (below). Note it in `DEVIATIONS.md`.

## Exact sentence changes in READING_G2.md (against the version at 6db5872)
1. **Title.** "practice on the changed populations does not bring the matching back" → "**16,000 steps of practice from a random start do not bring the matching back on unfamiliar families**".
2. **"What was shown: this network … did not learn it on three changed populations."** → "What was shown: from a random start, this network did not recover it in 16,000 steps on unfamiliar families in three changed populations (+1.2; a gain of 3 is not excluded). On trained kinds it recovered 28% (+4.8 [2.2, 7.6]). The 48,000-step arm practised ever-new populations, not these three. A reviewer's short runs from X14's weights did better than `spec` on trained kinds, so the starting point matters; how far this carries to unfamiliar families is open."
3. **Point 1** → "**The leading explanation from gate 0 was not tested.** I expected the loss to be mainly unfamiliarity (.55). `spec` barely learned to orient surfaces, even on its own population and trained kinds (a partner in a wrong turn scores 75, the true one 78), so its failure says little about habit."
4. **Point 2, bold sentence** → "**After the fact, not registered: on unfamiliar families, practising with pairs pays off strongly only for networks trained and tested on X14's population. On trained kinds it pays off everywhere (+12.6 [8.0, 17.1] on the changed populations, +10.5 [6.3, 15.0] on fresh ones).**" And "+2.2 [1.0, 3.3]" → "+2.2 [0.7, 3.6]".
5. **Point 3, heading and conclusion** → "**X14's population is easier for conventional methods**, as X14 had already found (here Gromov-Wasserstein: 68 against 55 to 56). Networks trained without pairs barely differ (+2.2 [−0.9, 5.2]). So the changed populations are not harder for every method without practice, and why these methods differ is open."
6. **Point 4.** "stay good everywhere (near rules 84 to 86%)" → "stay good everywhere for networks that practised pairs (84 to 86%; 79 to 80% without)".
7. **Point 5** → "**Missing information may be part of it.** The idealised calculation gives a reader who knows the population 95 to 98 without bends, 86 to 96 with moderate and 80 to 93 with stronger ones, against 99.8 at home."
8. **Consequence for X14.** "Its *scope* is narrower than its wording suggests: the gain from pairs was shown in one population and, with the same training, does not appear at that size in three others." → "Its corrected reading already limits the matching gain to the one practised population. Gate 2 adds that the same training from a random start does not produce a gain of that size on unfamiliar families in three others."
9. **By the plan.** After "I follow it: the testbed … closes here" add: "The same section also grants every negative one rescue attempt at its likeliest cause. A likely cause is training from a random start (a reviewer's short runs from X14's weights reached a lower training loss in two of three seeds), and the attempt would be to start from X14's networks. I [make it / skip it for priority, because …]." Delete "or its reading of 64 numbers is the limit" as a finding; it is the plan's wording, not a result.
Add to question 3: "The price is most of what pairs are worth at home (11.2 of 12.3 points; 14.0 of 23.6 on trained kinds). `varied` hardly learned to orient, so this does not show a trade-off between breadth and precision."

## What I checked
- **Integrity.** The four registered hashes match. Both timestamps (21:01:24 and 21:01:25 GMT, 20 December) carry the registration's digest; training began 21:01:46. Raw results were committed at 04:02:55, before `score.txt` (04:03).
- **Networks.** I replayed 48 saved records (trained kinds, all arms, all seeds): 960 values, largest difference 0; comparing `spec` with the saved `varied` or `home` values instead gives largest differences of 4 to 26 points. Each `spec` network reproduces its training-log score on its own population within about .01 (.157, .156, .135, .165, .142, .142). This alone does not identify the population: in seeds 2, 4 and 5 another changed population scores as high. The identification rests on `SPEC[seed % 3]` in the code, the training replay of seed 0, and the logs pairing up by population (.160/.163, .149/.150, .135/.136).
- **Interruption.** The interrupted and repeated logs agree digit for digit (22 lines for `0 varied_long`, 6 for `4 spec`).
- **Training code.** With `train16.py`, 1,000 steps of `0 spec` reproduce its log line exactly. On the home population, seed 90, steps 500 and 1,000 reproduce X14's *cloud* log exactly. So cloud against Mac is not the cause.
- **Populations.** Training draws items, pool and both surfaces of a pair from one population; evaluation uses the same `new0`, `new2`, `new3` functions and the same 128/64 pool sizes.
- **Scoring.** Questions 1 to 5: +1.16 [−1.53, 3.78], share .083; +0.33 [−2.65, 3.29]; +11.18 [8.47, 13.80] and +10.69 [7.18, 14.17]; +0.69 [−0.18, 1.52]; +2.15 [0.70, 3.61]. "Unresolved" for question 5 is right (+2.2 is under 3, the upper end over 3).

## What I could not check
- Whether a full-length warm start closes the gap, and whether it does so on the registered unfamiliar families. I aimed at three minutes per run (one control took 186 s, six over the limit), and ran new networks only on trained kinds and X12's families.
- Whether the pull towards turn-blindness comes from the objective, the populations or the optimiser.
- Whether other rates, longer runs on one changed population, or larger pools during training would work.
- The timestamps against a certificate bundle (digests and times only).
- That nobody looked at a score before all 18 trainings existed; the repository shows no sign of it.

Scratch (scripts, outputs, three warm networks, three controls): /private/tmp/claude-501/s/973041216138/scratchpad/g2rev.iqgW
