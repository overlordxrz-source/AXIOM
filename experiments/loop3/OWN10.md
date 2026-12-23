# OWN10: a stream whose thirds are alike
*23 December 2026, ~03:05 GMT, written before the run. Exploratory: known problems, known engine outcomes.*
**Why.** [OWN9](OWN9.md)'s order is not mixed as claimed. Every theorem waited for its facts, so the stream is sorted by *depth* (rank correlation .65 to .95; [figures](../../results/LOOP3/own9_mixed.txt)). Its thirds are not alike and nearness is still in it. OWN9 is reported, but it does not answer the question.
**Change.** What a problem may use stays as in the library: only facts stated before it. Only the order in which the learner *meets* the problems is drawn at random (three draws per field). A proof of a theorem that stands later in the library may be remembered and consulted, but only its facts from before the present problem count. Near copies are taken out of the stream. So each third is a random sample of the same problems, and "latest" is no nearer than "first".
**Resemblance order:** identical in all arms, no tie-break by memory. So `none` cannot depend on the draw and must close the known totals: numbers 638, sequences 1,202, maps 471 (check).
**Arms, bundle 64, a quarter of the places for memory:** none · links · latest (as many as after the first third) · first third · first two thirds · re-dealt · teacher all · teacher latest.
**Read on the last third:** links − latest (**amount alone**, nearness is excluded by the draw); links − first third; links − none. Per third: lead over none as a share of closable problems. **Price:** places used until the needed facts are complete, 64 if never, mean over closable problems.
**Forecasts** (interval above zero, average of three draws): teacher all − latest in all three fields .85 · links − latest: numbers .6, sequences .7, maps .7 · lead over none larger in the last third than in the first, all three fields .65 · price in the last third lower for all than for first third, all three fields .65.
**If links − latest is not above zero in at least two fields:** a larger stock of the same kind of experience does not make discovery easier here, with this memory. Then the live loop is dropped for this memory, not postponed.
**What a yes would not show:** structure. Rival: *coverage*, a larger stock contains a nearer neighbour more often. That would be the known behaviour of nearest-neighbour memory. Checked by one more figure: does the gain vanish when the nearest remembered problem is equally near?

---
# Outcome (exploratory; replay reproduced in review, but see the live check under *Reading*) · [numbers](../../results/LOOP3/own10_numbers.txt) · [sequences](../../results/LOOP3/own10_sequences.txt) · [maps](../../results/LOOP3/own10_maps.txt)
Check passed: `none` closes 638, 1,202 and 471, as known.
|closed, % of closable problems, mean of three draws|first third|second|last third|
|---|---|---|---|
|numbers, no memory|53.5|55.4|55.3|
|**numbers, own links**|54.6|61.2|**66.9**|
|sequences, no memory|56.4|53.4|54.6|
|**sequences, own links**|55.4|56.3|**57.9**|
|maps, no memory|14.9|14.0|15.8|
|**maps, own links**|15.6|17.5|**21.0**|

|last third, per 100 closable problems|numbers|sequences|maps|
|---|---|---|---|
|links − none|+11.7 [6.9, 17.6]|+3.3 [1.1, 5.7]|+5.2 [1.4, 10.3]|
|links − first third|+6.9 [4.1, 9.9]|+2.4 [1.2, 3.9]|+3.1 [0.9, 6.4]|
|**links − latest (amount alone)**|**+3.9 [2.0, 6.2]**|**+1.6 [0.6, 2.8]**|**−0.2 [−0.7, 0.5]**|
|control: teacher all − teacher latest|+5.3 [2.9, 8.1]|+5.4 [4.1, 6.6]|+2.3 [1.2, 3.8]|
|places used per problem, links − none|−7.6 [−10.8, −5.0]|−3.0 [−4.5, −1.7]|−2.6 [−4.8, −0.8]|

**Reading.** When the problems come in no particular order, the lead of a learner with its own links over one without memory grows with the stock in all three fields. *Corrected after review:* in the replay, amount itself adds about 1 to 2 per 100 (numbers +2.1 [0.9, 3.4] in twelve fresh draws, not +3.9; beside a better order +1.4, +1.8 and, in maps with six draws, +0.8 [0.3, 1.2]). **Run with the real engine, a lead of own links in this order is not shown** ([review](../../research/reviews/REVIEW_LOOP3_R_OWN4.md): +7 [−32, 45] of 732 and +10 [−14, 35] of 389 problems; the replay said +27 and +12). The engine often finds another proof without memory, which the replay cannot see.
**By the rule:** above zero in two fields of three, so the live loop is not dropped for this memory.
**Forecasts.** Teacher all over latest in all three (.85) yes · links over latest: numbers (.6) yes, sequences (.7) yes, maps (.7) no · lead larger in the last third in all three (.65) yes · price lower for all than for first third in all three (.65) yes.
**Coverage.** With the larger stock the nearest remembered problem is nearer (.76 against .66 in numbers). Where it is *not* nearer, the gain is smaller: +3.0 against +4.7, sequences +0.8 against +2.1 per 100. So most of it looks like what every memory of neighbours does: a larger stock holds a nearer neighbour more often. **No structure has been shown.**
**Limits.** A replay. The order was changed twice (OWN9, OWN10) after library order showed nothing; the reason was measured each time and the forecasts came first, but this is exploration and needs a confirmation on problems nobody here has looked at. Price counts places only, not the reading of the growing memory. Three draws share the same problems; the intervals resample files.
