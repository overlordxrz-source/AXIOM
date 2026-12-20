# Independent review of X11 (2026-12-19)

**Verdict: the registered result stands (FLAT for 12 kinds against 1, reproduced exactly), but READING.md must be corrected before it is relied on: it never states the contrast of the endless arm against one kind (+1.02) while applying the stopping rule to that arm, and it does not say that the +0.38 is not settled across kinds.**

The reviewer shared no context with the authors. All numbers below come from my own code reading the raw files, unless marked "read only". Gains are points of accuracy at 16 answers, familiar rules, description beside raw readings, five kinds with room.

## What holds
|check|prediction|outcome|
|---|---|---|
|Primary number|+0.38 [+0.03, +0.72]|**+0.377 [+0.030, +0.724]**, 5 of 6 seeds; `met` +5.85 [+4.93, +6.77]; Brier 0.117|
|Frozen files|8 of 8 match|8 of 8 match|
|Timestamps|all verify|protocol, both addenda, cloud runner and second scorer verify with both authorities; a deliberately wrong file is refused|
|Raw before score|yes|raw commit 7233204 at 22:47:07, `score.txt` written 22:47:08, score commit 22:47:38; raw files unchanged since. These are local clock times (finding 6)|
|Hidden kind in training|none|no overlap in any of 144 hidden-kind runs; folds cut the 16 kinds exactly; training sets nested as registered|
|Same tasks for all networks of a seed|yes|five columns that do not depend on training (four conventional, one told x) identical in all 672 blocks; two different seeds do differ|
|Addendum 2: "32 of 150 finished"|yes|32 by file time|

**Leakage.** Training and test instances are drawn afresh from separate random streams. The rules are built without reference to kinds. The endless generator never calls any of the 16 kinds.

**Choice of best conventional arm.** It is chosen on the same test tasks, over all seeds. It cancels exactly in +0.38, because both arms have the same one subtracted. It matters only for the levels: choosing it on the other five seeds gives −0.94 instead of −1.08 for 12 kinds, and +5.98 instead of +5.85 for `met`. No verdict or forecast changes.

**Retraining on this Mac** (forecast: the Mac run exact, the Modal runs within 0.3 points per kind). `0:0:k1s` (stored from the Mac), `2:3:k1s` and `5:0:k1s` (stored from Modal) all came back with **every stored test accuracy identical** (4 hidden kinds each, all rules and answer counts). One training accuracy (`5:0:k1s`) differs in the fifth decimal, as expected from another processor.
These are short runs of 667 steps. In the five practice runs of 4,000 steps, which I compared cell by cell from the stored files, Mac and Modal differ in 0% to 75% of the network's cells, always by little on average. So expect small differences, not identity, for the 8,000-step runs, which I did not repeat.

## Findings

### 1. Major: the stopping rule is applied to the endless arm, whose rise against one kind is never stated
|contrast|mean|95% over seeds|seeds > 0|95% over kinds|kinds > 0|
|---|---|---|---|---|---|
|12 kinds − 1 kind (registered)|+0.38|+0.03 to +0.72|5 of 6|−0.46 to +1.21|4 of 5|
|endless − 12 kinds|+0.64|+0.21 to +1.07|6 of 6|+0.05 to +1.23|5 of 5|
|**endless − 1 kind**|**+1.02**|**+0.47 to +1.57**|**6 of 6**|**+0.64 to +1.39**|**5 of 5**|

The last row has the same training steps on both sides. It meets both numbers of the registered "rising" rule (interval above 0, mean at least 1). It was **not** the registered contrast, and I computed it after seeing the scores, so it does not change the verdict. Whether the true mean reaches 1 is a coin flip: resampling seeds and kinds together gives +0.35 to +1.52, with 58% of resamples at 1 or more. The arm also changes two things at once: endless draws are added, and the 12 named kinds are seen half as often.
READING.md shows both levels (−1.46 and −0.44) in its table, but not their difference or its interval, while its stopping rule says the result constrains "1 to 12 kinds, plus the endless arm". The endless arm was not shown to be flat.
It is also not shown to be useful: it still does not beat the best conventional arm (−0.44 [−0.96, +0.09]).

**Smallest correction.** Add the last row, labelled post hoc. In "What follows", replace "plus the endless arm" by: "The endless arm is not covered by the flat verdict: against one kind it gains +1.02 (0.47 to 1.57), not a registered contrast, and it needs its own registered test." The phrase comes from the protocol, so it needs a correction in READING.md, not an edit of the stamped file.

### 2. Major: the interval covers seeds, not kinds
Per kind, 12 − 1 is: decay −0.66, ringdown +0.05, epidemic_counts +0.89, leaf_outline +0.87, impedance_sweep +0.74.
- Interval over the five kinds: **−0.46 to +1.21**. It includes 0 and passes the 1-point margin.
- Resampling seeds and kinds together: −0.42 to +0.95. A random-effects estimate with both: −0.77 to +1.52, on about 2 degrees of freedom. With five kinds none of these is precise.
- Without decay the gain is +0.64 [+0.41, +0.87], still under 1. Without any one of epidemic_counts, leaf_outline or impedance_sweep, the interval over seeds includes 0.

So "flat within 1 point" and "not zero" are both statements about these five kinds, not about hidden kinds in general. The protocol did register seeds as the unit and said so; READING.md says the verdict rests on five kinds but not what that does to the interval.

**Smallest correction.** After "It is not zero", add: "for these five kinds. Over kinds the interval is −0.46 to +1.21, so neither 'above zero' nor 'below one point' is established for other kinds."

### 3. Moderate: "variety in this range did not supply it" is too strong, and the scales are mixed
+0.38 is a difference between two networks. +5.85 is a gain over the conventional arm. On one scale, `met` is +7.30 above one kind; 12 kinds give 5% of that and the endless arm 14%.
The description alone rises by +1.87 (12 kinds) and +2.90 (endless) over one kind.

**Smallest correction.** "Twelve kinds supplied about 5% of what meeting the kind supplies (+0.38 of +7.30), the endless generator about 14% (+1.02, post hoc)."

### 4. Moderate: what the +0.64 from the endless generator means is open
- 72% of it comes from decay (+1.20) and ringdown (+1.09); the other three kinds gain +0.19 to +0.46. The contrast between the two groups is +0.84 [+0.03, +1.65], chosen after looking.
- The generator can make relatives of these kinds: exponentials and sines along a line of channels, and products of layers. Its author knew all 16 kinds.
- My probe gave **no support on average** to the look-alike explanation, and a small tail on decay. A decoder learned on an endless draw transfers to a hidden kind no better than one learned on another pool kind (decay 0.48 against 0.48, ringdown 0.29 against 0.33). 12% of endless draws beat the 95th percentile of pool kinds on decay, 3 to 5% on the others, where 5% is chance. The single best endless draw narrowly beats the best pool kind on both (0.74 against 0.70, 0.49 against 0.46), from many more draws. I tried 120 draws; training uses about 96,000, so rare close relatives are not excluded.
- Against one kind, the endless gain is spread evenly (+0.54 to +1.34).

So the +0.64 deserves a separate conclusion: a small, consistent, registered secondary gain of unknown cause. It is neither evidence of useful transfer nor covered by "flat".

**Smallest correction.** Add: "Most of this step is on decay and ringdown, and the generator was written by someone who knew the kinds."

### 5. Minor: training length is an open limit
Training accuracy falls as variety grows: 0.824 (1 kind), 0.817 (12 kinds), 0.797 (endless). This is not evidence of undertraining, because each arm trains on a different mixture and the endless draws may simply be harder. But it is possible that the varied arms are the least finished at 8,000 steps, which would hide part of a rise. `met` gives +5.85 at 8,000 steps and the gate's all-16 networks +6.2 at 16,000 (other seeds), so the positive control looks nearly finished; that says nothing direct about transfer.
READING.md names the 8,000 steps and the longer runs. **Correction:** say that undertraining, if present, could hide a rise.

### 6. Minor: records
- The raw data have no outside timestamp. That they came before the score rests on local git and file times one second apart, so the scorer followed the commit at once. "Before any score was read" is the author's statement; I found nothing against it.
- `run.log` has no line for 7 of the 50 Mac runs, all of seed 1 (`0:k1s`, `0:k3`, `0:k6`, `0:k12`, `0:k12e`, `1:k1s`, `2:k1s`). Their result files exist, are complete and follow the plan. Not disclosed; I do not know the cause. **Correction:** one line in "Deviations".
- "Matched the Mac to within 0.17 points" is true of the mean per kind. Single tasks differ by up to 10.5 points (leaf_outline, where 75% of the network's cells differ). **Correction:** say "on average per kind".
- `HANDOFF.md` still says X11 is "running, nothing scored".

### 7. Minor: the kinds without room
On the other 11 kinds, 12 − 1 is +0.64 [+0.27, +1.02], positive for all 11. This is mostly harm shrinking towards zero, since meeting most of these kinds gains about nothing either. Four of them (quad, contact_distances, neuron_rates, ledger_digits) have 4 to 8 points of room in principle, but this network learns them little or not at all (read only, gate table). They hide nothing that contradicts FLAT; they show the result covers only kinds this network can learn. READING.md should say so in one line; the protocol does.

### 8. Minor: the similarity control is weaker than its sentence
I reproduce the slope: +0.09 per doubling, +0.11 with similarity held fixed. But the second figure has an interval of about −0.10 to +0.31 (leaving out one seed at a time). "Does not change the slope" should read "does not visibly change the slope; the data cannot settle it".

## The move to rented machines
Sound. It was stamped before launch, each seed stayed on one side, the runner checks the hashes on the rented machines (code read only), and all 100 runs are from seeds 2 to 5 (101 to 2,262 s each, inside the limit). All 100 provenance lines agree with their result files.
+0.16 (Mac) against +0.49 (Modal) is not a worry: p = 0.30 with 2 against 4 seeds, and the two rented runs I repeated here show no machine effect. The rented seeds alone give −0.003 to +0.974, also FLAT. Two Mac seeds alone could not decide anything.
The missing processor model is disclosed.

## Is FLAT right?
Yes, as registered: 12 named kinds against 1, these five hidden kinds, this network, 8,000 steps. No forecast is scored wrongly. It should not be read as "more variety does not help".

## Ran, read, not checked
**Ran:** own scorer and all intervals; the authors' scorer, whose output is identical to the stored `score.txt`; the similarity refit; hashes; timestamps with a negative control; leakage and same-task checks; three retrainings; the look-alike probe; git and file times.
**Read only:** the engine, runner, scorers, generator, gate table, similarity table and the practice comparison on Modal.
**Not checked:** no 8,000-step network was retrained. Nothing in `results/X11/long/` or of X12 was opened. I did not verify on Modal's side what ran there, recompute the similarity table itself, or try other endless generators.

**My forecasts**, written before each computation. I had already read `score.txt`, so the first, second and fifth were partly visible in its tables.
|forecast|p|outcome|
|---|---|---|
|+0.38 [+0.03, +0.72] reproduced to 0.01|.97|yes|
|interval over the five kinds crosses both 0 and 1|.90|yes|
|conventional arms identical for all networks of a seed|.97|yes|
|folds cut the 16 kinds exactly|.98|yes|
|`0:0:k1s` repeats bit for bit|.85|yes|
|two Modal runs: conventional arms identical, network within 0.3 per kind|.80|yes (identical)|
|endless − 1 kind about +1.0, interval above 0|.60|yes; the mean was already readable from the table|
|the endless gain over 12 kinds sits mostly on decay and ringdown|.85|yes (72%)|
|endless draws are nearer to those two than the pool kinds are|.50|**no**|
|the average endless draw is no nearer than the average pool kind|.70|yes|
|the best 5% of endless draws beat the nearest pool kind on decay and ringdown|.60|**no**|
|similarity refit gives +0.09 and +0.11|.90|yes|
|the interval with similarity held fixed includes 0|.60|yes|
