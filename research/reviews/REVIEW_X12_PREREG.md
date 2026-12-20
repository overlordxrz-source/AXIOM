# Independent review of the X12 draft, before registration (2026-12-19)

Reviewer: a fresh agent. Nothing was scored on the blind families and their code was not seen. No X11 score was read.
Scratch scripts and outputs: `/private/tmp/claude-501/s/757690537273/scratchpad/x12/zQpD` (temporary folder; the decisive numbers are copied here).

**In short.** The data flow is clean: I found no leak, and the paired arms really receive identical inputs. The conventional methods work.
The problems are in what the checks and verdicts can show. The leak check misses even its own deliberate leak once readings are imperfect. The shuffled control damages the network. The scorer accepts missing, partial or repeated seeds. One family out of twelve can produce SUPPORTED.

## Must fix before registration

**M1. The leak check is nearly blind to leaks of the size that matters.** *(verified by running)*
It subtracts the best possible score (about 53 to 55%), but a method that cannot guess the symmetry scores about 50 to 52%. A leak must first fill that gap before anything shows.
I used the symmetric world, 10 real rules, 300 simulated surfaces resampled to 576, and gave the true symmetry away on a share of surfaces (`leakpower.py`):

|estimator|leak on|points added|alarm rate, draft|alarm rate, centred (below)|
|---|---|---|---|---|
|perfect up to symmetry|5%|+2.4|0.001|0.60|
|perfect up to symmetry|10%|+4.8|0.37|1.00|
|noisy (72% when told)|10%|+2.2|0.000|0.99|
|noisy (72% when told)|20%|+4.4|**0.003**|1.00|

The deliberate leak passes the test only because it uses perfect attribute values, which no network has. False alarms are not a problem (rate about 0).
*Fix:* for each surface subtract the mean, over the 48 symmetries h, of the accuracy the same answers would have had if h were the truth. Without a leak this difference averages exactly zero for every method, because h is uniform given the readings. False alarms stayed at 0.001 or less per arm. Build the deliberate leak from a network's or ICA's estimate, not from the exact attributes. State the smallest leak the check can see.
Also state that only `symtrue`, `untrained` and the conventional methods are checked there, not the five scored networks.

**M2. `shuf` is not a neutral control: it damages the network.** *(verified by running)*
A fresh random permutation is drawn at every step, so there is nothing to learn. The loss is lowest when all items look equally far apart.
- Development networks (old pair weight 0.3, 4,000 steps, seed 90), 96 surfaces per row, output fitted to the population, accuracy: hidden spent kinds `true` 58.0, `none` 58.6, untrained 54.2 to 55.5, **`shuf` 53.0**. Trained kinds: 59.1, 57.2, 53.9 to 56.8, **52.9**.
- So `true` beats `shuf` by 5.1 +- 1.1 on hidden kinds where it does *not* beat `none` (-0.5 +- 1.2).
- At the chosen pair weight 1 (250 steps, seed 77), only 17% of the variance of `shuf`'s descriptions lies within a surface, against 95% for `true` and 98% for `none`. This is the collapse one would expect.

SUPPORTED also needs a win over `none`, so this does not create a false SUPPORTED by itself. But "beats `shuf`" adds almost no evidence, and forecast R5 is close to free.
It also leaves a rival explanation open: *any* solvable item-by-item matching loss might help, with no need for two different surfaces.
*Fix:* replace `shuf` by a same-surface control at equal cost: match item i to item i on the **same** surface, read with two different sets of 64 context items. If `shuf` is kept instead, write that beating it proves nothing, and limit SUPPORTED to "this training term helped".

**M3. The scorer accepts incomplete or repeated data without a word.** *(verified by running, synthetic files)*

|input|printed|
|---|---|
|symmetric file of one seed missing|check passes on 480 surfaces, SUPPORTED|
|the same seed present and leaking|NO CLAIM|
|seeds `0 2 4` only|SUPPORTED|
|seeds `0 0 0 1 1 1`|SUPPORTED, shown as six seeds|
|one family missing in one seed|NaN, printed as UNDECIDED / NOT SHOWN|

So deleting one file can turn NO CLAIM into SUPPORTED. The scorer also never reads the training records, so a run with other steps, kinds or settings would pass.
`X12_ENDLESS`, `X12_NINST`, `X12_FAKE` and `X12_OUT` change a run, and the evaluation files do not record them.
*Fix:* stop unless the seeds are exactly 0 to 5, all 6 evaluation and 6 symmetric files exist, each has 12 families × 8 instances, every number is finite, and all 36 training records show 16,000 steps and the registered setting. Refuse to run counted jobs with any of those variables set, or write them into every output.

**M4. The verdict rules have no stated order, and text and code can differ.** *(verified by running)*
With `true` about 6 points above `none` and `met` about 1 point above it, the text supports both SUPPORTED and UNINFORMATIVE. The code prints UNINFORMATIVE.
*Fix:* write the order: leak check, UNINFORMATIVE, SUPPORTED, PAIRING EFFECT ONLY, NO USEFUL GAIN, UNDECIDED. Full list of differences below.

**M5. One family can carry the main claim.** *(verified by running)*
Synthetic case: `true` gains 45 points on one family and nothing on eleven. The scorer prints SUPPORTED, while its own interval over seeds and families is [-1.8, +12.0] and only 4 of 12 families are positive.
The six seeds share the same 12 families, so the seed interval says nothing about *other* unfamiliar kinds, which is the question asked.
*Fix:* also require the interval over seeds and families to be above 0 (already computed), or word SUPPORTED as "on these 12 families, on average" and print the family count in the verdict line.

**M6. The choice of reading is stacked towards the verdict that ends the research line.** *(rule verified by running; size on blind families unknown)*
Rivals get their better reading on the blind families. `true` gets the one chosen on trained kinds. That is cautious for SUPPORTED but not for NO USEFUL GAIN, which triggers the stopping rule, nor for REJECTED.
Synthetic case: `true` is 5 points better than `none` in either matched reading, but its raw reading is chosen on trained kinds. Printed: NO USEFUL GAIN.
This can matter: in the tuning file raw beats fitted by 2.1 points for setting B, so raw will probably be picked. On hidden kinds with the old networks the reading decided the result: `true` - `none` is +5.4 raw against raw, -0.5 fitted against fitted. There the raw and fitted readings of `true` itself were level (+0.1 +- 1.0), so a handicap is possible, not shown.
*Fix:* allow NO USEFUL GAIN and REJECTED only if they also hold with `true`'s better reading on the blind families. Otherwise print UNDECIDED / NOT SHOWN.

**M7. Open items.** Forecasts and hashes are still TBD. The hash list must include what the X12 code imports: `x10.py`, `formats.py`, the X10 blind file, `x9/amortise.py`, `repr_pilot.py`, `diversity.py` and `x11/kinds.py`.

## Should fix

**S1. Power: 2 points is the bar, not a detectable effect.** *(simulated through `conclude`)*
One surface's difference between two networks varies by about 12 points of accuracy and 14 of matching (tuning file, within kind). That alone gives an interval of about +-1.3 with 96 surfaces and 6 seeds. Seed-to-seed training noise is **unknown** (only seed 90 is recorded), so I tried several values. Assumed: `met` +8, untrained 1 below `none`.

|training noise (SD of a difference)|true gain 0: NO USEFUL GAIN / UNDECIDED|gain 2: SUPPORTED / UNDECIDED|gain 3: SUPPORTED|gain 4: SUPPORTED|
|---|---|---|---|---|
|0|.89 / .11|.47 / .51|.97|1.00|
|1|.72 / .28|.35 / .61|.89|.99|
|2|.38 / .62|.14 / .82|.47|.82|
|3|.23 / .77|.04 / .93|.17|.43|

A true gain of exactly 2 is never found more than about half the time, because the average itself must reach 2. UNDECIDED is the likeliest result for gains of 1 to 2 points.
UNINFORMATIVE looks unlikely if `met` behaves like `true` on kinds it knows (about +10 over untrained at 4,000 steps). My guess is 5 to 15%, not computed. It meets each kind less often: 1 in 28 against 1 in 12.
*Fix:* put this table, or your own, in the protocol. Use the planned seed-91 check to set the UNDECIDED forecast.

**S2. `met` passes on an average alone.** No interval is needed, and it gets its better reading on the blind families. A control with a true gain of 2 passes about half the time. *Fix:* also require its interval above 0.

**S3. `true` is partly taught the attributes.** *(read in code)* A quarter of its pairs include the reference surface, which is a fixed, one-to-one linear image of the attributes. The test then reads every network out through that same surface. Matching to it is close to teaching the attributes up to one linear map, so calling `told` "a stronger kind of supervision" is too strong.
*Fix:* say so beside the claim, and report `true` - `told` next to conclusion 1. A variant with no reference surface in the pairs would settle it, but costs 6 trainings.

**S4. `told` was not tuned.** The pair weight was raised from 0.3 to 1 for `true`; `told`'s weight of 3 was never varied. *Fix:* do not read `true` ≥ `told` as "pairing is as good as being told".

**S5. The answer task is squeezed in `true`.** *(verified, 250 steps)* The gradient limit of 1 acted on 100% of `true` steps, 92% of `shuf`, 38% of `told` and 28% of `none` (median size in the last third 3.5, 3.6, 0.8, 0.6). "Same compute and data" holds; "same learning from answers" does not. This comes with adding a strong loss and is not a bug. *Fix:* disclose it and log gradient size and temperature.

**S6. Two descriptions are wrong.**
- "`untrained`: the starting network" is false: evaluation uses random seed 9000 + seed, training uses seed. *(verified: the weights differ)*
- "Each system gets 128 unlabelled readings": the networks' context is only the first 64. The other 64 enter through scaling and the population fit. Conventional methods use all 128. This handicaps the networks in conclusion 2. *(read)*

**S7. The proof note needs three repairs.** Result 1 for one rule, and Result 2, are correct.
1. *The construction in brackets fails.* "Conditional distribution functions taken one after another" breaks when a coordinate is fixed by U. For κ(x) = x₁, x₁ given U is a single point although x given U has none. Repair: map R³ one-to-one and measurably onto an interval, then use the single conditional distribution function of that number given U. It is continuous because there are no atoms, and one-to-one outside probability zero. Citing Rokhlin alone also suffices.
2. *A few examples.* The repair shows that after any given examples *some* reversed surface still fits. It does not give a pair g, g' fixed in advance with accuracies summing to 1: one random example tells such a pair apart almost surely. Say "for every set of examples there is a g', depending on them". The "follow the chain" remark is not needed: τ undoes itself, so fixing x_i and τ(x_i) is enough.
3. *One rule at a time.* X12 averages ten rules, and one rival surface need not reverse all ten. The protocol's "reverses almost every answer" should say "for any one rule". The weaker claim, no guaranteed average above 1/2, does survive: averaged over all rearrangements that preserve P, each rule's answer is even. That argument is not in the note.

## Text against code

|text|code|
|---|---|
|no order of verdicts|leak, UNINFORMATIVE, SUPPORTED, PAIRING ONLY, NO USEFUL GAIN, UNDECIDED|
|"`true` beats `none` by at least 2 points"|the average is at least 2; the interval only has to clear 0|
|"`met` does not beat both by 2 points"|averages only|
|NO CLAIM "if the leak check fails"|also when no symmetric file exists, but not when some are missing|
|576 surfaces, seeds 0 to 5|neither is checked|
|conclusion 2 not linked to UNINFORMATIVE|printed even when conclusion 1 is UNINFORMATIVE|
|"does best on the blind families"|best in accuracy; the same method is then used for matching|

The other rules match. Ties between readings go to the raw one.

## Notes
- **N1.** "Best of seven on the same data" flatters the conventional rival a little. That makes SUPPORTED in conclusion 2 safer and REJECTED slightly too easy.
- **N2.** NO USEFUL GAIN also covers a small gain that is clearly above 0, for example [+0.5, +1.5]. Say so.
- **N3.** The stopping rule covers NO USEFUL GAIN, UNINFORMATIVE and UNDECIDED. Say what follows PAIRING EFFECT ONLY.
- **N4.** Total compute is not stated: 36 runs at four times 75 minutes is about 180 job-hours.
- **N5.** The test rules are the first ten *training* rules. "Known rules" is accurate; keep that word in the conclusion.

## What held up
*Verified by running*
- **Same inputs:** the hash of every network input over 250 steps is identical for `true`, `none`, `shuf` and `told`. Code reading confirms the same start and a separate random stream for the permutations.
- **No leak found:** on 96 symmetric surfaces of spent kinds, the seven conventional methods and one trained network all have centred excess within |z| ≤ 1.25. Reordering the question items changes no answer (largest change 0.000007), so item order carries nothing.
- **Symmetry claim:** the 48 maps send the cube onto itself. Scale, clipping and clipped readings have matching distributions for three symmetries (smallest of 26 p-values .03 and .013 on two surfaces), and differ strongly in the lopsided world, as they should. The argument is also exact: scaling uses only the pool, clipping is a fixed function, and the surface is drawn independently of h.
- **Rules:** for seeds 0 to 5 there are no ties and no rounding disagreements.
- **Conventional methods work:** on 48 surfaces of spent kinds ICA gets 68.5 / 79.0 and PCA 63.5 / 73.4. My attempts at something stronger did not clearly win: a decoder fitted to the population 67.6 / 80.7, ICA with 5 or 8 components 57.8 and 53.1.
- The 13 existing tests pass. Training, evaluation, symmetric check and scoring run end to end with stand-in families.

*Only read:* index alignment of pools, questions and readers; the memory bank; the population fit; the few-example fitter (beyond its passing tests); the freeze record.

## Not checked
- The blind families' code, and whether its hash matches the freeze record.
- Behaviour at 16,000 steps, `met` after real training, and seed-to-seed training noise.
- `shuf`'s damage at the chosen setting beyond 250 steps.
- Settings A, B and C on hidden kinds. I left these unscored so as not to break the tuning plan.
- The cited papers and the novelty statement.
- The X10 16-answer measure, beyond seeing that it runs.

One constraint slipped: two of my small scripts overlapped for under two minutes.

READY AFTER FIXES

---
*Added by the author, 2026-12-20, not by the reviewer.* The same reviewer checked commit 7fb97e0 and reported M1 to M7 fixed and no error in the frozen code. Two further suggestions were applied before the stamp: the launcher's check also verifies the frozen hashes, and the scorer also refuses missing trained-kind surfaces.
