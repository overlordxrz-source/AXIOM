# X13 (DRAFT, future): continuously generated variety against a fixed pool, and its interaction with correspondence practice

**Status: recorded plan. Not registered, not built, not run.** Written 2026-12-20 GMT while X12 was still training, before any X12 score was seen. Proposed by the owner after X11's review.
It changes nothing in X11 or X12. X11's registered verdict (FLAT within 1 point, 12 kinds against 1) stands.

## Questions
1. At the same training budget, does **continuously generated** variety generalise better than a **fixed pool drawn from the same generator**?
2. Does generalisation grow with **structural** variety, and does it **saturate**?
3. Does continuous variety **interact** with X12's correspondence practice: do the two together give more, or less, than the sum of each alone?

All three are judged on **fresh families** written for this test.

## Why X11 does not answer this
- X11's endless arm mixed two changes: 12 author-written kinds **and** half of all draws from a generator. Its +1.02 over one kind ([reading](../../results/X11/READING.md)) is a post hoc contrast.
- There was no fixed pool from the same generator. So the gain may come from endlessness, from the generator being a good teacher, or from look-alikes of two hidden kinds.
- X11's stopping rule forbids a further registered test that only adds kinds in its range, and its text counts the endless arm in that range. The review found the endless arm was not shown flat. X13 is opened at the owner's request on that ground, and differs in three ways: the pool and the endless stream share one generator, the range is far larger, and it has the interaction.

## Prior art
- **Internal, closest: the [X9-R1 pilot](../../results/X9/READING.md)** (exploratory; varied the *rules*, not the surfaces). Experience of 1 to 256 random families helped, then **levelled off**: 256 against 64 gave +0.3 ± 0.5. At equal labels, 64 families beat 7 by +2.4 ± 0.7 with 64 labels; the same claim at 16 labels was withdrawn.
  Its plateau could not be read: training steps were fixed, so each family got a quarter of the updates, and only about 174 of the 256 were distinct. X13 therefore has the four-times budget, pools without repeats, and a continuous arm, none of which X9 had.
- X11 (above) varied surfaces from 1 to 12 kinds. X12 supplies the training engine.
- **Published (search results and abstracts only; papers still to be read before registration):**
  - [Raventós and others, 2023](https://arxiv.org/abs/2306.15063): a small pool of training tasks is memorised; above a threshold, a finite pool is enough to solve unseen tasks. The threshold moved with weight decay and model size. **This is the strongest reason to expect saturation.**
  - [A 2025 follow-up](https://arxiv.org/abs/2506.05574): the number of tasks is only one axis; how much of the task space they cover is another.
  - [CoinRun](https://arxiv.org/abs/1812.02341) and [Procgen](https://arxiv.org/abs/1912.01588): more generated game levels narrow the gap to unseen levels; some games need about 10,000.
- These test mostly on new draws from the **same** generator. Fresh families from outside it, and the interaction with correspondences, are the parts I did not find. One short search; novelty unconfirmed.

## Two traps the design must avoid
**Trap 1: fresh numbers are not fresh structure.** Every draw of X11's generator changes both the recipe and its constants. The generator is therefore split, with an identical overall distribution (to be tested):
- **Structure:** number of layers (1 to 3), each layer's channel layout (3), response curve (9) and three yes/no features; how layers combine (3); channel shuffle, dense mixing, rounding. About 41 million recipes.
- **Constants:** everything else (widths, offsets, angles, random matrices).

**Trap 2: a floor can fake an interaction.** In X12's one practice check, the system without correspondences scored about 53% with zero examples, near chance. If variety cannot show there, any help it gives to the paired system looks like an interaction. See "Interaction" below.

## Training conditions
|condition|structures|constants|what it isolates|
|---|---|---|---|
|`F8`, `F64`, `F512`|fixed pool of N surfaces|frozen|the fixed pool|
|`S1`, `S8`, `S64`, `S512`|fixed pool of N structures|fresh at every draw|structural variety alone|
|`C`|fresh at every draw|fresh at every draw|continuous variety|

- `C` − `F(N)`: continuous against fixed (question 1). `S1` to `C`: structural scaling (question 2). `S(N)` − `F(N)`: what fresh constants add.
- Pools are nested and contain no structure twice. Each seed draws its own pool, so luck with a pool is part of the error. `F(N)` uses the same structures as `S(N)`.
- **Identical budget:** same network, start, optimiser steps, surfaces per step (60, so 960,000 draws per run), questions, unlabelled readings and forward passes. Items and questions are fresh in every condition. Only which surface is drawn differs. In `F512` each surface returns about 1,900 times; in `C` essentially never.
- The number of **distinct** surfaces is reported as an acquisition cost, with the gain per distinct surface. Generated surfaces are nearly free; real instruments are not.
- The author-written kinds of X10 and X11 are not used in training, except in the positive control.

**Crossed with correspondence practice:** every condition is trained with X12's `true` and `none`. X12's `same` (a matching exercise without a second surface) is added at `F8` and `C`, so that "matching practice helps more with variety" can be told from "correspondences help more with variety". `shuf` is left out: X12's review showed that beating it proves little.

**Controls**
- **Positive:** `C` with the fresh families added to training. If it gains nothing, the test is uninformative.
- **New draws from the generator:** every network is also tested there. Small fixed pools should fail and `C` should succeed; otherwise the manipulation did not work.
- **Budget:** `S64` and `C` again at four times the steps, fewer seeds. If their gap grows, an apparent saturation was a limit of training, not of variety.
- **Conventional methods** as in X12, plus the memory of training surfaces filled from the same pool as the network. X12's leak check is kept, and the positive claims keep to the lopsided population, where the answer can be known at all.
- **Free extra:** X12's saved networks can be tested on the new families, as a link between the two experiments.

## Fresh families
- **24 families**, written **after** the generator and training code are frozen, by at least two separate authors who see neither the generator, the earlier families nor their names. All families of X10 and X12 are spent and may not be used.
- Where possible, and only with the owner's approval, one author is outside this project, or some families come from published instrument physics or real recordings. A generator and families written by the same kind of model may share habits; that limit is stated with any result.
- Why 24: in X11 the five kinds, not the seeds, limited the conclusion. With X11's spread between kinds (0.67 points), 5 kinds give an interval of about ±0.84 and 24 give about ±0.28.
- Each family's closeness to the generator is measured by a frozen rule before scoring. **A positive claim must also hold on the half of the families farthest from the generator.** X11's endless gain came 72% from two kinds.

## Measures
- **Variety (questions 1 and 2):** X11's measure, the gain over the best conventional method with 16 answers, averaged over `true` and `none`, and shown for each.
- **Interaction (question 3):** X12's zero-example accuracy and matching.
- Intervals over seeds **and** over families; both must support a claim. Each network's reading (raw or fitted) is chosen on new draws from the generator, never on the fresh families.

## Provisional verdicts (margins to be fixed by simulation before registration)
**Continuous against fixed:** BETTER THAN A POOL OF N if `C` − `F(N)` is at least 1 point with its interval above 0. POOL OF N IS ENOUGH if the interval's upper end is below 1 point. Otherwise undecided. Given for each N, corrected for three comparisons.

**Structural scaling,** in this order:
1. FLAT: the upper end of `C` − `S1` is below 1 point.
2. UNDECIDED: `C` − `S1` averages below 1 point or its interval reaches 0.
3. STILL RISING at 512: `C` − `S512` has its interval above 0.
4. SATURATED BY N: the smallest N for which the upper end of `C` − `S(N)` is below 1 point and below half of the total rise. **"No significant difference" never counts as saturation.** It is called saturation of variety only if the four-times budget does not reopen the gap.
5. RISING, SHAPE UNDECIDED: anything else.

**Interaction:** I = (`true` − `none`) under `C` minus (`true` − `none`) under `F8`.
- TOGETHER MORE: I averages at least 2 points, interval above 0. TOGETHER LESS: the mirror image. NO USEFUL INTERACTION: the whole interval lies within ±2. Otherwise UNDECIDED.
- It must keep its sign on the log-odds scale, so that it is not an artefact of a floor or ceiling.
- If `none` is not above the untrained network under `C`, the result is worded "variety helps correspondence practice", not "the two add up to more than their sum".
- If the same interaction appears for `same` − `none`, it is about matching practice, not correspondences.

## First step: a cheap gate on spent families
`F8`, `S8` and `C`, each with `true` and `none`, 3 seeds, tested on spent families and new generator draws: 18 trainings. It sets the spread for the power simulation and the final number of seeds. **Stop before building the rest if:**
- `C` does not beat `F8` on new draws from the generator (the manipulation fails), or
- the simulation says the interaction cannot be decided at an affordable number of seeds. Then questions 1 and 2 are registered without question 3.

The interaction is the costly part. If the seed-to-seed spread of `true` − `none` is 1 point, 8 seeds give an interval of about ±1.2; if it is 2 points, about ±2.4, and even 16 seeds only ±1.5. X12's results will show which it is.

**Size:** at 8 seeds, 128 main trainings, 16 for `same`, 8 for the positive control, and the four-times runs, worth about 64 more at 4 seeds. That is roughly five times X12, to be priced from X12's bill and approved by the owner first.

## What X12's result changes (fixed now, before it is known)
- SUPPORTED, GAIN NOT FULL, UNDECIDED: run as planned.
- NO USEFUL GAIN: question 3 stays. X12's stopping rule forbids only more pairing practice at 16 kinds; whether pairing needs variety to work is a different question. It must then pass the gate with `true` − `none` clearly above 0 under `C`.
- UNINFORMATIVE or NO CLAIM: repair the test first; questions 1 and 2 may go ahead.

Nothing in X12's scores may be used to choose which conditions are reported.

## Provisional forecasts (written before any X12 score; to be renewed at registration)
|id|statement|p|
|---|---|---|
|P1|on new generator draws, `C` beats `F8` with its interval above 0|.93|
|P2|on fresh families, `C` beats `F8` by at least 1 point, interval above 0|.45|
|P3|on fresh families, a pool of 512 surfaces is enough|.70|
|P4|structural scaling: FLAT .25, UNDECIDED .25, SATURATED by 512 .30, STILL RISING .08, SHAPE UNDECIDED .12|sums to 1|
|P5|fresh constants help: `S8` − `F8` has its interval above 0|.50|
|P6|interaction: TOGETHER MORE .20, TOGETHER LESS .07, NO USEFUL INTERACTION .18, UNDECIDED .55|sums to 1|
|P7|any condition beats the best conventional method on fresh families by 1 point, interval above 0|.20|

**What would change our direction.** If variety is flat or saturates early while the positive control works, more generated data of this kind is not the route to unfamiliar representations at this scale, and effort moves to the training signal or the architecture. If it is still rising at 512, scale is worth paying for.

## Before registration
1. Split the generator; show that its distribution is unchanged and that pools, nesting and budgets are as described.
2. Read the papers above.
3. Run the gate; simulate the verdict rules, including a true zero interaction and a floor.
4. Fix margins, seeds and cost; independent design review.
5. Freeze; only then commission the fresh families; then stamp.
