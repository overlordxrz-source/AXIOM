# I-3, first exploratory check: weigh the interpretations, or commit to one? (forecasts written before the code was run)
2026-12-20. Spent material (X14's families, X16's changed populations, saved X14 `true` networks). Kept apart from X16: nothing here changes or feeds any X16 registration.

**Setting.** X16 gate 0 found that on a changed population the network often reads the attributes in the wrong orientation. Each of the 48 turns is an *interpretation* of a surface. In the network's description space each turn is a fitted map, so "no turn" is exactly the network ([both2.py](../../experiments/x16/both2.py)). The action is the partner chosen for each item.

**Arms** (unfamiliar families, practised and changed populations, 6 seeds, 66 pairs)
- `net`: commit to no turn. `commit`: commit to the turn whose pools agree best (X16: −1.4 on changed populations).
- `weighted`: keep all 48, weights from a prior on "no turn" and the pools' agreement. Distances are averaged under the weights. Two numbers, the prior and a temperature, are fixed on **trained kinds and ten other fresh populations**, never on test items.
- **Asking for labels.** A labelled pair is an item whose partner is shown. Weights are updated by how well each turn predicts it (one more number, fixed the same way). `select k`: ask about the item whose partner the weighted turns disagree on most. `random k`: random items. k = 4, 8, 16, then commit to the heaviest turn. `label32`: all 32.
- **Decision relevance.** For how many items do the two heaviest turns choose the same partner?
- **Calibration.** Before labels, how much weight goes to the turn that is in fact best on the scored items?

## Forecasts
|id|statement (changed population unless stated)|p|
|---|---|---|
|Q1|`weighted` − `net` at least +1|.25|
|Q2|`weighted` − `commit` at least +1|.60|
|Q3|`weighted` is no worse than `net` by more than 0.5 on the practised population|.80|
|Q4|`select 8` − `random 8` at least +1|.45|
|Q5|`select 4` − `net` at least +3|.45|
|Q6|`random 16` reaches at least 80% of `label32`'s gain over `net`|.60|
|Q7|before labels, the truly best turn gets on average more than twice its prior weight|.30|

**What would count against I-3 here.** If `weighted` is not above `commit` and `net`, *and* selective asking is not above random asking, this testbed gives the idea no support. The pools carry no usable information about the turn (X16 already suggests this), so only labels can settle it. That would be a fact about this testbed, not about the idea.
**What would not count for it.** A gain of `weighted` over `commit` alone: averaging beats committing by theorem when the weights are calibrated. The question is whether a learned system can get such weights here.
