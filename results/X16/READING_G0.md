# X16, gate 0: why X14's advantage shrinks (reading, 2026-12-20; [independently reviewed](../../research/reviews/REVIEW_X16_G0.md), corrected the same day)
**Corrections after review are marked; withdrawn sentences are struck through.** My own check of the main correction: [natural cells](natural_cells.txt).
**Exploratory: saved networks, spent families, nothing trained.** [Plan and forecasts](../../research/preregistrations/X16_G0.md) were timestamped before any score was read; raw data were committed before scoring. [Scores](score_g0.txt). Added *after* reading them: [orientation from true attributes](orient_model_300.txt), [methods that see both pools](both_summary.txt), [forecast checks](supp_g0.txt).
± is over six seeds. X12 and X14 are unchanged.

**Controls pass.** Unchanged cells 78.9 and 65.6 (X14: 78.6 and 65.5), changed 66.8 (66.6), shuffled partners 50.0.
**My forecasts were poor:** mean Brier .233, where always saying one half gives .250. (Reviewer: A7 was scored on trained kinds; under the plan's default of unfamiliar families it is false, and the mean is .249. B4 holds on the practised population only. D4 is a tie; A3 is marginal.)

## 1. Changed population: ~~the network loses track of which attribute is which~~ the network's reading is misaligned as a whole (corrected)
`true` falls from 78.9 to 66.8 on unfamiliar families (−12.1 ± 2.0) and from 91.0 to 74.9 on trained kinds (−16.2 ± 1.0).
- ~~**The loss follows the unlabelled pool a surface is read with, not the items asked.** Pool (statistics and context) 84%, items 9%, list 7%, for both groups of families.~~
- **Corrected: any departure from the practised pool and items costs about the full loss, and the costs do not add.** Reading practised items with a changed pool costs 18.0; asking changed items with the practised pool costs 12.3; changing both costs 12.1 (interaction 18.2 ± 1.7; checked again). So the shares are not identified. The Shapley shares (pool 84%, items 9%, list 7%) average over a large interaction, and over cells where partner and distractors come from different populations. A rough crowding model puts the list at a third or less.
- **The items are still there.** With 256 known items per surface, partners are found from the description at 99.8 of 100 on the changed population, as on the practised one (99.7) and from raw readings (99.8). **Corrected: this test could not have failed.** An untrained network decodes as well (99.75 / 99.73), and 256 labels in the true orientation bypass the very turn blamed. It shows only that the description is a smooth one-to-one function of the readings.
- ~~**Much of it is a wrong turn.**~~ **Much of it is a global misalignment (corrected).** The best of the 48 turns, chosen on *other* items, cuts the loss from 11.9 to 4.5 on unfamiliar families (62%) and from 16.1 to 8.3 on trained kinds (48%, just under the bar of one half). **But 48 random rank rotations do about as well** (70%; reviewer), so the test does not show that attributes are exchanged. Net of what the same choice gives `none`, the turn's extra repair is about 44% and 39%, under half. A turn read in the pool's ranks repairs about half of the pool-only loss, but little of the items-only loss. ~~For Gromov-Wasserstein the whole population loss disappears (+9.8 → −3.1).~~ Gromov-Wasserstein gains +13.2 from the best turn on the practised population too: it is misoriented everywhere.
- Pool and turn are not rivals: the pool is what the turn is read from.
- ~~*Not supported:* "it never met such items".~~ **Open, possibly a main part (corrected):** changed items read with the practised pool lose the full 12 points, and no turn repairs that. The rare-item gradient (69.2 against 64.8) appears in `none` too, so it reflects list geometry. ~~*Small:*~~ *Mixed (corrected):* a bigger pool. 1,024 instead of 64 readings add 3.4 on the changed population, but 3.5 on the practised one too. On trained kinds they add 7.2, which passes the plan's bar of 5 for "information gone" (difference from the practised population +3.3 ± .8). The network never saw contexts above 64.

**Was the turn there to be found? (after the fact)** A calculation with the *true* attributes and 64 readings, moderate bends (.2): a reader with the practised habit reaches 78, one who knows the new population 88, against 99.8 on the practised population. So ~~about half~~ between about half and two thirds (corrected: 46 to 70% depending on bends and pool size) of the loss in that idealised setting is habit, and the rest is that the readings do not settle the turn, whoever reads them. A reader combining both pools does no better than the informed one. With 1,024 readings the informed reader reaches 97. This model gives the right average for the network on 60 other populations (67 against 69) but **does not say which of them are hard** (on those not pulled toward the practised one, correlations .17 and .51; simple coverage does better, .59 and .71). So it is a bound and a rough picture, not a confirmed mechanism.
**Can it be found without labels by looking at both pools? Not by the two methods tried.** The fairer one changes the level by −1.4 ± 1.0 (changed population). The first one lost 8 to 10 points before it began, so it says little. **Both lose on the practised population, where no turn is needed, so neither bounds what unlabelled methods can do (corrected).** With **32 known pairs** to choose the turn: **+6.9 ± 1.9** (66.3 → 73.1), and +1.6 on the practised population. ~~What is missing is a little information, not much.~~ **Corrected: this arm never kept "no turn" (0 of 792), prefers the shrunk fitted maps, and found a known imposed turn only 13% of the time. It does not identify turns. The same 32 pairs give 95 by plain regression between raw readings. How much information is missing is not measured.**

## 2. Unfamiliar rules: kept on the same surface, lost on the way to the other
Unfamiliar families, practised population; share of what the true attributes give above chance.
|rules|same surface, 1,024 answers|other surface, 64 → 1,024 answers|`true` − `none` on the other surface, 64 / 1,024 answers|
|---|---|---|---|
|practised|.95|.27 → .18|+8.1 / +6.8|
|near|.95|.26 → .18|+7.7 / +7.0|
|far (below 80% agreement)|**.98**|.27 → **.09**|+2.6 / **−0.2**|
|by distance to a point|.94|.32 → .19|+10.4 / +6.9|
|*different question:* is one item in the middle band?|1.02|.23 → .08|+0.5 / **−3.2 ± 0.7**|
- **Negative transfer:** for the different question, practice with pairs is *worse* than none: −3.2 ± 0.7 on the practised population, −5.6 ± 1.6 on changed ones. **Qualified after review:** it grows with the number of answers, is absent for trained kinds, and with `true` kept to its 4 shared directions it disappears on the practised population (+1.7 ± 2.1) and shrinks on changed ones (−2.4 ± 3.0; exploratory, 3 seeds). The learner's use of surface-specific directions is the likely cause.
- ~~**Nothing is dropped from the description**~~ **Little is dropped (corrected):** on the same surface `true` reaches .94 to .98 of the true attributes with 1,024 answers, 1 to 1.3 points below raw readings. The weak point is the correspondence between surfaces.
- **More answers on one surface make the other one worse**, for practised rules too. The likely reason is that the learner of the rule picks up directions that only this surface has; section 3 fits that. Not tested.
- "By distance to a point" is less new than intended: its median agreement with the closest practised rule is 91%.
- Closeness to practised rules goes with the gain: rank correlation .40 over 180 rules.
- On changed populations no set keeps a gain with an interval above zero, except distance to a point at 64 answers (+2.3 ± 2.2).

## 3. The distance: only a few directions are shared
`true`'s lead is 13.4 in plain distance. ~~Full whitening removes it (−6.5 to +6.0), **also when fitted once and for all on trained kinds**.~~ **Corrected:** full whitening removes it when fitted per surface or on both pools (+0.7, +1.6) and halves it when fitted once on trained kinds (+6.0 ± 1.5). Whitening on only the top 4 directions keeps it (+18.4 fixed, +16.4 per surface). On trained kinds the first six directions agree between surfaces (.92 to .37), the seventh .12, the rest about 0. Full whitening gives the directions without agreement the same vote.
**This does not make `true` better:** its level is 76.7 with four directions and 78.8 in plain distance. The lead grows because `none` falls (65.4 → 58.3). So X14's "the lead depends on the distance" stands, with a cause: an advantage in a low-dimensional shared part, not in the whole description.

## 4. Can success be predicted before trying?
Fitted on 30 populations and 12 families, tested on 30 other populations and 12 other families.
- **Single pairs of surfaces, from unlabelled pools alone: not shown.** R² .17 [−.08, .38], nearest neighbours .16 (a tie, though my forecast "beats them" scores as true). With properties of the population: .23 [.10, .37].
- **Averages per population: ~~yes over the full range~~ only from properties known to the experimenter, and not clearly above nearest neighbours (corrected; paired intervals include 0). From unlabelled pools, not useful by the fixed rule (.80 against .84).** R² .80 [.60, .91] for the level, .78 [.58, .89] for the gain, from five properties of the population; nearest neighbours .75 and .74. **Almost all of it is one thing: how well the practised population covers the new one** (coverage alone: .81 and .71).
- **Half of these populations had been pulled toward the practised one, and that carries the result.** On the 15 that were not, the gain cannot be forecast (.10 [−.97, .36]), and the level only with an interval that includes zero (.69 [−.14, .89]).
- The best "unlabelled" predictor, the network's own stability under another context, is nearly a measurement of the outcome, not a structural property of the problem.
- Choosing between the network and Gromov-Wasserstein by forecast gains nothing (68.9 and 68.9; perfect choice 71.5).

## What the fixed rules now say
1. Pool plus items carry 93% of the loss (at least about two thirds under every split the reviewer tried), and items decode at 99.7 and 99.8 from the description (an untrained network gives the same, so this leg could not fail): **training on changed populations is released** (confirmed by review). Expected payoff by the reading's own model: about 6 to 8 of the 12 points.
2. Orientation carries at least half for unfamiliar families (62%) but not quite for trained kinds (48%): the mathematics of near-symmetry and a test of two-surface readers were due. Both were done above, after the fact.
3. Far rules are lost between surfaces, not in the description: **the correspondence is the weak point.**
4. Forecast of success: ~~useful per population by the fixed rule~~ useful per population only from the experimenter's knowledge of the population, and not clearly above nearest neighbours; from unlabelled pools, not useful; not useful per pair (corrected).

## By kind of cause (charter 5a)
|cause|population|unfamiliar rules|distance|
|---|---|---|---|
|information unavailable|items: not tested (an untrained network passes the test). The turn: partly, at 64 readings (idealised calculation)|little, on the same surface|no|
|learned shortcut, or never met such items|**likely the main part**: pool and items must match the practised population; reading either from another population costs the full loss. Training decides how much is practice; it cannot separate habit from unfamiliar items|likely: what is shared is what practice asked for|–|
|architecture|open|open|open|
|optimisation, compute|open (one length of training)|open|open|
|evaluation|small: at most about a third by a crowding control|the rule learner uses surface-specific directions (exploratory check)|**yes, the main part**|

**Limits.** Spent families; six changed populations crossed with seeds, not six per seed; 48 turns only; every changed population has independent attributes; one architecture and size.
