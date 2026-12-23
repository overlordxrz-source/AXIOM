# Loop 3: corrected replay with own proofs (rule and forecast written 23 December before running; last replay on numbers)
> **What this measures (added 23 December, [ROOM](ROOM.md)):** whether the facts of the *known* proof are found, not whether the problem is solved. The real engine often solves it with other facts: in maps with 64 facts chosen by resemblance it closes 46%, where the count says 7%. Do not read the figures below as "problems solved".
**Corrected after independent review, 23 December ([review](../../research/reviews/REVIEW_HELP_OR_HURT.md)).** Withdrawn: "own links do not pay for their places". It rested on counting a fact twice when two orders propose it. The question is open. "Strict" was not strict.

**Why again.** The first replay ([own.py](own.py)) had three faults, found by an outside check. (1) A leak: for the 1,038 problems the engine closes with no facts, it stored the *human* proof's facts as "own" memory. (2) Own memory was starved: it learned from the 4,205 scored problems only, the human arms from every earlier theorem. (3) No zero point: at equal shares any further order takes places in the bundle, also a worthless one.
**Now.** Own memory stores a theorem's facts only if the engine closes it with exactly those facts *and* they all stood in the bundle. Strict version: nothing is stored for *scored* problems that also close with no facts. *(Fault found in review: the further theorems were never tried without facts; 1,758 of them close with none and were stored.)* All other number theorems with at least one needed fact are tried too and feed the own memories, unscored. A dummy: L whose remembered lists are exchanged at random among the remembered problems. Scores also without the free closures.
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

**By the rule:** human links *help*. Own links *carry information*. Whether they pay for their places is open: not if a fact proposed by two orders takes two places (+46 [−7, 100]), narrowly yes if the bundle holds 64 different facts (+66 [12, 122]), not shown with a memory that is really strict (−3 [−31, 19]). *Own check with separate code ([64](../../results/LOOP3/own3_check_64_main.txt), [32](../../results/LOOP3/own3_check_32_main.txt)): +63 [13, 117] at 64 different facts, but at 32 only +28 [−15, 71] where the reviewer has +71 [27, 122]. The whole difference is the way of taking turns: mine lets each order add one *new* fact per turn; if a repeated fact uses up the turn, my code gives +71 [28, 122] too ([32](../../results/LOOP3/own3_turn_32_main.txt)). At [16](../../results/LOOP3/own3_check_16_main.txt) mine gives +24 [3, 47]. So own links were ahead of own counts, and clearly ahead of the dummy, at all three sizes, but how clearly depends on a detail nobody would have thought worth fixing. A clean repeat on fresh fields with all rules fixed first: [OWN4](OWN4.md).*
**Not progressive:** own experience (counts and links) is ahead of resemblance by 56 and 58 problems in the first two thirds and by 3 in the last. With human memory the lead stays at 64 (85, 86, 82) but not at 32 (86, 77, 44) or 16 (79, 82, 10). The last third is mostly BitVec, UInt and SInt, so time and field cannot be separated. Tested in review: if the learner may also remember closable proofs that were *not* in reach, the lead in the last third returns (+97 at 64, +51 at 32, +19 at 16). So a loop does need a reason to spend effort where it does *not* yet succeed. But a random choice of as many closable human proofs does no better than its own: it seems to be how much is remembered, not a narrower choice.
**Forecasts:** own counts beat resemblance (.75): the sign yes, the interval contains 0, so not shown. Own links beat the dummy (.55): hit. Own links help by the rule (.2): no. Human links help (.6): hit. Strict and main agree on all signs (.7): missed once strict is strict (own links over own counts −29 [−73, 6] against +46).
**Limits:** one bundle per problem, equal shares, one engine, one field. "Closed" is a proof the kernel accepts, but in 41% of the counted problems every proof found also uses facts of the store that were not handed over (the solver's own lemmas included), in 1.4% the theorem itself; what is remembered is the human list of facts, not the facts the engine used; among 64 facts it manages 78% of those. The human arms remember every earlier theorem of every field, the own arms number theorems only.
