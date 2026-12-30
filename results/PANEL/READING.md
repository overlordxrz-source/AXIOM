# Where should we look for evidence that one ranking fails?

[Registration](../../research/preregistrations/PANEL.md) · [Proof](../../research/foundations/H1/PANEL.md) · [Independent agent review](../../research/reviews/REVIEW_PANEL.md) · [Exact counts](summary.log)

Some tables admit a single order of the columns, even though each row has a different scale. If one row puts March clearly above April and another clearly reverses them, this idea fails. A longer loop of comparisons also suffices. **Seeing no loop in a sample leaves the question open.** The calculations concern consistency of the recorded values within chosen tolerances. They carry no implication about causes or future observations.

The 36-cell square found a contradiction in 1,183 of 4,000 trials. Scattered reads found 25 and whole rows found 1,010. Concentrated reads let the same cells do many jobs. A 6 by 6 block simultaneously checks 225 different rectangles. The optimality proof concerns the hardest placement of a four-cell contradiction. Real tables have unevenly distributed contradictions and their best design can differ.

## Primary results

Hits out of 1,000 at 36 cells per trial. Each trial permutes the same fixed table. Final columns count opposite comparisons in all row and column pairs, and full-table incompatibility from transitive closure. The evaluator alone uses the full table for these two counts.

| Table | Rows | Columns | Scattered | Two rows at a time | Square | Random pairs | Targeted pairs | Reversals | Incompatible |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| El Niño | 435 | 0 | 1 | 363 | 369 | 144 | 264 | 827 | Yes |
| CO₂ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No |
| Fertility | 440 | 0 | 0 | 447 | 484 | 329 | 339 | 24,597 | Yes |
| Investment | 135 | 309 | 24 | 150 | 330 | 196 | 279 | 46 | Yes |

For example, the CO₂ data admit a common ordering at each tested tolerance. The zeros are correct there. For the first three tables 36 column-major reads stay within one column, making rejection impossible by design. Keep all four tables in the registered equal-weight average. Among the three incompatible tables the square detects 1,183/3,000. These repeated permutations are not 3,000 separate scientific datasets.

| Policy | Hits / 4,000 | Before read 36 | Mean cells spent | Local μs per trial, approx. |
|---|---:|---:|---:|---:|
| Rows | 1,010 | 965 | 33.19 | 60 |
| Columns | 309 | 298 | 35.14 | 19 |
| Scattered | 25 | 23 | 35.95 | 31 |
| Two rows at a time | 960 | 917 | 32.46 | 55 |
| Square | 1,183 | 1,128 | 31.77 | 33 |
| Random pairs | 669 | 642 | 33.41 | 36 |
| Targeted pairs | 882 | 851 | 32.45 | 54 |

A trial stops at its first detected cycle. A miss costs the entire cap. Fewer cells need not mean less computation. The local timing includes scheduling, in-memory reads, cycle tests and extra validation for five seeds per configuration. It excludes preparing the data and choosing the hypothesis.

**Forecasts.** The proof under the reversal promise held (#652, 90%). At the primary cap the square gained 36.8, 0, 48.4 and 30.6 percentage points over scatter and exceeded both full-line means (#653, 62%, yes). It lost to whole rows on El Niño. Targeting missed its five-point improvement goal (#654, 38%, no). It scored 22.05% versus 29.575% for the square, a deficit of 7.525 points. It beat the random-pair control at 16.725%. This comparison includes differences in tie breaking. These counts do not identify the cause of the loss.

**Sensitivity.** The [full matrix](summary.log) lists hits in the same seven-policy order for caps 16, 36 and 64 at each gap. Scale 2 is primary, 1 halves the gap and 4 doubles it. At twice the gap even the entire investment table is compatible. At the primary gap and 64 reads investment favors columns (667) over the square (627), and El Niño favors rows (746) over the square (693). No universal empirical winner follows.

## When adapting helps

A [separately registered](../../research/preregistrations/PANEL_TURN.md) follow-up closes the small case. The [conditional policy](../../research/foundations/H1/PANEL_TURN.md) gives exactly 1/6 worst-case detection on a 3 by 3 table with six reads, compared with 1/9 for the best randomized fixed design. It checks whether the emerging comparisons can still close a three-way loop. If that path breaks, it spends the remaining reads looking for two rows that disagree. The [complete enumeration](turn.log) and proof passed (#655, 65%). A [subsequent proof](../../research/foundations/H1/PANEL_OFFSETS.md) extends the upper bound to exact readings with arbitrarily large row offsets (#656, 94%). These are different policies and questions from the empirical targeting trial. No automatic transfer to larger tables is established.

## Sources and replay

Four local [statsmodels data files](https://www.statsmodels.org/stable/datasets/index.html), version 0.14.6. SHA-256 values appear next to table dimensions in [trials.log](trials.log). The installed data were used directly. No additional downloads. The research choices of row, column, transformation and gap are inputs.

- El Niño sea temperature, 61 years by 12 months. A difference strictly over 1 °C forces a direction.
- Atmospheric CO₂, 42 years by 12 months. Average available weekly entries within each month, require all months represented. Gap over 2 ppm.
- World Bank fertility, 193 complete series including aggregates, 11 dates at five-year intervals from 1960 through 2010. Gap over 0.5 births per woman.
- Grunfeld, 11 firms by 20 years. Gross investment on a log base two scale. A ratio strictly above 2 forces a direction. The half and double gaps use ratios above √2 and 4 respectively.

Decimal strings and means are converted to exact scaled integers. A forced gap equals twice the permitted per-cell error. Ties at that boundary impose nothing. Seeds 0–999 reuse corresponding row and column permutations across policies. No values are available for selecting a cell until the read is charged. The targeted and random pair rules start with two rows on the same t columns. One prefers the currently least supported already forced pairs among remaining options, falling back to permutation order if none exists. The other chooses uniformly. See [policy](../../experiments/PANEL/audit.py).

From the repository root, send reruns to fresh scratch logs. [Commands and expected outputs](REVIEW_PACKET.md). In trial lines the fields after the tag are table, scale, cap, method, seeds, hits, hits strictly before cap, total reads, seconds. The summary gives means per trial. [Controls](controls.log) include compatible tables and planted failures. [Exhaustion](rectangles.log) compares all small cell masks to the optimization by nested rows.

This follows [LINKFORM](../LINKFORM/READING.md) on detecting when a proposed relation breaks. Its additive prediction rival remains unchanged. This work supplies a way to challenge one particular proposed relation. Discovering that relation from unrelated sources, deciding which one to try, and predicting missing values remain separate problems.
