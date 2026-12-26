# Two looks after the result of LAYER1 (26 December, about 17:00; exploratory, not reviewed, decide nothing)
Programs: `experiments/layer/taught.py`, `share.py`. Forecasts #362 to #367 (four came true, two did not). Real states: step 29 fixed (known to be the best step on these texts), every law cut into two halves, situations with a common name stem or entry kept together, eight cuts, 82 laws, figure = 1/place of the first right partner among about 358 situations.

|map|new situations|against untaught|
|---|---|---|
|untaught, tuned|.415||
|taught with other situations of **all** laws, the asked one too|.460|**+.045** (95% +.028 to +.061), p .001|
|taught with other laws only|.425|+.010 (-.004 to +.024), p .07|
|the same with half / a quarter of those laws|.417 / .417|+.002 / +.002|
|taught by lot|.410|-.005|

1. ~~The layer does learn something from the pairs; it helps where the asked law itself was taught.~~ **Withdrawn at 17:05, see the check below.** The step from "other laws only" to "the asked law too" is +.034 (p .001). A lesson that carries over to other laws is not shown. So LAYER1's no is probably not a map that fails to learn at all.
2. **Made-up states:** when 24 of 256 directions carry the law more than the rest, a map told those directions gains .09 to .16; the taught one reaches a tenth to a fifth of that with 137 laws, a quarter to a half with 1,000 or 3,000. More laws alone would help slowly.
3. **A second form of map** (directions weighed by their law share) is no better with 137 laws: 0 to a tenth of the told gain; on the real states +.005 for other laws (p .03, tiny, second form tried after the result), +.028 when the asked law is taught too.

**Reading.** Two simple linear maps, about 137 laws: a useful general lesson is not shown. To find a weak one, many hundreds of laws would be needed, and even then a part only. **This line rests;** no third form on these texts. Not touched by this: maps that are not linear, training inside the model, and links the layer is shown directly.

## The check of point 1 (17:00, `relatives.py`, `pool.py`; forecasts #368 to #371)
|taught with|same halves as above|one law in one field kept together (nothing asked was taught in other words)|
|---|---|---|
|all laws|+.045|+.038|
|all laws **but the asked one**|**+.044**|**+.038**|
|all but the asked one and its close relatives|+.035|+.030|
|other laws only: without its whole part and all their relatives|+.010|+.005|

- **Showing the asked law itself adds nothing** (+.000, 95% -.002 to +.002). So point 1 was wrong: the gain is not "the laws it was shown". Rewording explains little of it.
- **Then why did LAYER1 find next to no gain?** In these looks most *wrong* candidates belong to laws that were taught; in LAYER1 none did. With equally many wrong ones (50) and 104 laws taught, never the asked one or its relatives: **+.004 (-.003 to +.010) against wrong ones of untaught laws**, +.009 (-.000 to +.017) against those of taught laws; difference +.005, p .06.
- **What can be said.** Against candidates of laws nobody taught it, the map shows no gain, here as in LAYER1. The gain in the big pool goes with *knowing the wrong candidates' laws*; a likely reading is that it learns to put those out of the way. That is not shown: pool size and number of laws taught changed together with it.
- Four looks on the same texts, each after seeing the last. Nothing here is a result to build on.
