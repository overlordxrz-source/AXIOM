# Review of X16 gate 0 (results/X16/READING_G0.md)
2026-12-20, at commit 9f8b19a. This is an independent, adversarial review; I shared no context with the author. No existing file was changed. Every script and output is in a temporary directory, listed at the end. ± is a 95% t interval over six seeds unless stated otherwise.

## Verdict on the two inputs that release training: RELEASE
**(a) Share of the loss carried by the pool and the items: the rule is met, but the reading's explanation of it is wrong.** I reproduce the frozen scorer exactly: pool .84, items .09, list .07 (`true`, unfamiliar families). Other ways of splitting the same 16 cells:
- **Pool and its statistics as one player:** .74 / .17 / .08.
- **Natural cells only** (statistics from the same pool as the context, list from the same population as the items). Practised population: 78.9. Changing only the pool: 60.9 (−18.0 ± 1.6). Changing only the items and their list: 66.5 (−12.3 ± 1.5). Changing both: 66.8 (−12.1 ± 2.0). The interaction is 18.2 ± 1.7.
  - Any departure from the practised pool and items costs about the full loss, and the costs do not add: the pool costs 18.0 when changed first and −0.3 when changed last; the items cost 12.3 first and −5.9 (they help) last. So shares are not identified; the Shapley average (pool .73) hides this. `met` and `ref` behave the same way.
- **The off-diagonal cells are not clean comparisons.** When the list differs from the items asked, the partner comes from another population than the 63 distractors, so it stands out (84 to 86, above the 78.9 base). Mixed statistics clip 3.8% and 7.3% of readings at ±5, against 0.1% in natural cells.
- **Crowding control.** I gave true attributes noise of seven shapes, calibrated to 78.9 on the practised population. The changed populations then lose −0.1 to 2.8 points of 12, and 4.2 if the noise scales with each population's spread (the absolute-noise model mispredicts single populations, so this is a rough estimate, not a bound). A rough model thus puts the list at a third or less, and pool plus items carry at least about two thirds under every split I tried.

**(b) "The items are still there": passed, but this test could not have failed and carries almost no information.**
- The plan's clause says "from raw readings". Raw readings always contain the items.
- An **untrained** network decodes as well as the trained one: 99.75 / 99.73 against 99.77 / 99.72. Rank error is .028 / .025 against .030 / .026.
- Cutting the description to its top 3 directions still passes the 5-point window (86.2 / 84.8). The test trips only at 2 directions (76.8 / 70.5).
- The targets are ranks in the true orientation, so 256 labels per surface bypass the very turn the reading blames.
- It shows only that the description is a smooth one-to-one function of the readings. Better evidence that the information is there: one global map per pair, chosen with 32 labelled items, repairs 60 to 80% of the loss on 32 other items (finding 2).

**Release.** The fixed rule is met, by (a) under every decomposition, and (b) is met trivially. 2.5 hours is cheap. **Expect a modest payoff.** On the reading's own model and its own scaling, 50 + 28.9 × (model − 50)/(practised − 50): the habit reader maps to about 66, which matches the network's 66.8 now. The reader that knows the population maps to about 72.5 at 64 readings and 75 at 128 (bends .2). So training on changed populations can be expected to recover about 6 to 8 of the 12 points, not all of them.
- Score gate 2 on natural cells only.
- Report the practised population as well.
- Include the random-rotation control from finding 2.
- Do not read a gate-2 gain as evidence for "which attribute is which".

## Findings, most serious first, with replacement wording
**1. Section 1 headline and first bullet are wrong.** Replace "The loss follows the unlabelled pool a surface is read with, not the items asked. Pool (statistics and context) 84%, items 9%, list 7%" by: "**Any departure from the practised pool and items costs about the full loss, and the costs do not add.** Reading practised items with a changed pool costs 18.0; asking changed items with the practised pool costs 12.3; changing both costs 12.1. So the shares are not identified: Shapley shares (pool 84%, items 9%, list 7%) average over a large interaction and over cells where the partner and the distractors come from different populations. A rough crowding model puts the list at a third or less."

**2. Orientation is not specific to "which attribute is which".** Random partner-scrambling maps (best of 48) give −1.6 ± 1.4, so the held-out choice does not inflate. But 48 random rotations in Gaussianised rank space (identity included; none is exactly a relabelling, typically about 40° from the nearest one) repair as much as the 48 signed turns: +10.7 ± 1.3, and +12.6 ± 1.4 with 192 rotations, against +11.5 ± 1.2. They remove .7 and .8 of the loss against .6 (unfamiliar families), and .5 and .6 against .5 (trained kinds).
- At equal natural level the gain is the same on both populations (55.7→74.6 practised, 54.8→75.0 changed). The changed population just has more badly aligned pairs.
- `none` gains +5.6 too. Netted against `none`, the turn's extra repair is 5.2 ± 1.8 of 11.9 (about 44%) for unfamiliar families and 6.4 ± 1.4 of 16.1 (about 39%) for trained kinds, both under half. This qualifies rule 2's "62%" without overturning it.
- GW gains +13.2 on the practised population as well, so "the whole population loss disappears" mostly reflects GW being misoriented everywhere.
- In the pool-only cell, turns in the pool's ranks repair 10.0 ± 1.6 of 18.0. In the items-only cell they repair at most 3.9 ± 1.2 of 12.3.
- Replace the section title by "the network's reading is misaligned as a whole". Replace "Much of it is a wrong turn" by: "**Much of it is a global misalignment.** The best of 48 turns, chosen on other items, cuts the loss from 11.9 to 4.5 (62%); 48 random rank rotations do about as well (70%), so the test does not show that attributes are exchanged. Pool and turn go together: a turn read in the pool's ranks repairs about half of the pool-only loss, but little of the items-only loss."

**3. `both2`: "+6.9 with 32 known pairs … What is missing is a little information" is not supported.**
- `label32` chose "no turn" in 0 of 792 cases, even on the practised population. The predicted turned descriptions are shrunk (variance .46 to .61 of the raw ones, seed 0), and the squared-distance criterion prefers shrunk maps.
- With a known turn imposed on a practised pair, `label32` found it 13% of the time. It scored 73.2, above the right turn itself (69.4), so it does not choose turns.
- The same 32 pairs without any network (kernel regression between raw readings) give 96.1 / 95.0. In description space they give 93.0 / 91.3.
- There is no leakage: `l` and `x` are separate draws.
- Replace the sentence by: "With 32 known pairs a turn choice gains +6.9 ± 1.9, but this arm never keeps 'no turn' and does not identify turns; the same 32 pairs give 95 by plain regression between raw readings. How much information is missing is not measured."

**4. "Not supported: it never met such items" should be "open".** By the fixed rule items still carry under half (.09 to .27), but changing only the items asked (and their list), with the practised pool and statistics, costs 12.3, the full loss, and no turn repairs it (3.8% of those readings are clipped, so part may be standardisation drift). The rare-against-common gradient appears in `none` too (66.0 → 62.9), so it reflects list geometry. Replace by: "*Open, possibly a main part:* changed items read with the practised pool lose the full 12 points, and no turn repairs that."

**5. Rule 1 cites "(raw 99.8 and 99.8)".** Replace by: "items decode at 99.7 and 99.8 from the description (an untrained network gives the same, so this leg could not fail)".

**6. "About half and half" depends on settings.** The habit share of the loss is 64%, 50% and 46% at bends 0, .2 and .4 with 64 readings, and 70%, 64% and 64% with 128 readings (the network standardises with 128). A reader that combines both pools' likelihoods does no better than "informed" (identical to .1), so "informed" stands as the bound. Replace by: "between about half and two thirds of the loss in that idealised setting is habit, depending on bends and pool size".

**7. The unlabelled two-pool methods were never shown able to work.** `pair` loses 5.5 ± 1.0 on the practised population and has no positive control (my own attempt was invalid; see the end). Add: "Both methods lose on the practised population, where no turn is needed, so neither bounds what unlabelled methods can do."

**8. Rules.**
- *"Nothing is dropped from the description (at least .94)"*: raw readings beat `true` on the same surface by +1.2 ± .3 at 1,024 answers and +3.0 ± .6 at 64 (practised, near, proto); `none` reaches .88. Replace by: "Little is dropped: on the same surface `true` reaches .94 to .98 of the true attributes with 1,024 answers, 1 to 1.3 points below raw readings."
- *Band "negative transfer"*: it grows with the number of answers (+2.3 at 16, +0.5 at 64, −3.6 at 256, −3.2 at 1,024), and is absent for trained kinds on the practised population (−0.2 ± 1.5). In my exploratory rerun (3 seeds, same streams, saved values reproduced exactly), `true` kept to its 4 shared directions gives +1.7 ± 2.1 over `none` at 1,024 answers instead of −3.3 (practised population; on changed ones −2.4 ± 3.0 instead of −4.7). Its other-surface decline with more answers halves (proto 64.8→61.4 against 63.2→58.3). Centring each surface on its own pool changes nothing. Replace by: "practice with pairs is worse than none with the full description and this learner; with the 4 shared directions the deficit disappears on the practised population and shrinks on changed ones (−2.4 ± 3.0 against −4.7 for the full description; exploratory, 3 seeds). The learner's use of surface-specific directions is the likely cause."
- *"Closeness goes with the gain, .40"*: it holds within sets too (near .22, far .21, proto .41); per seed .16 to .60.

**9. Distance.** "Full whitening removes it (−6.5 to +6.0), also when fitted once and for all on trained kinds" is wrong for that case: fixed, floor 1e-4, gives +6.0 ± 1.5. Replace by: "Full whitening removes it when fitted per surface or on both pools (+0.7, +1.6) and halves it when fitted once on trained kinds (+6.0 ± 1.5)."

**10. Forecasting, rule 4 overstated.**
- Per population, only the population's own properties, known only to the experimenter, pass: .80 against nearest neighbours .75, and .78 against .74.
- The margin over neighbours has a paired interval that includes 0 (level [−.15, .24], gain [−.12, .20]).
- From unlabelled pools alone the level fails the rule (.80 against .84) and the gain ties (.86 against .85).
- The intervals resample test populations only. When families and fitting populations are resampled too, the lower ends fall to about .07 and .11 (rough).
- Replace by: "useful per population only from properties known to the experimenter, and not clearly above nearest neighbours; from unlabelled pools, not useful by the fixed rule."

**11. Bigger pool.** By the plan's own table, "bigger pools help by 5 points or more" supports "information gone", and trained kinds gain +7.25 ± .85. Also, a context of 1,024 is 16 times the 64 the network was trained with. Replace "*Small:*" by: "*Mixed:* on trained kinds 1,024 readings add 7.2, which passes the plan's bar of 5 (practised population +3.9, difference +3.3 ± .8); the network never saw contexts above 64."

**12. Forecast scoring.** All 19 outcomes and the mean Brier of .233 are reproduced exactly. Two depend on readings the plan leaves open:
- A7 was scored on trained kinds. Under the table's default (unfamiliar families), population costs 12.09 against representation 12.20, which is false, and the Brier would be .249.
- B4 is true on the practised population only (+2.3 on changed ones).
- D4 is a tie (paired interval [−.07, .16]); A3 (+3.39 ± 1.73) is marginal.
Say so beside the table.

**13. Cause table.**
- Information: "items: no" → "not tested (an untrained network passes)".
- Learned shortcut: "the pool is read in the habit" → "pool and items must match; reading either from another population costs the full loss".
- Evaluation, population column: "small (list 7%)" → "small: at most about a third by a crowding control".

## What I ran
- From the saved JSON: all 16 cells with three Shapley splits and the natural 2×2; crowding controls; orientation strata; the `both2` turn choices; rules, distance and forecast checks with paired and family bootstraps; Brier.
- With the saved networks, same random streams (saved values reproduced to 0.00):
  - the natural 2×2 with best of 48 turns, 48 and 192 random rank rotations, and 48 scrambles, plus turns in the pool's ranks and turns of the cube in the cross cells (both groups, 6 seeds);
  - decoding with an untrained network, the top 1 to 4 directions, and added noise;
  - clipping;
  - 32 known pairs without a network;
  - the rules with the top 4 directions and with per-surface centring (3 seeds);
  - `orient_model` with a reader that combines both pools.
- Each run took under 10 minutes.

## What I could not check
- **A valid positive control for the unlabelled pair method.** My control imposed a rank turn that preserves the population, which no unlabelled method can detect, so it says nothing.
- **Whether the population interaction comes from extrapolation or from the habit.** That needs training.
- **Rules on trained kinds with restricted directions, and seeds 3 to 5 of that rerun.**
- **Whether the timestamp receipts verify against a CA bundle.** I checked only that the digest in both receipts equals the plan's SHA-256 (a5d85634…, 19:41:36 GMT) and that the code hashes match the plan's table.
- **Working tree.** `HANDOFF.md` became modified (mtime 15:40) during this review; I did not touch it.
- **Scratch.** Scripts and outputs are in /var/folders/_p/fbqbbk0x7sbf8l4wjwzrz4d80000gn/T/tmp.OhPtW98Oba (ori.py, ori2.py, known.py, rules2.py, joint.py, crowd*.py, fc.py, jsonchecks.py, with their .json and .txt outputs).
