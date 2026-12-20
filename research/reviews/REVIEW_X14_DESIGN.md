# Independent review of the X14 draft, before registration (2026-12-20)

Reviewer: a fresh agent with no part in the design. Model-written, like the experiment. Draft reviewed: commit 619d6c7; line numbers refer to it. The files changed while I was finishing (02:49 local); I did not review those changes.
**Second version of this review.** The first stood for a few minutes and was already read by the author. Changed: its D2 and D4 became M4, because the argument that averaging cancels the effect was wrong. Its D3, D5 and D6 are now D2, D3 and D4.
I did not open, list or import `experiments/x14/blind/`. All tests used X12's spent families or seed 90.
Scratch scripts, outputs and predictions: `/private/tmp/claude-501/s/757690537273/scratchpad/rev14.vwFM` (temporary; the numbers that matter are copied here).

## Verdict: REGISTER AFTER THE LISTED FIXES
For fixed surfaces I found no blocker. The counterfactual is exact, the leak checks are sound, and the registered verdict labels follow the protocol.
What needs repair: two side labels that can be false, a missing control for composition, one overclaim about what removing the reference proves, one undisclosed fact about the test rules, and a side test that is not what the text says.
**If part B moves to new instances (`X14_FIXED=0`), the present files cannot run it (B1).**

## BLOCKER (only if part B uses new instances)

**B1. `X14_FIXED=0` cannot be used for a counted run.** *(read; the scorer part run)*
- The cloud image sets only thread variables (`cloud14.py` line 5). Networks would train on **fixed** surfaces there, while the Mac evaluated new instances.
- The scorer refuses any file made with an `X14_` variable (`score14.py` lines 12 and 15). My synthetic run with `X14_FIXED=0` ended in `AssertionError ('A_asym', 0)`.
- The `explicit` rival disappears (`run14.py` line 9), so S10 cannot be scored. S6 to S9 were forecast after the fixed-surface pilot.
- The pilot's pass rule (own twist nearer in 75% of choices) is not the verdict's rule (`direct1` must separate the twists by 10 points in matching and 4 in accuracy). P6 can pass and the counted run can still end UNINFORMATIVE.

*Smallest fix:* change the **default** in `x14.py` line 19, not the environment. Rewrite part B's text, the rival, S6 to S10 and the limits. Require P6 to clear the verdict's own thresholds with room, for example 20 and 8 points, before choosing it.

## MAJOR

**M1. Two side labels can be false.** *(run, synthetic scores)*
- *Practical value ignores the leak check* (`score14.py` line 52). With a leak planted in one system the scorer printed `1: NO CLAIM (leak check failed)` and beside it `1 practical: SUPPORTED`; the same for 3a. X12's protocol ruled this out ("except after a failed leak check").
- *"Replaces the natural relation" ignores verdict 2* (line 59). I made both chain networks prefer twist 1, which is liking and not composition. The scorer printed `2: NO USEFUL COMPOSITION` and beside it `replaces the natural relation: YES`. It also prints YES after NO CLAIM and UNINFORMATIVE. The cause: the twist-1 network alone lifts the average of "own minus natural".

*Effect:* a quotable positive label for a failed question. S2, S4, S5 and S7 are scored on these labels.
*Smallest fix:* print NO CLAIM for practical value when the leak check fails. Print the "replaces" label only when the question is SUPPORTED, and require it of `chain1` and `chain2` separately.

**M2. Removing the reference does not separate "finding correspondences" from "translating into a known view".** *(read)*
The draft's "Why" says X12 could not tell these apart and that X14 removes the cause. But the network describes each surface **alone**. It never sees two surfaces together (`Phi.forward`; `task` lines 47 and 48). Matching then compares two separate descriptions. So every success in X14 is, by construction, translation of each surface into a learned common view.
Two shared anchors also remain in part A: the one lopsided population, which names each attribute by its distribution, and the same 256 rules asked on every training surface in true attribute terms (`run14.py` line 41). The identifiability note is right that the *task* needs no frame. It does not follow that the *trained network* has none.
*Effect:* SUPPORTED would be read as more than was shown. What X14 does test is whether an **external** reference surface is needed.
*Smallest fix:* say exactly that in "Why" and in the limits, and name the two remaining anchors.

**M3. The rule-transfer test uses rules the networks were trained on, and the draft does not say so.** *(read)*
`E.rules(seed, ...)` returns the 256 training rules first. Training uses all of them (`run14.py` line 41). The tests take the first ten of the same list (lines 8 and 32). The draft says "under an unnamed rule" and "known kinds of rule".
*Effect:* `true` − `none` stays fair, since both practised them. `true` against a conventional method does not: only the networks practised these ten rules. This touches S4, S5 and the practical label of 3a. "Downstream rule transfer" means transfer of *practised* rules to a new surface.
*Smallest fix:* state it in question 3, in the limits and beside the practical label. Better: test on the ten held-out grammar rules that the same function already selects (it returns them as functions, so `R` needs a small change).

**M4. "Own minus other" measures the effect of the middle link, not yet composition. The control that would separate them is missing.** *(argued; one network run)*
The draft says any liking for one twist cancels. That is true only of a liking that does not depend on which twist was trained. The two twists are drawn alike, so anything that training on the own twist *causes* has the same expected size in `chain1` and in `chain2`. Averaging keeps it.
Such an effect need not be composition. The outer links follow the natural relation, so a good guesser could place group 1 with group 2, and group 4 with group 3, without their pairs. Training could also push the other twist's partner away. `cut` cannot show either, because it has no middle link.
I trained the missing control once: seed 90, twist 1, fixed surfaces, 1,500 steps, **only the middle link paired**.

|groups|matching: twist 1, twist 2, natural|accuracy: twist 1, twist 2, natural|
|---|---|---|
|2–3, the bridge, paired|99.7, 52.3, 56.5|88.6, 48.1, 51.4|
|1–3, never connected|52.1, **31.1**, 57.3|51.8, **38.1**, 57.1|
|2–4, never connected|50.5, 51.1, 60.3|50.6, 45.3, 59.2|
|1–4, endpoints, never connected|52.1, 54.2, 56.9|50.6, 51.4, 52.4|

*Reading it:* at the endpoints there was **no** false gain (−2.1). Between groups 1 and 3 there was a "gain" of +21 with the own partner at chance. One network cannot say whether that is a chance liking, which would cancel, or an effect of the training, which would not.
*Effect:* a SUPPORTED for question 2 or 3b could be challenged as not being composition.
*Smallest fix:* add middle-only networks for both twists, and let SUPPORTED require the chains to beat them, interval above 0. That is 12 more trainings (60 instead of 48), about $0.70, inside the cap.
*Cheaper fallback:* require the own level above 50, interval included, and state the assumption. This is weaker: if features that no twist changes lift every partner to about 70, as in the early pilots, the level passes anyway.
I trained no `chain` or `cut` network, so the forecasts stay clean of those. This result belongs under "Seen before forecasting".

## MODERATE

**D1. The side test does not use "the same families and instances".** *(run)*
The second surface is made after the first has drawn its unlabelled items, and the populations use up different amounts of the random stream (`run14.py` line 36). Over 60 pairs of spent families, practised against new population: first surface identical 60/60, second surface identical **0/60**. Positive control, the practised population twice: 60/60.
The protocol and the scorer's heading (line 61) both claim the same instances.
*Smallest fix:* give each surface its own generator, for example `[..., k, 0]` and `[..., k, 1]`. Otherwise correct both texts.

**D2. A network that does not compose is noisier than the power table assumes, so a negative answer is unlikely to be reached.** *(run)*
In the network of M4 the five unpaired links (those above, and 1–2 and 3–4) gave twist 1 minus twist 2 of −8, −1, −2, +15 and +21, a spread of about 12 points. The table stops at 6. With the registered functions and no true gain:

|noise between seeds (SD)|NO USEFUL COMPOSITION|UNDECIDED|
|---|---|---|
|6|.65|.34|
|12|.21|.77|
|18|.11|.88|

False SUPPORTED stays near 0. A true gain of 10 is found in only 14% of cases at SD 12, so "found at any noise up to SD 3" is correct but too narrow.
*Smallest fix:* add these rows, and say that failure to compose would most likely end UNDECIDED.

**D3. "Seen before forecasting" leaves out the population check.** *(read)*
`popcheck_x12.py` ran X12's networks on **all six** new populations, with the same seed-to-population pairing as the side test. Direct matching gave `true` − `none` of +2.5 ± 3.4. The part A pilot also saw two of them. S12 forecasts this very quantity. The notes record it; the protocol's list does not.
*Smallest fix:* add one line to the list.

**D4. The explicit chain is a weak rival, so S10 is not a fair race.** *(run)*
It gets 1,024 pairs per link and one random path. A chain network sees about 9 million item pairs, roughly 190,000 for each trained couple of surfaces. Averaging the same maps over all 16 paths raised its own-twist percentile from 86.4 to 91.3 (seed 90, 8 couples).
*Smallest fix:* average over the 16 paths, or state the two budgets beside S10 and draw no conclusion from a network win.

## MINOR

- **N1. Negative labels favour the rivals.** `true` is read plainly while rivals get the better of two readings. That is cautious for SUPPORTED but not for NO USEFUL GAIN or REJECTED. In a synthetic run where only `true_c` was good, the scorer printed NO USEFUL GAIN and REJECTED. X12 guarded against this with `true_best`. On spent families `true_c` was poor (52.2), so it is unlikely to matter. Fix: require the negative labels of `true`'s better reading too.
- **N2. The time check looks at the wrong network.** `same` took 1.5 times as long as `true` in X12 (mean 86 against 57 minutes). A `true` projected at the permitted 110 minutes means about 165 for `same`, beyond the 145-minute limit. Fix: lower the threshold to 90 minutes.
- **N3. `ref` does not isolate the reference surface.** It also had a quarter fewer ordinary pairs and another random stream. "They show what the reference surface contributed" should be "they show the effect of swapping a quarter of the pairs for reference pairs".
- **N4. False alarms.** 19 systems with two checks each give about a 4% chance of a false alarm if independent, and one in any system blocks questions 1 and 3a. Say so.
- **N5. Not enforced by code.** Nothing checks the hashes of `test14.py`, `score14.py`, `explicit.py` or X12's `true` networks at run time. Evaluation files are opened with `'w'`, so a rerun overwrites evidence. Fix: list these files in the hash table and open outputs with `'x'`. The table must also hold every file in `cloud14.FILES`, including those of X9 to X11, or the launcher stops.
- **N6. Wording.** "Both twists' partners and the natural partner are offered" sounds like one list. Each is ranked in a separate list (`run14.py` lines 22 and 23). "Fixed, always the same" surfaces are still rescaled by each new pool.
- **N7. The byte-for-byte test** compares a copy of the pair-drawing loop, not `train` itself, and skips the answer term. I checked `train` directly and it is right (below). Consider adopting that version.

## Checked and found correct
- **The counterfactual in training** *(run)*. I recorded every network input inside the real `train` for `chain1` and `chain2` over 40 steps. Answer inputs, unlabelled readings and kind labels: 0 differences. Pair readings: 319 differences, exactly the 319 middle-link pairs, all on the far side. Negative control (`chain1` against `cut`) differs, as it should.
- **No other route for the twist** *(read)*. It enters only at `graph` line 59. Answers use natural rules in every group, pools are never twisted, and the population is unchanged by the twist. In evaluation every network gets the same readings, and the right answers use the inverse twist correctly.
- **The scrambled twin is exact** *(run and argued)*. A perfect matcher scored 49.99, 49.95 and 49.95 in three populations (standard error .11). The small same-cell term in the note is only an upper bound: for randomly drawn items the code's shift makes those pairs fair too.
- **The 48-symmetry check is right for two surfaces** *(run)*. Honest guesses: +0.7 (z 0.6) and −0.03 (z −0.5). One leaked answer in ten: +5.2 (z 73).
- **Identifiability note** *(read)*. Sections 1 to 6 hold as stated. Section 4 needs unlimited unlabelled readings. Section 6 describes twisting the whole second half; the code twists only the middle link. The pair data are equivalent, but the answer term keeps natural rules on both sides. That gives no hint of the twist.
- **Part A has no reference surface** *(read)*: none in pairs, answers or test; every surface gets a random turn.
- **Scorer** *(run on synthetic data, and read)*. The four registered verdicts came out as the protocol says in all eight valid scenarios. The order, margins, 99% rule for `cut`, family and seed resampling, and refusal of changed settings are as described.
- **Conventional methods are not handicapped by missing the population** *(run, 33 pairs)*. Telling them the practised population, as X12 did, changed Gromov-Wasserstein by +0.6 ± 3.7 in matching and −2.2 ± 3.1 in accuracy.
- **Counts, seeds, sizes and upload list** *(read)* match the text: 48 trainings, 132 and 128 records per file, 1,536 stored surfaces. Cost and memory look safe from X12's record.

## Only read, or not checked
- Only read: the cloud launcher, the side-test populations, `met`, `same`, the memory method.
- Not checked: the blind families; anything on Modal; a full evaluation run or its time on the Mac; `E.rules` itself (memory); the published prior art; the unfinished P6 pilot.
- My middle-only network is one seed, one twist and 1,500 steps. Treat M4 and D2 as warnings, not measurements.

## My predictions that failed
- I expected the middle-only network to gain about +6 at the endpoints. It gave −2.1.
- I expected conventional methods told the population to improve by 1 to 2 points. The best one did not.
- The others came true: exact counterfactual, different second surface, exact twin, sound 48-check, better 16-path chain, refusal of `X14_FIXED=0`.

**Two slips of mine.** The tests took about 16 to 17 minutes, slightly over the 15 allowed. And my training script first saved its network as `mid1.pt` in the repository root. I moved it to the scratch folder within minutes; nothing else in the repository was touched.
