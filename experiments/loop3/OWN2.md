# Loop 3: corrected replay with own proofs (rule and forecast written 23 December before running; last replay on numbers)
**Why again.** The first replay ([own.py](own.py)) had three faults, found by an outside check. (1) A leak: for the 1,038 problems the engine closes with no facts, it stored the *human* proof's facts as "own" memory. (2) Own memory was starved: it learned from the 4,205 scored problems only, the human arms from every earlier theorem. (3) No zero point: at equal shares any further order takes places in the bundle, also a worthless one.
**Now.** Own memory stores a theorem's facts only if the engine closes it with exactly those facts *and* they all stood in the bundle. Strict version: nothing is stored for problems that also close with no facts. All other number theorems with at least one needed fact are tried too and feed the own memories, unscored. A dummy: L whose remembered lists are exchanged at random among the remembered problems. Scores also without the free closures.
**Rule.** *Own links help* if at bundle 64 S+C+L(own) beats both S+C(own) and S+C+dummy(own), intervals (files resampled) above 0. Beating only the dummy: "links carry information, not enough to pay for their places". All three bundle sizes are shown.
**Forecast.** Own use counts beat resemblance at 64, free closures left out: .75. Own links beat the dummy at 64: .55. Own links help by the rule: .2. Human links help by the same rule: .6. Strict and main version agree on all signs: .7.

## Reading, 23 December (a replay with counted facts, no proof search; not yet independently reviewed)
Numbers, bundle 64, free closures left out. Outputs: [64](../../results/LOOP3/own2_64_main.txt), [64 strict](../../results/LOOP3/own2_64_strict.txt), [32](../../results/LOOP3/own2_32_main.txt), [16](../../results/LOOP3/own2_16_main.txt). (The first, faulty replay: `own_16/32/64.txt`, not to be cited.)
|memory|closed|first, second, last third|
|---|---|---|
|none: resemblance alone|400|127, 119, 154|
|own proofs: use counts|471|159, 186, 126|
|own proofs: use counts and links|517|183, 177, 157|
|own proofs: use counts and a dummy|390|145, 164, 81|
|human proofs: use counts|603|197, 193, 213|
|human proofs: use counts and links|653|212, 205, 236|

|comparison|64|64 strict|32|16|
|---|---|---|---|---|
|own links over own counts|+46 [−7, 100]|+8 [−39, 50]|−10 [−45, 19]|−14 [−36, 5]|
|own links over the dummy|**+127 [55, 216]**|+95 [44, 162]|+50 [28, 76]|+33 [14, 56]|
|human links over human counts|**+50 [22, 84]**|same|+36 [5, 80]|+31 [−8, 82]|
|own counts over resemblance|+71 [−13, 209]|+77 [−11, 217]|+64 [−22, 178]|+92 [11, 200]|

**By the rule:** human links *help*. Own links *carry information, not enough to pay for their places*. Not "links add nothing", as the faulty version said.
**Not progressive:** own experience (counts and links) is ahead of resemblance by 56 and 58 problems in the first two thirds and by 3 in the last. With human memory the lead stays: 85, 86, 82. *After the fact, a guess to test:* a learner that remembers only what it could already reach narrows its own memory; the teacher's proofs do not. If true, a loop needs a reason to spend effort where it does *not* yet succeed.
**Forecasts:** own counts beat resemblance (.75): the sign yes, the interval contains 0, so not shown. Own links beat the dummy (.55): hit. Own links help by the rule (.2): no. Human links help (.6): hit. Strict and main agree on all signs (.7): hit at 64, the only size run strictly.
**Limits:** one bundle per problem, equal shares, one engine, one field. "Closed" is the tactic's own word with exactly the needed facts; among 64 facts it manages 78% of those. The human arms remember every earlier theorem of every field, the own arms number theorems only.
