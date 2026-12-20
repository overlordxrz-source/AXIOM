# X12: practice with correspondences helps a network find new ones by itself (registered; 6 seeds; conclusion 1 SUPPORTED; not yet independently reviewed)

**In one paragraph.** Networks practised on the same items shown on two different surfaces, with correct pairs. On 12 blind families, with no pairs and no examples, they answered **67.7%** of questions correctly. The same training without the pairs gave **56.9%**: a gain of **+10.8 points (95% interval +8.8 to +12.9)**, in 6 of 6 seeds and 12 of 12 families. Wrong pairs, and matching on a single surface, gave nothing over an untrained network.
**It ties with the best conventional method and does not beat it** (+0.7, −0.5 to +1.8). With 1 to 4 examples the conventional method is better. On X10's measure, learning a rule from 16 answers, the practice gave nothing.

[Protocol](../../research/preregistrations/X12.md), stamped 04:00:53 GMT · [all scores](score.txt) · [events during the runs](DEVIATIONS.md). Raw data committed before scoring (4ab3ec3).

## Scored measure: blind families, no examples
|system|accuracy (chance 50)|matching percentile (chance 50)|
|---|---|---|
|`met`, practised on the blind families too (control)|71.3|80.3|
|`told_direct`, given the hidden attributes in training|68.7|75.0|
|**`true`, correct pairs**|**67.7**|**76.0**|
|best conventional (Gromov-Wasserstein, chosen on the blind families)|67.1|76.1|
|`told`, the same, read through its description|65.0|70.3|
|`none`, no pairs|56.9|62.8|
|`same`, matching on one surface|56.3|61.4|
|`shuf`, wrong pairs|56.1|61.8|
|untrained|55.8|61.2|

|`true` minus|accuracy|matching|
|---|---|---|
|`none`|+10.8 [+8.8, +12.9]|+13.2 [+10.8, +15.6]|
|`none`, over seeds and families|[+8.0, +13.4]|not computed|
|`shuf`|+11.6 [+8.7, +14.6]|+14.2 [+11.4, +17.0]|
|`same`|+11.5 [+8.8, +14.2]|+14.6 [+12.9, +16.3]|
|untrained|+11.9 [+9.8, +14.1]|+14.8 [+14.0, +15.7]|
|best conventional|+0.7 [−0.5, +1.8]|−0.1 [−1.7, +1.6]|
|`met`|−3.5 [−4.6, −2.4]|−4.3 [−5.1, −3.5]|

- **Conclusion 1, practice with correspondences helps to find new ones: SUPPORTED.** The positive control works (`met` − `none` +14.4). The leak check passes, and the deliberate leak is noticed (z = 7.4).
- **Conclusion 2, practical value: NOT SHOWN.** Choosing the conventional method on trained kinds, as a user would, picks ICA, and `true` beats that by +3.0 [+0.5, +5.6]. That is a secondary comparison.

## What else it shows
- **Most of the way to having met the families.** `true` reaches 75% of the gain that `met` has over `none` (10.8 of 14.4).
- **Far from what is possible.** Knowing the surface up to its symmetry gives 94.6%.
- **Uneven.** From +1.9 (`vernier_dials`, where every system is near chance) to +15.5 (`flow_network`).
- **A few examples:** `true` keeps its lead over `none` at 1 and 2 examples (+11) and at 4 (+3.5), is slightly **worse** at 8 (−1.2, 0 of 6 seeds above 0), and level from 16. The conventional fitter is ahead of `true` at 1, 2 and 4 examples (by 3.6, 4.8 and 4.5).
- **No help for learning rules from answers.** With 16 answers, the description beside raw readings is 2.4 points **below** the best conventional arm, the same as `none`. `shuf` is better than `true` there by 2.3. So the practice improved finding correspondences, not X10's task.

## Limits that matter most
1. **`true` is partly taught the attributes.** A quarter of its pairs include a fixed reference surface, a linear image of the attributes, and the networks are read through it at test. `true` does about as well as `told_direct` (−1.0, −2.4 to +0.5). So the result may be read as "pairs with a known frame work about as well as being told", and not yet as correspondences between unknown surfaces alone. A run without the reference pairs would decide this.
2. The known population and the rule are given. This is translation into a known frame, not discovery of the frame.
3. One small network, 16 training kinds shared by all seeds, three attributes, no noise. The families were written by a model, as were the training kinds.
4. `gw` has z = 2.48 in the leak check, below the registered alarm (3.09).

## Forecasts
|id|statement|p|outcome|
|---|---|---|---|
|R1|conclusion 1 SUPPORTED|.58|**yes**|
|R1b|GAIN, NOT THE FULL CLAIM|.15|no|
|R1c|UNDECIDED|.12|no|
|R1d|NO CLAIM|.07|no|
|R2|NO USEFUL GAIN|.04|no|
|R3|UNINFORMATIVE|.04|no|
|R4|conclusion 2 REJECTED|.75|**no (missed)**: level, not worse|
|R5|`true` beats `shuf`|.93|yes|
|R6|`true` beats `none` at 4 examples|.35|**yes (missed)**|
|R7|conventional at least as good at 16 examples|.50|no (+0.3 for `true`)|
|R8|leak check passes|.93|yes|
|R9|`true` beats `same`|.82|yes|
|R10|`true` beats `told` on average|.45|yes; but not `told_direct`|

Brier score 0.139 over 13 rows.
