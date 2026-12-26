# Review of LAYER1 (independent, 26 December 2026)
*A fresh agent, packet [PACKET_LAYER1.md](PACKET_LAYER1.md). Own scripts and outputs: `/private/tmp/claude-501/s/723110316957/scratchpad/review_layer1/` (named in brackets below). No existing file was changed.*

## Verdict: established with caveats
**The "no" stands.** V1 no and LAW no are read exactly as registered, the figures are right, and the test ran as meant on the real states. Three sentences say more than the evidence:
1. **The interval is about this way of teaching, not about what there is to learn.** The Result already limits itself to "this kind of map, this model and this material" and leaves out "more examples". *Still too wide:* the limit is the way of fitting, not the kind of map. I planted a law in the real states so that a map told where to look gains .10 to .14 over untrained. Teaching added nothing there (-.002, -.020).
2. **"The untouched model already does this" is not true of the untouched states.** Their plain cosine shows no lead over shared words (.297 to .431 against .426; at step 29, .384, it is below). The lead appears once every component is divided by its spread. Then it is solid, also against stronger word rivals.
3. **"Nothing was learned"** is a claim of absence, which the registration itself forbids. "No gain was shown" is what was found.

## Attack points
|point|verdict|evidence|
|---|---|---|
|1. figures and main sign test recomputed|**PASS**|own code: .5710 / .5633 / .5890 / .4262, the partner's place equal in 653 of 653 questions in each of the four arms; +.0078, 95% -.0035 to +.0191, p .0820|
|2. verdict read as registered; anything beside told as a result|**PASS**, one wording|three hurdles of V1 fail (lots p .15, untrained p .082 and far under the margin, only divided p .88). The registered text was only added to. The headline puts a comparison from "beside" next to the verdict, but the registration had fixed that sentence|
|3. can the test see what it is said to exclude; "not shown" apart from "absent"|**PARTIAL**|it sees a planted law in the real states at gains of +.086 and +.139, and misses one of +.064 by the hurdle *only divided*. A weaker planted law, worth +.10 to +.14 to a map that knows where it sits, was missed in both of two draws. "Nothing was learned" mixes the two|
|4. sentences about the untouched model|**PARTIAL**|right for divided states at *every* inner step (.481 to .589), so the choice of settings with known pairs does not carry it; not shown for the states as they are (.297 to .431)|
|5. sentences that say more than the numbers|**PARTIAL**|listed below|

## Packet rows
|row|verdict|evidence|
|---|---|---|
|rule before result|**PASS**|sums of the four files equal the registered ones, in the commit 697589d (15:59:29) and today; the result commit 154fa8d touches no program. "One run" and "no map fitted before" cannot be proved from files; `fakerun/out.txt` (15:59) is a made-up world|
|families, kinds|**PASS**|committed 14:37, before registration; the "left out" lists equal all relatives named by either sorter; none of them, and no tested law, is in any learning set. I did not judge the sorting itself|
|states|**PARTIAL**|`i2_plain.npy` equals the sum stored in `results/INNER2/states.sha256`. For `i2_names.npy` no sum is stored anywhere (arm beside only). Both belong to the right texts, rows and steps, see below|
|run|**PASS**|the whole run with 99 lots repeated (16:36 to 16:48): byte for byte the same as `results/LAYER1/score.txt`, nothing on the error channel [`replay.txt`]|
|controls|**PASS**, one gap in the text|all 336 worlds of the four JSON files recounted: every count in the two tables is as stated (3 of 60, 2 of 40, 6/10/10; 0 of 60 and 1 of 40; the rest). Three run again (hidden .7 seed 605, kmix .3 seed 612, open .3 seed 470): equal to the last digit. *Gap:* the calibration log also holds six worlds with a law in a quiet shared part ("law .4"): gain +.018, found in **0 of 6**. The table in LAYER1.md does not mention them, and they bear on what the test can see|

## Could it have missed a real effect because something did not run as meant?
- **Rows, steps, texts: no.** 14 random situations sent through the model again, one at a time. In 112 of 112 cases (14 rows, 8 steps) the nearest stored row is the right one, and the right step is the nearest of eight; the same for the bare names [`align.py`].
- **A map that never differs from the untrained one: no.** 26% of the places differ, 104 better and 64 worse, nearly always by one place. *But it is a very small change:* already on the laws used to choose the settings the taught map leads by only +.004.
- **A badly chosen setting or too narrow a grid: no** [`explore.py`, seen afterwards]. With all directions and milder weights allowed, taught .580 and untaught .579: +.0004 (-.013 to +.014). With the settings picked on the tested questions themselves, .637 and .622. So the small +.008 does not survive another grid. The wider grid also closes much of the gap of untrained to *only divided* (.026 to .010).
- **A way of teaching too weak for this much material: not excluded** [`plant.py`, `oracle.py`]. Planted in 24 of the real states' own directions, at unchanged loudness; "share" is how much of their variance says which law it is, two draws each for .5 and .3, one for .7:

|share|registered program: gain over untrained|V1 (without lots)|a map told the 24 directions (best of six loudness values), over the same untrained|
|---|---|---|---|
|.7|+.139|yes, LAW yes|not run|
|.5|+.086, +.064|yes; no (*only divided* p .062)|+.22, +.20|
|.3|-.002, -.020|no, no|**+.14, +.10**|

*Limits of this check:* few draws; the loudness was picked on the tested questions and the directions come from all 788 situations; the plant lifts every arm (untrained stands at .669 to .771 there), so the reach at .563 itself was not measured.

*The line "law shown" points the same way: with half of a tested law's own situations in the learning, the figure rises by .006 (p .027). The Result does not mention this line.*

## The interval of the main gain
Sound. It treats a whole part as one unit, with the t value for ten parts. By other routes: jackknife over parts +-.011, bootstrap of parts (-.001, +.017), bootstrap of single laws (-.005, +.021), sign-flip test turned round (-.003, +.019). All stay under the asked .035. Limits: one cut into parts, and the ten learning sets overlap, so it is somewhat too narrow in an unknown degree. Partners by lot reach .567 on average: about half of the +.008 comes with *any* partners.

## "The untouched model already does this"
[`rivals.py`, `steps.py`, same questions and pools, seen after the result]
|rival or state|1/place|
|---|---|
|chance|.169|
|shared words, as registered|.426|
|all words / words and word pairs / letter groups|.440 / .450 / .449|
|letter groups and phrasing together|.447|
|words given the same tuned map|.288 to .299|
|model, plain cosine, six inner steps|.297 to .431 (step 29: .384)|
|model, divided by the spread, six inner steps|.481 to .589|
|model, step 42 divided, as written / words in mixed order|.503 / .427 to .437|

- Shared words is a weak rival, but the best cheap one I found gains only .023 on it. Untrained leads that one by **+.114** (+.084 to +.143, p .001).
- The order of the words counts (p .001 to .002), so it is more than a bag of words.
- With **phrasing taken out**, .481 beats shared words by +.055 (+.016 to +.094, p .006), and word pairs by +.031 (-.004 to +.067, p .043). More laws are worse than better (45 to 38, and 45 to 37). *Suggested, not firm.*
- On **bare names** the model has .308, above chance (+.140, p .001). The descriptions were written by Claude Haiku, which knew the field and the name, so part of the likeness was put in by the writer. No comparison with a sentence-embedding model was made, by them or by me.

## Sentences to repair
1. Result, headline: *"the untouched model already does this; nothing was learned."* Better: "No gain of the taught map over the untaught one was shown (+.008, 95% -.004 to +.019). The frozen model's inner states, each component divided by its spread, already bring partners forward better than shared words do." (The sentence was fixed beforehand, but the same registration says "never 'absent'"; the second rule should win.)
2. *"The interval leaves room for a gain of about .02 for this kind of map, this model and this material, not for a large one."* Better: "... for this way of teaching a linear map from 316 to 642 situations. It does not say how much there is to learn: with a law planted in the real states, teaching added nothing although a map told the directions gains +.10 to +.14 over untrained (two draws)."
3. *"In made-up worlds a planted law was found in 10 of 10 at an average gain of .144 and in 7 of 10 at .058."* Add: "These are the gains the map did reach, not what was there to reach, and in these 20 worlds the hurdle of the lots was not run."
4. In plain words: *"A finished model that nobody taught this already puts situations of one law from different fields closer together than their words do."* Better: "In this finished model, once each component of its inner states is divided by its spread, descriptions of situations of one law from different fields lie closer together than their words do; for its raw states no such lead was shown. Whether it met these laws in its own training is unknown, and another model that knew the names wrote the descriptions."
5. HANDOFF.md: *"the untouched model already does part of this, the layer learned nothing measurable"*. Better: "no gain of the taught layer shown; the states, divided by their spread, already lead shared words." "Untouched model .563" (title of commit 154fa8d) names a state that was divided, cut to its main directions and weighed, with settings picked by known pairs; "tuned, untaught" is right.
6. *"Whether .481 still beats shared words (.426) was not tested."* True when written; now tested, see above.

## What is shown, suggested, not excluded
- **Shown:** this map, taught by pairs of some laws on this model's states, gives no gain of .035 or more for other laws here. The divided inner states bring partners forward better than several word measures do.
- **Only suggested:** that something is left when phrasing is taken out. The small gain of the taught map (+.008) is not even that: it goes with a wider grid.
- **Not excluded:** that the states hold a learnable part worth .10 or more which needs more pairs or a better learner; that the lead over words comes in part from the writer's wording; that training inside the model, or a map that is not linear, does better.

## Not checked
The grouping into laws, the two sortings and the texts as such. The figures inside the own kind (behind LAW), against close relatives and for the 71 looked-up links were only run again with their code; LAW is no as soon as V1 is no. The arms self-taught, reworded, same kind, names and phrasing out were not rebuilt with my own code, only run again with theirs. The question whether the model met these laws in its own training cannot be answered from here.
