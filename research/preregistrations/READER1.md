# READER1: does the finished model see a link when it reads both texts together? (registered 27 December 2026, before any reading)
**Founding question:** HRLR, second and third step: links are *tried* and false ones *rejected*. So far the local model's inner step compares two texts that were read apart; SHELF4 showed that this is a sieve, no finder. Here the same model reads the story and then the note, in one go. Two signs are taken from it, neither needs a pair supplied by us:
1. **Does it see the link?** (a) how much less surprising the note is after this story than after other stories; (b) how strongly it says yes to the question whether the note tells what happens at a place of the same kind.
2. **Would it feel the help?** The true rule is put after story and note: is it less surprising after its own note than after other notes? This cannot find anything (it needs the answer), but it could *teach*: in any complete text one sentence can be hidden, so a layer could learn from strangers' texts which text helps with which, without anybody naming pairs.

Nearest tried: [LAYER1](LAYER1.md), different now: there the pairs were supplied by us, here the sign comes from the model's own prediction; [INNER5](INNER5.md) and [SHELF4](SHELF4.md), different now: both texts read together instead of apart; [HOLE1](HOLE1.md), different now: a judge that costs no Claude call. The idea of learning what to look up from the model's own prediction is known in the field for ordinary look-up; used here for links between fields.
**Competing explanations to be removed:** only shared words (they get the same treatment); a note is simply easy or likely as such, or a story makes everything likely (both means are taken out); in 2, the model only notices the *place* and not the *rule* (sister notes of the same story).
**Material:** the 12 stories, 38 far notes, the 8 known passages of manuals, 40 passages by lot. Nothing new written. Already seen on it: step 29 .824, shared words .579 (measure below), shared words of rule and note .669.
**Measure:** how often a note of the story's own kind stands before a note of another kind (blind .5), mean of the 12 kinds, t 2.2. In 2: how often a rule's own note stands before the other 37, and before its sisters.
|label|when|what follows|
|---|---|---|
|1. READING HELPS|step 29 with the reading added beats step 29 by .05 or more, lower end above 0|sieve and reader are put together and tried on *fresh* stories in the long shelf|
|1. SEES THE KIND BUT ADDS NOTHING SHOWN|reading alone above blind|no second reader of this make|
|1. READING BLIND|reading alone: upper end below .65|this model is given up as a judge of links|
|2. CAN TEACH|own note before the others in .75 or more, above blind, above shared words, and above blind among sisters|next build: a layer taught by this sign on strangers' texts, tried on these stories|
|2. FEELS IT, NOT SHOWN BEYOND WORDS OR BEYOND THE KIND|.65 or more, above blind, but not all of the rest|teacher not good enough as it is; no training|
|2. NOT SHOWN|else|this model is no teacher|

**How often on made-up signs** ([log](../../results/READER1/power.txt)): no sign: *helps* 0 of 100, *can teach* 0; size 1: 95 and 13; size 2: 100 and 100. **So a middling teacher would be missed.**
**Control before the run** ([log](../../results/READER1/check.txt)): reading with the story kept gives the same probabilities as reading in one piece; another story gives others.
**Forecast:** READING HELPS .30, sees the kind only .40, blind .20, not settled .10. CAN TEACH .35, feels it only .40, not shown .25. Beside: the 8 manual passages stand before two thirds or more of the passages by lot by at least one reading sign: .30.
**Limits:** old stories, looked at many times: a yes counts only after fresh ones; one small model; one wording of the question; notes written from the rules.

## Result (27 December 2026, 16:49; read once as registered, [score](../../results/READER1/score.txt), raw values in `results/READER1/reader1.json.gz`). ~~Not reviewed.~~ [Reviewed](../reviews/REVIEW_READER1_THREE1.md) 17:00: **established with caveats** (labels and numbers hold; sentences struck through below went too far).
3,000 seconds for 2,476 pairs, about 348,000 tokens. No error line.
|sign|own kind before other kinds (blind .5)|right note among the first six (blind .16)|
|---|---|---|
|read apart, step 29 (known)|**.824**|.57|
|shared words (known)|.579|.27|
|read together: the note is less surprising|.674|.33|
|read together: says yes to "same kind of place?"|.546|.18|
|both reading signs|.654|.29|
|apart and together|.814|.58|

**1. SEES THE KIND BUT ADDS NOTHING SHOWN.** Added to the inner step the reading changes nothing (-.010 [-.049, +.029]); alone it is above blind (+.154 [+.073, +.236]). **Reading two texts together, the dearer way, was worse here than comparing two inner states made apart.** ~~Asked in words whether the two are alike, the model hardly knows (.546), although its own inner step does (.824).~~ Asked in this one wording the model said yes to *all 456* pairs, and how strongly hardly told the kind (.546); whether it could answer another wording was not tested.
**2. FEELS IT, NOT SHOWN BEYOND WORDS.** With the true rule put behind story and note, its own note makes it less surprising than the 37 others do in .718 (needed .75; .721 without taking sister rules off, and for that row: against blind +.221 [+.072, +.369], against shared words +.052 [-.062, +.166]). So it is no teacher of the registered make. *Among the sister notes of the same story* it is .806 (+.306 [+.106, +.505] over blind), so "or beyond the kind" in the label's name does not apply; ~~that part was shown~~ above blind that part was shown, beyond shared words with the same treatment (.69) not: +.11 [-.08, +.30].
**3. Passages nobody wrote for the purpose:** mean .45 (less surprising), .60 (says yes), .57 (step 29): no sign, as in SHELF4.
**Forecasts:** READING HELPS .30 no; CAN TEACH .35 no; 2 NOT SHOWN .25 no.
**Decision, as registered:** no second reader of this make; no training on this sign as it is.
~~**What it says:** for this model a link is in the inner state and not in what it says. The kind of a place can be seen from the story alone; **which of several notes of that kind is the right one shows only when a candidate answer is on the table.** That is what one should expect: the story has a hole exactly where the sisters differ. So half-fitting links cannot be told from true ones by a better picture of the problem alone; they are told apart by *trying*.~~ **What it says:** the kind of a place is seen from the story. All versions of a story are the *same text* here, so nothing made from story and note can tell sister notes apart: that is how the material is built, no finding. The observed number, which does differ, was not given to the model.
**Limits:** as registered: old stories, one small model, one wording of the question.

### True, half and misleading links, counted on what HOLE1 already measured (looked at afterwards, nothing registered, [log](../../results/READER1/three_kinds.txt))
*True*: the note tells the missing rule. *Half*: a note of the same kind of place with another rule. *Foreign*: another kind of place.
|among the first six of 38|true|half|foreign|
|---|---|---|---|
|inner step 29|.61|1.26|4.13|
|shared words|.26|.55|5.18|
|by lot|.16|.35|5.49|

- ~~The inner step brings true and half links forward by about the same factor (3.9 and 3.6 against lot). **Of the notes of the right kind that it brings, two in three fit only half.**~~ It brings 1.87 notes of the right kind among six instead of .51. That two in three of them are half is fixed by the material (3 or 4 versions a story) and holds for any finder, lot included.
- With a true one in view the solver went from .27 to .54 (41 cases, 10 kinds). With only half ones in view: .61 and .61 (36 cases, 5 kinds): ~~**half links gave nothing and, as far as 36 cases can show, took nothing.**~~ no difference was seen, .00 +- .37: too few to say whether half links help or harm. Wrong answers 4 and 1.
- ~~So here the machine that *tries* does the telling apart, and the hidden space only shortens the list.~~ The hidden space shortens the list. In the terms of [HINT_WORTH](../foundations/H1/HINT_WORTH.md) it is a sieve and not a judge.
