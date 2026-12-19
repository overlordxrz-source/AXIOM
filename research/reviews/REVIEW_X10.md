# Independent review · PACKET_X10 · 2026-12-19

Reviewer: fresh agent, no shared context with the author. Reading reviewed: `results/X10/READING.md` as committed in d8a0e31, unchanged at HEAD 450fe3f. No existing file was changed and no git state was changed. Every script is in a `mktemp -d` scratch directory and none is cited as evidence for later work.

**Bottom line.** The negative result stands, and it is stronger than the reading says. Every table number I rescored with my own code matches. I retrained the scored network for seed 1 and it reproduces the stored answers bit for bit. No change of pairing, block scale, context size or read-out layer opens the zero on new surfaces. The same architecture, trained on those kinds instead, does gain 3 to 5 points there in the same test harness (2 seeds), so the zero is not a bug in the new-surface path.
The main correction concerns what was learned. Apart from decay curves and bumps, the known-surface gain with familiar rules belongs to the **16 trained instances per kind**. It is gone on a new instance of the same kind, most clearly for quad and tanhnet, where there was room to gain. The registered "middle" cells show this, and the reading leaves them out.

## Verdicts

|claim|verdict|
|---|---|
|1. No gain on new surfaces, both seed sets; stop rule fired|**Confirmed**|
|2. The zero is informative|**Confirmed with correction.** Now supported by a direct positive control (post hoc, 2 seeds). "Learned its training surfaces" holds for the trained instances, not for the kinds. Of the 7 to 9 points of told-x room, this architecture reached 3 to 5 once it had met those kinds|
|3. Familiar/familiar gain of about 2 points|**Confirmed with correction.** Positive in 12 of 12 seeds. It holds on surface instances used in training, and its size depends on how often decay curves were drawn|
|4. New rules, known surfaces: bar met in seeds 0–5, missed in 6–11; two kinds carry it|**Confirmed with correction.** The bar statement is exact. The sizes +1.3 and +1.6 depend on how the control arm is chosen, and the "without two kinds" figure is biased downward by selection|
|5. More kinds did not help on new surfaces|**Confirmed with correction.** True beside raw readings, which is the registered arm. The description *alone* does improve with more kinds, by 0.6 to 1.4 points, but stays below the best conventional arm|
|6. Complementary gain only on known surfaces, established only with familiar rules|**Confirmed**|
|7. 5 of 12 forecasts, Brier .195|**Confirmed** (.1952)|

## What I ran
Rescoring, six retrains (about 30 minutes of single-core time in total, at most two processes at once; the packet suggested about 25), and the probes below.

**A. Rescoring with my own code (`score_x10.py` not imported), all 12 files.** 16 answers, gain of `many4+raw` over the best arm by cell mean:

|structure / surface|seeds 0–5|seeds 6–11|12 pooled|
|---|---|---|---|
|familiar / familiar|+2.14 ± 1.89 (6/6)|+2.40 ± 1.76 (6/6)|+2.27 ± 1.06 (12/12)|
|familiar / unfamiliar|−0.07 ± 0.30 (2/6)|−0.05 ± 0.59 (2/6)|+0.04 ± 0.33 (5/12)|
|unfamiliar / familiar|+1.28 ± 1.49 (5/6)|+1.55 ± 2.99 (4/6)|+1.47 ± 1.19 (9/12)|
|unfamiliar / unfamiliar|−0.13 ± 0.22 (2/6)|−0.46 ± 0.66 (1/6)|−0.30 ± 0.31 (3/12)|

Room (told x minus best arm) on new surfaces: +8.8 and +7.4, then +8.6 and +7.1. Gains over memory, the 4- and 64-answer figures, wrong context, few against many, and the per-format table all match the reading. Forecasts P1 to P8 and P10 to P12 were recomputed; P9 follows from the fusion below. Rerunning the author's scorer reproduces `score_primary.txt` and `score_replication.txt` exactly.

**B. Own fusion (different optimiser; halves, and leave one rule out).** Adding the network at 16 answers, halves: +1.20 and +1.11 (familiar/familiar), +0.06 and −0.04, +0.63 and +0.91 (4/6 each; 5/6 each with leave one rule out), −0.02 and −0.04. Told x on new surfaces adds +6.7 to +8.2. Claim 6 does not depend on the author's fit. With unfamiliar rules on known surfaces, "not established" is a close call (12 seeds: +0.77 ± 0.62, 8/12; leave one rule out +0.86 ± 0.67, 10/12).

**C. Control arm chosen without looking at the scored rules** (post hoc: choose per seed on half the rules, score on the other half):

|known surfaces|seeds 0–5|seeds 6–11|12 pooled|
|---|---|---|---|
|familiar rules, one arm per seed|+1.61 ± 1.04 (6/6)|+2.42 ± 1.70 (6/6)|+2.02 ± 0.86 (12/12)|
|familiar rules, one arm per kind|+1.78 ± 1.11 (6/6)|+1.85 ± 1.27 (6/6)|+1.82 ± 0.69 (12/12)|
|unfamiliar rules, one arm per seed|+1.17 ± 1.06 (5/6)|+1.31 ± 1.64 (5/6)|+1.24 ± 0.80 (10/12)|
|unfamiliar rules, one arm per kind|+0.99 ± 0.82 (5/6)|+1.05 ± 1.29 (5/6)|+1.02 ± 0.62 (10/12)|

So the verdict at the bar depends on the control rule. With one arm per kind, the primary seeds would miss (+0.99) and the replication would pass; with one arm per seed, both would pass. The registered rule is the cell mean, so the reading's pass and miss stand.

**D. Known kinds, trained instance against new instance** (raw files; registered cells, post hoc split; 16 answers, familiar rules, over raw readings):

|kinds|arm|instance used in training|new instance, same kind|
|---|---|---|---|
|decay, bump|network + raw|+5.5 ± 2.3 (7/7)|+5.4 ± 1.9 (7/7)|
|the other six|network + raw|+0.9 ± 0.6 (10/12)|**−0.2 ± 0.3** (4/12)|
|the other six|network alone|+0.9 ± 0.9 (10/12)|**−0.9 ± 0.4** (2/12)|
|quad, tanhnet|network alone|+3.1 ± 1.9 (5/5)|**−1.3 ± 0.5** (0/5)|

Quad and tanhnet are the decisive rows: told x was still 5.3 and 2.9 points above the best arm on their new instances. Linmix, warp and prod had under 1 point to gain, so their zeros say little.

Decay and bump are the two kinds whose instances resemble each other (`copy_check.txt`: .96 and .99; the rest .47 to .75). Whole middle cell, familiar rules, over the best arm: +1.15 ± 1.56 (4/6), then +1.81 ± 1.76 (5/6). With unfamiliar rules: +0.81 ± 2.22 (3/6), then +1.40 ± 2.35 (4/6).

**E. Exact retrain, seed 1** (`many1`, then the scored `many4`; also `many1` for seed 6). Replaying the task stream gives a maximum score difference of 0.0 from the stored answers for raw, pca_expert, the network and network + raw, on every replayed task. For seeds 1 and 6 and these four arms, the raw files therefore come from the registered code.

**F. POST HOC DIAGNOSTIC on that network: does the new-surface zero depend on a design choice?** Seed 1, `many4`, 16 answers, scored tasks; familiar / unfamiliar rules:

|arm|accuracy|
|---|---|
|raw; best single kernel; told x|78.8 / 74.5; 78.8 / 74.5; 88.7 / 83.3|
|network + raw, as registered|78.5 / 74.4|
|network block ×0.25, ×0.5, ×2, ×4|78.8 / 74.8, 78.9 / 74.7, 78.7 / 74.2, 78.8 / 74.2|
|128 or 512 context items instead of 48|78.5 / 74.0, 78.4 / 74.1|
|96-number hidden layer instead of the 32 outputs|78.8 / 74.5|
|paired with kernel, wide kernel, pca_expert|78.2 / 74.7, 78.6 / 74.3, 78.8 / 73.9|

Nothing moves it by more than 0.5. The hidden item *is* in the description: a linear read-out from 1,000 told examples gets R² .91 to .999 on the blind surfaces (raw: .79 to .997). It is not laid out so that 16 answers can use it.

**G. POST HOC POSITIVE CONTROL.** The same engine, rules and steps, trained on 16 *other* instances of each blind kind, then tested on the scored tasks. This is not a candidate method and must not be used for tuning.

|16 answers, new surfaces (familiar / unfamiliar rules)|raw|X10 network of equal steps + raw|network that met those kinds + raw|told x|
|---|---|---|---|---|
|seed 1, 16,000 steps (`many4`)|78.8 / 74.5|78.5 / 74.4|**83.1 / 79.6**|88.7 / 83.3|
|seed 6, 4,000 steps (`many1`)|75.5 / 73.3|75.2 / 73.9|**78.8 / 77.8**|82.6 / 80.5|

The reverse also holds. On decay, warp and quad, which it never met, that network + raw scores *below* raw with familiar rules (81.7 against 83.0; 75.1 against 77.6); with unfamiliar rules the two seeds disagree (77.0 against 75.9; 76.2 against 77.7). Experience helps on the kinds met, whichever set that is. Even this network gains nothing on ledger digits (73.8 against raw 75.5; 73.0 against 73.0) and little on contact distances.

**H. POST HOC: does memorising 128 instances explain the zero?** Seed 1 retrained with a fresh instance at every draw (16,000 steps). The quad gain on the old instances disappears (+2.0 to −0.3), decay and bump keep theirs, and new surfaces stay at zero: network + raw 78.5 / 74.1 against raw 77.9 / 73.8 and wide kernel 78.3 / 74.3. So, in this seed, fixed instances explain part of the known-surface gain, not the new-surface zero.

**Does any extra block help?** No. Over 12 seeds at 16 answers, untrained + raw minus raw is −1.0 ± 0.5 (familiar/familiar), −0.1 ± 0.4, +0.6 ± 0.7 (unfamiliar/familiar, where the trained network adds +2.4 ± 1.0) and +0.1 ± 0.5. In the seed 1 replay, raw + pca_expert reaches 84.1 / 78.8 on known surfaces against 86.9 / 81.2 for network + raw.

**I. Clipping at ±5.** On blind surfaces at most 0.42% of readings are clipped (epidemic_counts), and the linear read-out of x changes by at most .015. It is not a cause.

**J. Provenance.** The protocol's SHA-256 matches both timestamp receipts (09:35:41 GMT). All seven listed file hashes match, and each X10 file has one commit, the registration. Raw files were committed before both scorings (66291fd before 0c2aca4; c474aa1 before d8a0e31). Commit 450fe3f, made as this review began, adds `pairing_check.py` and its output. I found it only after my own analysis. It reproduces, and its per-format and middle figures equal mine. The reading does not cite it yet, and its middle-cell average (43% of the room) hides the split in D.

## Faults

**Moderate (each changes a sentence)**
1. **The middle cells are left out of the reading.** The protocol includes them as a diagnostic (`X10.md`, Conditions table). They show that, with familiar rules, the help already stops at a new *instance* of a trained kind, except for decay and bump (D). `READING.md:61` says the network learned its training "surfaces, nearly"; that was measured only on trained instances, and only on each seed's two `few` kinds.
2. **Each seed's "familiar surface" cell contains only 2 of the 8 training kinds** (`x10.py:107`, `for k in few`), and neither protocol nor reading says so. The likely reason is sound: both the 2-kind and the 8-kind networks must have met those surfaces. This is a gap in disclosure, but it changes how the size of claims 3 and 4 should be read. Decay was drawn in 5 of 12 seeds. Over the best arm per kind, weighting the 8 kinds equally gives +1.3 (familiar rules) and +0.4 (unfamiliar rules). Several kinds have only 1 to 3 seeds, so these are rough.
3. **`READING.md:3`, `:25` ("all within ±0.4") and `:43`: that more kinds did not help on new surfaces holds only beside raw.** Network alone, mean of the two new-surface cells: fixed compute 16,000 steps +1.01 ± 0.79 (6/6), then +0.62 ± 1.12 (4/6); 4,000 steps +1.03 ± 1.10 (5/6), then +1.09 ± 0.94 (6/6); fixed exposure +1.39 ± 0.73 (6/6), then +1.41 ± 1.04 (5/6). P7 and P8 remain misses: the scorer, frozen at registration, uses the + raw arms.
4. **`READING.md:62`, "an untrained network does not help (at most +0.6)", is true at 16 answers only.** At 64 answers, untrained + raw beats raw by +1.2 and +1.9 on new surfaces and +2.5 with unfamiliar rules on known ones (seeds 0–5; the replication agrees). On new surfaces the trained network + raw is no better than the untrained one there (−0.1 ± 0.3 and −0.2 ± 0.3, 12 seeds).

**Minor**
5. `READING.md:31`: dropping the two kinds with the largest gains biases the remainder downward, so −0.2 ± 0.5 does not show absence elsewhere. Bump (+2.1 of 3.4 available, 2 seeds, familiar rules) also gains and is not mentioned.
6. `READING.md:32`: "level on the other six" is too strong. Leaf outline is −1.05 ± 1.85 and epidemic counts +0.34 ± 1.25; these are unresolved, not level. Pairing explains ringdown (network + raw minus raw +0.6 ± 0.8). On ledger digits the network also harms raw (−1.1 ± 0.5, 0/12), about a quarter of that loss.
7. `READING.md:29`, "a tight zero": the interval covers seeds over the same eight blind kinds. Taken over the eight kinds it is +0.04 ± 0.64 and −0.30 ± 0.46 (12 seeds, against the wide kernel). Likewise the intervals for claim 4 do not cover the choice of five rules; dropping any one rule leaves +1.3 to +1.7 (12 seeds).
8. `READING.md:25`: the +7.1 seed (seed 6, quad and decay) is measured against pca_expert, the cell's best arm by mean but that seed's worst. Against the wide kernel it is +5.0; against that seed's best arm, raw, +4.1.
9. `READING.md:63`: "21 minutes" was measured while several seeds apparently ran together (the six seeds' files finish within a minute of each other). The identical retrain took 389 s (6.5 minutes) on one core.
10. `READING.md:62`: shuffled answers give 51 to 53 at 16 answers; at 4 answers 53 to 57. The wrong-context cost of 2.1 there is the primary set's and the 2.8 in line 25 the replication's. Both are right, but line 62 does not say which.
11. `x10.py:112`: the "wrong" format is drawn from all 128 training instances, so about 1 time in 8 it is the same kind. This slightly understates the context effect.
12. "More kinds" also means more instances (128 against 32), so claim 5 does not separate the two.

**No fault found in:** test items leaking into training, sign handling, ties (none that matter), fold construction, or the copy filter. I checked these by reading, plus the bit-exact replay. Near copies were named in the scorer before registration.

## Corrections needed in `results/X10/READING.md`
1. **Line 1:** change "undoes surfaces it has met" to "helps on the surface instances it was trained on (and on new decay curves and bumps)".
2. **Line 3:** "Training on four times as many kinds of surface did not help on new ones" → "... improved the description on its own by about 1 point on new ones, but not beyond raw readings."
3. **Add the middle cells** (table D and the whole-cell figures), labelled diagnostic, with the per-kind split labelled post hoc.
4. **After line 13 or 23:** "In each seed the known surfaces are 4 trained instances of each of 2 kinds; the size of the gain depends on which kinds were drawn."
5. **Line 25:** add "(against pca_expert; +5.0 against the wide kernel)" to the +7.1 seed.
6. **Line 29:** add "The interval covers seeds, not other kinds of surface."
7. **Line 31:** add bump, and say the two kinds were removed because they had the largest gains.
8. **Line 32:** "level on the other six" → "no reliable difference on the other six"; last sentence → "Pairing with raw explains the ringdown loss and most of the ledger loss; on ledger digits the network also makes raw about 1 point worse."
9. **Line 43:** add the network-alone figures from fault 3.
10. **Line 61:** "The surfaces, nearly" → "The trained surface instances, nearly". "It learned those and did not generalise from them" → "It learned those instances; on quadratic and tanh-network surfaces it did not generalise even to a new instance of the same kind."
11. **Line 62:** add "at 16 answers" to both control statements, and the 64-answer untrained figures.
12. **Line 63:** "21 minutes with several runs at once; about 6.5 minutes alone".
13. **Line 67:** keep the conclusion; "*particular* surfaces" → "particular surface instances, and two kinds whose instances look alike".
14. Optional, as review evidence labelled post hoc (2 seeds): the positive control G. It is the best support for claim 2.

## Only read, not run
`check_blind.py`, `check_filter.py`, `copy_check.py` and `headroom.py` (I used their committed outputs), the blind author's statement of what they saw, and the timestamp authorities' signatures (I compared the hash and time, not the certificate chain).

## Still unchecked
- F and H are one seed, G two seeds (one at 4,000 steps). They rule out large effects, not effects below about 1 point.
- Whether many more kinds of surface would produce transfer. This run cannot say, and the reading says so.
- Whether another author's surfaces or rules would behave the same.
- Whether a larger network would learn the quad kind rather than its instances.
- The blind surfaces have now been used for post hoc diagnosis. A follow-up that claims transfer needs new blind surfaces.
