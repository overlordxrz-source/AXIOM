# Independent review of X12 (2026-12-20)

Reviewer: a fresh agent, no part in the design or the runs. Model-written, like the experiment and its families.
Scratch scripts, outputs and my predictions: `/private/tmp/claude-501/s/757690537273/scratchpad/revx12.Kp2i` (temporary; the numbers that matter are copied here).

**In short.** I could not break the registered result. The numbers reproduce exactly, and my own evaluation with new surfaces gives the same gain (+11.0 against +10.8). I found no leak.
The headline says more than was shown, for two reasons:
1. **The gain shrinks sharply when the items come from a clearly different population** (new finding). In translation it falls from about 11 points to between −1 and +3. A small change of population costs it only a little. ICA, a conventional method, loses at most about 4 points.
2. **The share of the fixed reference surface in training is still unknown.** The saved networks show it is not needed at test. They cannot show whether it was needed in training.

In favour of the claim: two unfamiliar surfaces can be matched *directly* to each other, without the reference, better after `true` than after any other practice, and part of that survives a new population. This holds in the plain distance `true` was trained on, not in every distance.

## Findings

### F1. MAJOR: the gain mostly disappears for clearly different populations, and READING.md does not mention the limit *(run; exploratory)*
All training and test items come from the same lopsided population. The test gives each system a description of it, but the networks' weights were trained on that one population only. READING.md, limit 2, says only that the population is "given".
I kept the saved networks and the blind families and changed only the population. The read-out was refitted and the population fit was told the new population. 144 new surfaces per row, 6 seeds. Accuracy; `true` and `none` each in their better reading of that row.

|population|`true`|`none`|`true` − `none`|ICA|known up to symmetry|
|---|---|---|---|---|---|
|practised|67.9|56.3|+11.5 [+9.4, +13.7]|64.9|96.1|
|practised, attributes swapped and reversed|65.6|56.8|+8.8 [+7.0, +10.7]|65.2|95.4|
|shapes slightly changed|62.3|54.1|+8.2 [+4.9, +11.6]|63.8|93.6|
|clearly different (G)|57.0|54.3|+2.7 [+0.2, +5.3]|63.1|94.1|
|clearly different (B)|55.0|56.1|−1.0 [−3.5, +1.5]|61.2|84.6|

The new populations are solvable: ICA and the last column show it. ICA itself falls by 1.8 [−1.9, +5.5] on G and 3.6 [+1.5, +5.8] on B; unfitted `true` falls by about 14.5 on both. There `true` is about 6 points **below** ICA. With a slight change or a mere turn, about three quarters of the gain remains. I chose these populations by hand; G was added after I had seen B.
*Smallest correction:* add to the first paragraph and to limit 2: "for items from the same population as in training. An exploratory check after scoring found that the gain mostly disappears for clearly different populations, where ICA still works."

### F2. MAJOR: "helps a network find new ones by itself" is not yet earned *(run and read)*
A quarter of `true`'s pairs include the fixed reference surface, and the registered score reads every network through it, using 3,000 items with known attributes. "No examples" is right for the new surface, not for the whole system. READING.md says most of this in limit 1, but its title and first sentence do not.

**What the saved networks show.**

|test on the practised population|`true`|`told`|`none`|`same`|untrained|ICA|
|---|---|---|---|---|---|---|
|two *different* blind families matched directly, no read-out, no reference (percentile, chance 50)|**80.5**|72.6|65.7|53.7|53.4|62.1|
|one blind family matched directly with the reference surface|88.0|78.4|73.0|52.0|51.5| |
|accuracy, read-out fitted on the reference (as registered)|67.2|64.5|54.0|50.1|49.5| |
|accuracy, read-out fitted on another known surface (three tried)|62.9 to 64.2|60.4 to 61.6|53.0 to 55.4|49.5 to 51.0|50.2 to 50.6| |
|accuracy, read-out fitted on 96 labelled surfaces of *trained* kinds, reference not used|**69.4**|66.6|56.5|53.0|53.5| |

Row 1: 144 surfaces, each network in its best of four distance measures. Rows 2 to 5: 288 surfaces, plain distances and read-outs not fitted to the population. ICA's figure in row 1 compares its estimates *after* the population fit, so it is not strictly "no read-out".
- The gain does not *need* the reference **at test**: a read-out fitted on 96 labelled trained surfaces, which never sees it, gives the same gain (+12.9 against +13.2, both unfitted). Through any other *single* known surface the gain is smaller, +7.5 to +10.7. So the reference is a favoured surface, but not the only one that works.
- Direct matching, `true` − `none`: +14.9 [+13.4, +16.3]. `true` − `told`: +7.9 [+6.6, +9.3]. This favours "practice with pairs teaches matching", beyond being told the attributes. **Caution:** this holds in plain distance, which is exactly what `true` was trained on. After the stronger whitenings the lead over `none` is gone (62.7 against 65.6, and 61.7 against 63.7). `told` was never tuned.
- Direct matching keeps a smaller lead on the new populations: +6.8 [+4.2, +9.3] on G and +5.7 [+4.3, +7.0] on B over `none`, 6/6 seeds each. That suggests something more general than the practised frame was learned, though weaker. It too rests on plain distance: whitened, `true` is below `none` on B (57.2 against 62.3).
- Agreement with the reference (88.0) is higher than between blind families (80.5). Either reading of X12 predicts that, since the reference is also an easy linear surface.

**What they cannot show.** Both explanations predict good direct matching: if every surface is sent into one frame, all surfaces agree with each other. So this table does *not* decide the question.

**What would decide it.** Retrain `true` and `none` with the reference surface removed everywhere (`plain_share` 0, and the 5% in the answer tasks), 6 seeds.
Score direct matching of two unfamiliar surfaces, and translation through a read-out fitted on trained kinds. Draw a new population for each item set, and test on populations held out from training.
The rival for direct matching must be Gromov-Wasserstein run between the two surfaces; **I did not run that**, so nothing here says `true` beats conventional matching. New blind families are needed, because these have now been read.
My forecast: the gain over `none` survives removal of the reference at 2 points or more with probability .75.
*Smallest correction:* title "practice with paired surfaces improves zero-example translation into a known frame (same population, reference surface in a quarter of the pairs)". Quote the registered label as a label.

### F3. MODERATE: the controls are fair enough for the verdict, but described too strongly *(run and read)*
- **`none` was not crippled.** Items can be recovered from its descriptions as well as from others (R² .94, against .96 for `true`). It learned the answer task slightly *better* than `true` (80% against 77% in training), and is +1.1 [−0.5, +2.7] over untrained. The pair weight cannot hurt it, since its weight is 0.
- **`none` is not free of alignment practice.** All trained systems also get a term that makes the two sets of descriptions look alike without pairs. `none`, trained on this term and the answers only, reaches 65.7 in direct matching, against 53.4 untrained. The term is not enough by itself: `same` has it too and reaches 53.7. I did not find out why they differ. So +10.8 is the value of *knowing the pairs*, on top of that term.
- **`same` did not have comparable pressure.** Its task was solved (99.8% in training, against 46% for `true`), so it pushed little. It rules out an *easy* matching exercise, not every one-surface exercise.
- **Tuning helped only `true`.** The pair weight was raised from 0.3 to 1 for it. At the old setting and 4,000 steps, pairing had no advantage on hidden spent kinds (56.8 against 56.6). `told` was never tuned. This does not threaten `true` − `none`; it does limit `true` − `told`.
- **Set size not tested.** The 24 sets of 24 items were also chosen for `true` alone, and they change the unpaired term that `none` trains on. I did not test whether `none` would do better with another size.
- **The choice of reading does not make the result.** Both fitted: +8.8 [+6.8, +10.7]. Both raw: +13.9 [+10.6, +17.2]. Fitted `true` also beats `shuf`, `same` and untrained on both measures. The registered +10.8 compares raw with fitted; say so.
- It matters a little for conclusion 2: fitted `true` is *below* Gromov-Wasserstein, −1.4 [−2.6, −0.1]. The registered raw reading gives the tie. NOT SHOWN is right either way.

*Smallest correction:* replace "matching on a single surface gave nothing" by "an easy matching task on a single surface gave no measurable gain over an untrained network (+0.4, −1.1 to +2.0)". For wrong pairs the figure is +0.3 [−2.0, +2.7].

### F4. MODERATE: the few-example results leave out the simplest method *(recomputed)*
A plain ridge fit on the readings, with no learned description, is in score.txt but not in READING.md. From 8 examples on it beats every network and the conventional fitter. `true` minus plain ridge: −2.0 [−2.4, −1.5] at 8, −0.4 at 16, −0.2 at 32, each with 0 of 6 seeds above 0. At 8 `true` is also 1.0 below the untrained network.
At 4 examples `true` beats `none` by 3.5, but its leads over `shuf` (+1.3) and `same` (+1.6) have intervals that reach 0.
*Smallest correction:* add these two sentences.

### F5. MODERATE: "the practice gave nothing" on the 16-answer task is too kind *(recomputed)*
`true` and `none` both fall **below the untrained network** there, by 1.7 ([−2.3, −1.1] and [−2.0, −1.5] on familiar rules; the same on new rules). `same` and `shuf` are level with it.
So "`shuf` beats `true`" does not show a benefit of wrong pairs. It shows that training `true` or `none` made the description worse for this task. Pairing is not the cause, since `none` falls equally. The cause is open. The pre-registration idea that `shuf` collapses does **not** hold at 16,000 steps: 97% of its variance lies within a surface. Its training record suggests why: it turned the matching term almost flat (logged temperature about −5 on a log scale), in effect switching it off.
*Smallest correction:* "adding the trained description hurt: 2.4 points below raw readings and 1.7 below an untrained network's description, with or without pairs."

### F6. MINOR: the 75% share
It is a ratio of two averages. By seed it runs from 61% to 85%; resampling seeds and families gives about 63% to 87%. `told_direct` reaches 82% on the same scale. `met` is not a ceiling: it sees each kind less often, and knowing the surface up to symmetry gives 94.6%. *Correction:* give the range and say "of what this control gained".

### F7. MINOR: "12 of 12 families"
True for averages, but `vernier_dials` is +1.9 [−1.6, +5.5] over seeds, the positive control fails there too (+1.1 [−1.7, +3.9]), and my new instances gave −1.5. *Correction:* "11 clearly, one undecided".

### F8. MINOR: the gain shrinks with distance, which READING.md does not mention *(recomputed)*
New instances of trained kinds +15.7, blind families +10.8; difference 4.8 [2.2, 7.5]. Among blind families the gain goes with how well stored training surfaces decode the family (rank correlation .69, p = .01, 12 points, exploratory). The weaker link with near-linearity is .50 (p = .10). *Correction:* one sentence.

### F9. MINOR: forecast R10 is ambiguous
The protocol says `told` is "read two ways" and R10 says "its better reading". The better of its two ways is its own head (`told_direct`), and `true` is 1.0 *below* that, so R10 would be **no**. The scorer took raw and fitted as the two readings, which gives yes. READING.md mentions `told_direct` but not the ambiguity. Brier score .139 as scored, .131 if R10 is no, so the choice did not flatter the author. *Correction:* mark R10 ambiguous and give both. The other twelve are scored correctly; the first six are one question split up.

### F10. MINOR: deviation record
DEVIATIONS.md is headed "written before any score", but item 4 first appears in the commit that contains the score (eba5d73). *Correction:* note that on item 4. I found no other undisclosed deviation.

## Are the blind families really new? *(read and recomputed)*
Yes, as mechanisms. I found no near-copy of a training kind. Shared structure exists:
- `camera_pose` and `kepler_orbit` give 12 planar points that turn with an attribute, as `leaf_outline` does.
- `fringe_pattern` is a wave of a nearly linear form, close to a one-layer `tanhnet`.
- `flood_levels` and `bouncing_ball` are curves with a height, a scale and a shape, like `decay`, `epidemic_counts` and `ringdown`.
- `vernier_dials` reads one attribute per channel, like `warp` and `therm`, but wraps round.
- `market_shares` is a linear mix, then normalised (the freeze record says so).

Both blind sets share one code pattern (three roles in random order, 24 channels), are noise-free and were written by a model. Behaviour agrees that there are no near-copies: the stored training surfaces decode blind families at 57.5% on average and at most 61.1%, against 68.2% for trained kinds.
Only `met` trains on blind families. The code adds them in that mode only, and the records show 28 kinds for `met` and 16 for all others.

## What holds
*Run:*
- **Integrity.** 18 of 18 frozen hashes and 42 of 42 network hashes match. Both timestamps verify (04:00:53 and 04:00:54 GMT). Network hashes were committed at 00:54, raw scores at 01:08:55, the score file at 01:09:50. No frozen code changed after registration. These commit times are the machine's own, not stamped from outside.
- **Numbers.** My own code gives every primary figure, interval, leak-check value and both verdicts. Rerunning score.py gives an identical file.
- **Seeds and families together:** [+8.1, +13.4] by my resampling, [+7.2, +14.4] by a more cautious formula. For matching, which READING.md lists as not computed: [+9.7, +16.5].
- **Own evaluation.** 6 seeds, 12 families, 4 new instances each, with my own surfaces, scaling, read-out and population fit: `true` − `none` **+11.0 [+8.3, +13.7]**, matching +14.3 [+13.0, +15.6], 6/6 seeds. I reused the families, network class, rule grammar and the reference matrix.
- **Not just orientation.** Turning each system's answers by the best of the 48 symmetries, chosen with the truth, leaves a gap of 9 to 12 points.
- **No leak.** Each item is read on its own: shuffling or splitting the questions changes outputs by at most 0.00001. Training and test use separate random streams. Scaling uses only the unlabelled pool. The reference surface and population fit carry nothing about the new surface's symmetry. `gw`'s z of 2.48 is the largest of 11; if real, it would favour the rival.

## Run, read, not checked
- **Only read:** training code, launcher, few-example fitter, Gromov-Wasserstein code, freeze record, tuning records, identifiability note.
- **Not checked:** retraining of any network; the repeat on Modal beyond its printed comparison; the bill; Modal's restart log; the few-example and 16-answer results beyond recomputing from the stored files; my own Gromov-Wasserstein; whether F1 holds for other population shapes; novelty and the cited papers.
- **My limits:** F1 and F2 were designed after the scores were known, so they are exploratory and need their own registered test. Direct matching depends on the distance chosen: whitening lowers `true` from 80.5 to between 62 and 68. `told` and `none` are nearly one-dimensional in raw distance and gain nothing from whitening, so I gave each system its best version.
- **My predictions:** right on reproduction, on the size of my own re-evaluation and on a fall with a new population. Wrong on eight counts: `none` matches directly far better than I expected; other read-out surfaces cost `true` 3 to 4 points, not under 3; under the best of 48 turns `none` rose by under 5 points, not over 6, and the gap did not fall below 7; `shuf` has not collapsed; `none` has not lost information; the solvable limit on B was 85, not 88 or more; whitening did not help `told`.
- **Constraint slips:** two short runs (48 s in all for the first) peaked at about 2.3 to 2.4 GB, over the 1.5 GB limit, because the project's rule-splitting function needs that much. I replaced it with a low-memory version that gave identical output. No existing file was changed.

## Verdict
**CONCLUSION 1 STANDS AS REGISTERED AND REPRODUCES (+10.8; +11.0 in my own evaluation); CONCLUSION 2 NOT SHOWN STANDS. NARROW THE HEADLINE: paired practice improves zero-example translation into a known frame, for items from the practised population or one close to it. Finding correspondences in general, without the reference surface in training or for clearly different populations, is not yet shown.**
