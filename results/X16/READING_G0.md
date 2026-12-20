# X16, gate 0: why X14's advantage shrinks (reading, 2026-12-20; before independent review)
**Exploratory: saved networks, spent families, nothing trained.** [Plan and forecasts](../../research/preregistrations/X16_G0.md) were timestamped before any score was read; raw data were committed before scoring. [Scores](score_g0.txt). Added *after* reading them: [orientation from true attributes](orient_model_300.txt), [methods that see both pools](both_summary.txt), [forecast checks](supp_g0.txt).
± is over six seeds. X12 and X14 are unchanged.

**Controls pass.** Unchanged cells 78.9 and 65.6 (X14: 78.6 and 65.5), changed 66.8 (66.6), shuffled partners 50.0.
**My forecasts were poor:** mean Brier .233, where always saying one half gives .250.

## 1. Changed population: the network loses track of which attribute is which
`true` falls from 78.9 to 66.8 on unfamiliar families (−12.1 ± 2.0) and from 91.0 to 74.9 on trained kinds (−16.2 ± 1.0).
- **The loss follows the unlabelled pool a surface is read with, not the items asked.** Pool (statistics and context) 84%, items 9%, list 7%, for both groups of families.
- **The items are still there.** With 256 known items per surface, partners are found from the description at 99.8 of 100 on the changed population, as on the practised one (99.7) and from raw readings (99.8).
- **Much of it is a wrong turn.** The best of the 48 turns, chosen on *other* items, cuts the loss from 11.9 to 4.5 on unfamiliar families (62%) and from 16.1 to 8.3 on trained kinds (48%, just under the bar of one half). For Gromov-Wasserstein the whole population loss disappears (+9.8 → −3.1).
- Pool and turn are not rivals: the pool is what the turn is read from.
- *Not supported:* "it never met such items". Items that are rare in the practised population do slightly *better* (69.2 against 64.8). *Small:* a bigger pool. 1,024 instead of 64 readings add 3.4 on the changed population, but 3.5 on the practised one too. On trained kinds they add 7.2 against 3.9.

**Was the turn there to be found? (after the fact)** A calculation with the *true* attributes and 64 readings, moderate bends (.2): a reader with the practised habit reaches 78, one who knows the new population 88, against 99.8 on the practised population. So about half of the loss in that idealised setting is habit, and half is that 64 readings do not settle the turn, whoever reads them. With 1,024 readings the informed reader reaches 97. This model gives the right average for the network on 60 other populations (67 against 69) but **does not say which of them are hard** (on those not pulled toward the practised one, correlations .17 and .51; simple coverage does better, .59 and .71). So it is a bound and a rough picture, not a confirmed mechanism.
**Can it be found without labels by looking at both pools? Not by the two methods tried.** The fairer one changes the level by −1.4 ± 1.0 (changed population). The first one lost 8 to 10 points before it began, so it says little. With **32 known pairs** to choose the turn: **+6.9 ± 1.9** (66.3 → 73.1), and +1.6 on the practised population. What is missing is a little information, not much.

## 2. Unfamiliar rules: kept on the same surface, lost on the way to the other
Unfamiliar families, practised population; share of what the true attributes give above chance.
|rules|same surface, 1,024 answers|other surface, 64 → 1,024 answers|`true` − `none` on the other surface, 64 / 1,024 answers|
|---|---|---|---|
|practised|.95|.27 → .18|+8.1 / +6.8|
|near|.95|.26 → .18|+7.7 / +7.0|
|far (below 80% agreement)|**.98**|.27 → **.09**|+2.6 / **−0.2**|
|by distance to a point|.94|.32 → .19|+10.4 / +6.9|
|*different question:* is one item in the middle band?|1.02|.23 → .08|+0.5 / **−3.2 ± 0.7**|
- **Negative transfer:** for the different question, practice with pairs is *worse* than none: −3.2 ± 0.7 on the practised population, −5.6 ± 1.6 on changed ones.
- **Nothing is dropped from the description** (at least .94 on the same surface). The weak point is the correspondence between surfaces.
- **More answers on one surface make the other one worse**, for practised rules too. The likely reason is that the learner of the rule picks up directions that only this surface has; section 3 fits that. Not tested.
- "By distance to a point" is less new than intended: its median agreement with the closest practised rule is 91%.
- Closeness to practised rules goes with the gain: rank correlation .40 over 180 rules.
- On changed populations no set keeps a gain with an interval above zero, except distance to a point at 64 answers (+2.3 ± 2.2).

## 3. The distance: only a few directions are shared
`true`'s lead is 13.4 in plain distance. Full whitening removes it (−6.5 to +6.0), **also when fitted once and for all on trained kinds**. Whitening on only the top 4 directions keeps it (+18.4 fixed, +16.4 per surface). On trained kinds the first six directions agree between surfaces (.92 to .37), the seventh .12, the rest about 0. Full whitening gives the directions without agreement the same vote.
**This does not make `true` better:** its level is 76.7 with four directions and 78.8 in plain distance. The lead grows because `none` falls (65.4 → 58.3). So X14's "the lead depends on the distance" stands, with a cause: an advantage in a low-dimensional shared part, not in the whole description.

## 4. Can success be predicted before trying?
Fitted on 30 populations and 12 families, tested on 30 other populations and 12 other families.
- **Single pairs of surfaces, from unlabelled pools alone: not shown.** R² .17 [−.08, .38], nearest neighbours .16 (a tie, though my forecast "beats them" scores as true). With properties of the population: .23 [.10, .37].
- **Averages per population: yes over the full range.** R² .80 [.60, .91] for the level, .78 [.58, .89] for the gain, from five properties of the population; nearest neighbours .75 and .74. **Almost all of it is one thing: how well the practised population covers the new one** (coverage alone: .81 and .71).
- **Half of these populations had been pulled toward the practised one, and that carries the result.** On the 15 that were not, the gain cannot be forecast (.10 [−.97, .36]), and the level only with an interval that includes zero (.69 [−.14, .89]).
- The best "unlabelled" predictor, the network's own stability under another context, is nearly a measurement of the outcome, not a structural property of the problem.
- Choosing between the network and Gromov-Wasserstein by forecast gains nothing (68.9 and 68.9; perfect choice 71.5).

## What the fixed rules now say
1. Pool plus items carry 93% of the loss, and items stay decodable (raw 99.8 and 99.8): **training on changed populations is released.**
2. Orientation carries at least half for unfamiliar families (62%) but not quite for trained kinds (48%): the mathematics of near-symmetry and a test of two-surface readers were due. Both were done above, after the fact.
3. Far rules are lost between surfaces, not in the description: **the correspondence is the weak point.**
4. Forecast of success: useful per population by the fixed rule (interval above zero, above nearest neighbours by .04 to .05), with the restriction in section 4; not useful per pair.

## By kind of cause (charter 5a)
|cause|population|unfamiliar rules|distance|
|---|---|---|---|
|information unavailable|items: no. The turn: partly, at 64 readings (idealised calculation)|no, on the same surface|no|
|learned shortcut|**likely a main part**: the pool is read in the habit of the practised population. Training decides|likely: what is shared is what practice asked for|–|
|architecture|open|open|open|
|optimisation, compute|open (one length of training)|open|open|
|evaluation|small (list 7%)|the rule learner may overfit the surface; not tested|**yes, the main part**|

**Limits.** Spent families; six changed populations crossed with seeds, not six per seed; 48 turns only; every changed population has independent attributes; one architecture and size.
