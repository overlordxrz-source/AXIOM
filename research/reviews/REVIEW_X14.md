# Independent review of X14 (2026-12-20)

Reviewer: a fresh agent, no part in the design or the runs. Model-written, like the experiment and its families.
Scripts, outputs and my predictions: `/private/tmp/claude-501/s/757690537273/scratchpad/revx14.GZAn` (temporary; the numbers that matter are copied here).
"My own evaluation" means new surfaces, items and code. From the project it uses only the network class, the family makers, the rule grammar and, where said, its rule learner and Gromov-Wasserstein (GW).

**In short.** I could not break any registered verdict. Files, numbers and networks check out, and my own evaluations agree. Three sentences in the draft say more than was shown: the test rules are mostly near copies of practised ones, the +2.1 over GW is barely above zero once families are resampled, and `true`'s lead in matching depends on the distance used. The table explaining the changed-population result misses that the conventional methods fall too.

|question|verdict of this review|
|---|---|
|integrity|stands|
|1 direct matching|stands with corrections (F3, F4)|
|2 composition, familiar representations|stands with corrections, wording only (F5)|
|3a rule transfer, `true` − `none`|stands with corrections (F1)|
|3a practical, against GW|stands with corrections: right label, marginal evidence (F2)|
|3b rule transfer along the chain|stands, also on clearly different rules|
|"the external reference surface was not needed"|stands with corrections: "score the same" is slightly too strong (F6)|
|side test|stands with corrections: numbers right, explanation not (F4)|

## Findings, by severity

### F1. MAJOR: the "unpractised" rules are mostly near copies of practised ones *(run)*
`E.rules` (`experiments/x10/x10.py`, function `rules`) drops a rule when |mean product of signs| ≥ .9. That is **95%** agreement, not the 90% in the registration (line 24) and in `x14.py` line 51. It is also measured on uniform items, not on the practised population.
On the practised population, the closest of the 256 practised rules agrees with a test rule in 94% of comparisons (median of 60 rules, range 64 to 99). 45 of 60 reach 90%, and 25 of 60 reach 95%. This fits practised and unpractised rules scoring alike (61.2 and 61.4). It is not a careless selection: the grammar is so dense that only 1 to 3% of its balanced rules stay below 80% agreement with all 256 practised ones.
I repeated the test with ten other grammar rules per seed that agree with every practised rule in less than 80% (own surfaces, 66 pairs, 6 seeds):

|accuracy|registered rules|clearly different rules|
|---|---|---|
|`true`|61.8|57.7|
|`none`|53.0|54.9|
|GW|59.7|56.4|
|true attributes (ceiling)|92.1|78.0|
|`true` − `none`|+8.9 [7.9, 9.9]|**+2.8 [2.0, 3.7]**, with families [1.2, 4.5]|
|3b, own − other twist|+41.0 [34.8, 47.1]|+24.9 [20.7, 29.2]|

The different rules are an unusual corner of the grammar and harder even with the true attributes (ceiling 78), but the gain also falls as a share of the room above chance, from 21% to 10%. It stays above 0. So transfer is real, and much of its size belongs to rules close to practised ones. All arms practised the same rules, so `true` − `none` is fair. My own learner, different from the project's, gives the same picture (+8.9 and +3.3).

### F2. MAJOR: the practical margin in 3a hardly survives resampling families *(recomputed and run)*
+2.1 [1.3, 2.9] is over seeds only. Seeds and families together, from the committed files: **[0.1, 4.0]**. My new surfaces: +2.1 [1.3, 3.0] over seeds, **[−0.6, 5.1]** with families. By family it runs from −0.3 (`polarimeter`) to +3.5; 5 of 12 have a seed interval above 0.
It does not hang on the choice of rival: GW run both ways (+2.0) and GW, Isomap and PCA combined (+2.7) give the same. The practical label for **matching** is solid: [7.6, 13.4] with families, 66 of 66 family pairs positive.
The registration asked only for seeds here, so SUPPORTED is the right label; READING.md line 21 must give the wider interval.

### F3. MODERATE: matching depends on the distance, and READING.md does not say so *(run)*
The registration states this limit; the draft dropped it. My own evaluation, 66 pairs, 6 seeds, `true` against `none`:

|distance between descriptions|`true`|`none`|difference|
|---|---|---|---|
|plain (as registered)|79.0|66.4|+12.6 [11.4, 13.8]|
|cosine|78.9|64.8|+14.0 [12.7, 15.3]|
|linear distance fitted on pairs of *trained* kinds|77.6|65.7|+11.9 [10.6, 13.3]|
|whitened per surface, mild / medium|76.7 / 71.4|66.1 / 66.3|+10.5 / +5.1|
|whitened per surface, strong / full|65.1 / 58.5|65.9 / 58.1|−0.8 [−1.6, 0.1] / +0.4 [−0.3, 1.2]|
|partners shuffled (negative control)|50.0|49.8| |

The fitted-distance row is from a second run, where plain distance gave +12.9. The committed files agree: in the aligned reading (three independent components per surface, matched by the pools) `true` is *below* `none`, 52.2 against 58.9.
**In the draft's favour:** this is not a scale artefact. `none`'s descriptions are almost one-dimensional in raw distance (1.0 effective dimensions against 3.2), but a distance fitted on trained pairs does not rescue it. Each system in its best distance still differs by about 13. Full whitening blows up directions that carry little, and hurts every trained system.

### F4. MODERATE: the changed-population table misses the simplest fact *(recomputed and run)*
- **Every method that did well falls, practised or not.** Matching, practised to changed: `true` −12.0, `met` −13.6, **GW −10.7, Isomap −8.3, PCA −7.1**, but `none` only −1.0. Rules: `true` −8.6, GW −5.9. GW, Isomap and PCA never practised anything, so "no system ever practised a second population" cannot be the whole reason, and the draft gives no ground to call it the leading suspect. Across the six populations the falls of `true` and GW go together (r = .75 in matching, .88 in rules; only six points). I cannot explain why `none` hardly falls. With true attributes the rules stay as easy (92.2).
- **Underclaim:** on changed populations `true` still beats GW in matching by +9.1 [4.6, 13.6]. `none` does too (+7), so this is value of the trained network, not shown to come from pairs. In rules `true` is level with GW (−0.6 [−1.7, 0.6]).
- **The average hides a split.** The side test ties each seed to one population. I crossed all 6 populations with all 6 seeds. `true` − `none` by population: +0.5, +0.7, +2.3, +0.3, +3.3, **+6.6 [5.1, 8.1]**. Over populations +2.3 [−0.2, 4.8]. So about half the gain survives in one population and almost none in three. I do not know why.

### F5. MODERATE: wording in part B *(run)*
- **"Replaces the natural relation" (line 16).** Nothing shows there was one to replace. With fixed representations, networks without the links do not favour the natural partner: middle-only 53.5, and `cut` never settles on the natural relation in any of 6 seeds. Say "the natural partner ranks near chance (52.9)".
- **"Does nothing" (line 17).** The interval [−2.7, −0.6] excludes 0. New items give the same (−1.4 [−2.5, −0.3]), so it belongs to these networks and not to item noise. Say "gives no gain (slightly negative, cause unknown)". Networks of the two twists share start and data, so shared likings cancel and the interval is narrow; the single networks vary by about ±8. The middle link alone does move a neighbouring link a little (two steps: +2.7 [0.0, 5.4]).
- **`cut` (line 47).** I ranked all 48 rearrangements of the attributes. Each `cut` network joins its two halves by **one definite rearrangement**, the same for 16 of 16 couples, at 89 to 96. In seed 2 it is exactly twist 2. With six seeds and two twists that happens by chance in about 22% of cases, and I found no path by which the twist could reach `cut`. So "not a twist in particular" is wrong for seed 2. The 99% interval is [−47, +34]: only a strong leak shared by most seeds could have tripped this gate. The useful control is the middle-only network.
- **"Equals training on every pair" (line 15).** Both are at the ceiling (99.8 and 99.9), so the test cannot rank them.

### F6. MINOR
- Line 48 lists S11 as a miss. It was given .40 and came out false, so it was on the right side. The only miss is S4.
- The order "hashes before evaluation, raw scores before reading" rests on this machine's clock. Only the registration and the blind families have outside timestamps. A closing manifest with a stamp would help.
- Line 11, "score the same": true to within about a point. My first evaluation gives the reference a small edge, +0.8 [0.3, 1.3]; the committed side test +0.3 [0.0, 0.6]; the committed rules go the other way, −0.3 [−0.6, 0.0]. The two sets of networks have different random streams, so "paired by seed" is only nominal.

## Attacks that failed (the conclusions hold)
- **Near-duplicate families.** I read all 12. The closest are `robot_arm` (planar points, like `leaf_outline`) and `xray_disc` (a blob, like `spot_image`). Neither has a larger gain than the rest (+11.7, +10.7). A memory of 1,536 training surfaces matches blind families at only 52 to 54 (58 at most when aligned). The gain is positive in all 12 families with every seed interval above 0.
- **Unequal budgets.** `true`, `none` and `ref` have the same steps, pair count, sizes and pair weight (training records).
- **Reference surface.** `ref` − `true` is +0.0 in the files, +0.8 [0.3, 1.3] and +0.6 [−0.3, 1.6] in my two evaluations. If it helps, it is by about one point.
- **The twist leaking to the endpoints.** In 20,000 draws per network and seed, chain networks pair only groups 1–2, 2–3 and 3–4, with the same couples in `chain1` and `chain2`; the twist sits only on the far side of the middle link. The project's test on the real training loop passes. Pools, labels, answers and the separate lists carry no twist *(read)*.
- **Endpoint test with my own twist and ranking code:** own 99.8, other 52.2, own − other +47.7 [46.4, 48.9]; middle-only −1.4. A chain network of the wrong seed gives 52 everywhere.

## What I ran
- **Integrity.** 22 of 22 frozen hashes match; the registration is byte-identical to its commit. All four timestamps verify (08:19:00 to 08:19:04 GMT, 16 minutes before the trainings). 60 of 60 network hashes match and were committed at 05:26:05; the first score file appeared at 05:26:45. Raw scores were committed at 05:35:25 and are unchanged; `score.txt` is from 05:35:28. The only later code is the forecast scorer.
- **Numbers.** My own code reproduces the headline values, intervals, leak-check values and family figures of questions 1 to 3b and the side test. My two-way resampling gives [10.2, 16.0] and [4.5, 9.8], against [10.2, 15.9] and [4.6, 9.6].
- **Rerun from the networks.** B seed 3, A seed 2, side test seed 2: all 43,464 values identical.
- **Tests.** 50 passed, 4 skipped.

## Exact corrections for READING.md
1. Line 4, after the first sentence: "The rules in question 3 are mostly close to practised ones."
2. Line 9, add: "This is in plain distance. Under strong whitening of the descriptions the lead over `none` disappears (review: −0.8 [−1.6, 0.1]); under a distance fitted on trained kinds it stays (+11.9)."
3. Line 11: "score the same" becomes "score within about one point of each other". Optional: "one re-evaluation found a small edge for the reference, +0.8 [0.3, 1.3]".
4. Line 15: replace "That equals training on every pair directly (+47.7)" by "Training on every pair directly gives +47.7; both are at the ceiling."
5. Line 16: replace "and replaces the natural relation (…)" by "and the natural partner stays near chance (52.9; own minus natural +46.9 [46.1, 47.8]). The registered label is YES, but no network was shown to hold the natural relation there beforehand."
6. Line 17: "does nothing" becomes "gives no gain, slightly the reverse".
7. Line 21: replace "rules no network practised" by "rules that were not themselves practised, though most are close to a practised one (median agreement 94%; the registration's 90% limit was in fact 95%, on uniform items)". Add: "On clearly different rules the gain is +2.8 [2.0, 3.7] (review, exploratory)." After the GW comparison add: "over seeds and families [0.1, 4.0], so marginal".
8. Line 22, add: "On clearly different rules +24.9 [20.7, 29.2] (review)."
9. Line 28: "rule transfer" becomes "rule transfer, mostly for rules close to practised ones".
10. Line 29: add "by population from about 0 to +6.6 (review); against Gromov-Wasserstein matching stays ahead, +9.1 [4.6, 13.6], rules do not".
11. Line 33: add "Conventional methods fall as well (Gromov-Wasserstein −10.7 in matching, −5.9 in rules)".
12. Table, line 39: replace "open and the leading suspect" by "open". Add a row: "something that also hits methods without practice | likely part of it: Gromov-Wasserstein, Isomap and PCA fall by 7 to 11 points in matching; `none` hardly falls, unexplained".
13. Line 47: replace "they adopt arbitrary relations, not a twist in particular" by "each joins its halves by one arbitrary rearrangement of the attributes; in seed 2 this happened to be twist 2", and "this check is weak" by "only a strong leak shared by most seeds could have tripped this check".
14. Line 48: S11 is not a miss.
15. Line 51: add "matching scored in plain distance" and "test rules mostly near practised ones".
16. DEVIATIONS.md: add that the 90% near-copy limit in the registration was 95% in the code.

Right as written: the split between familiar and unfamiliar representations, "not tested" for composition across unfamiliar ones, "the ability itself is neither new nor surprising", and the caution on the explicit chain.

## Limits of this review
- F1, F3, F4 and the GW variants were designed after the scores were known. They are exploratory.
- Not checked: no network was retrained; the Modal runs, bill and restarts; whether the two chain trainings differ by machine rounding; GW tuned from scratch; novelty and cited papers; the identifiability proofs (read only).
- My predictions: right on integrity, reproduction, strong whitening, the near-copy rules and GW falling on changed populations. Wrong on two: I expected a fitted distance to close half of the gap for `none` (it closed almost none of it), and a natural preference in the middle-only networks (they have almost none).
