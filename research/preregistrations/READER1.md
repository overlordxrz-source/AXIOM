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
