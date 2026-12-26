# INNER1: do linked situations already lie close together inside an ordinary trained model?
*Registered 26 December 2026, 08:40, before any inner state was computed. Program `experiments/inner/{nb,inner1}.py`. The owner's question: [where would HRLR live](../directives/2026-12-26_WHERE_DOES_HRLR_LIVE.md).*

**Question.** HRLR is a second *latent* space joined to a model's own. Before a layer is trained: do the raw inner states of a trained language model sort situations from different fields by shared law better than shared words do? Our literature search found no study that looks at this. *No training here.*
**Model.** Nanbeige4.3-3B, 4 bit, a changed ("uncensored") copy that was already on this Mac; 22 layers run through twice, so 45 steps with the word vectors as step 0. Loaded by my own program; the model's own code was read in full for the loop (norm after each round, nothing added between) and not executed.
**Material.** [MATCH1](MATCH1.md): 206 situations as bare text, plain text and name; the same pools (other fields only), first five, 79 deciding links.
**Place of a text.** Average of the inner states over its tokens (the first token, `<|im_start|>`, which opens a chat turn, left out; *first called "empty", wrong*), minus the average over all 206 texts of the kind; likeness = cosine. No field labels, no links used. **The step** is chosen once, on the bare texts of the 24 links that do *not* decide (highest mean of 1/rank), then used for everything.
**Rule**, one-sided sign tests per link, .05, two separate verdicts:
1. *Inside beats words:* bare texts, inner states against word overlap (58 of 158 sides, known).
2. *Relations, not only vocabulary:* bare texts as written against the same words in mixed order, both through the model. If mixing costs nothing, the states carry the choice of words, not how things are related.
**Void** if the bare text finds its own plain text among the first five in fewer than 150 of 206 cases, or a wrong partner drawn by lot is found more than 12 times of 206 on average, or the model gives shuffled text no clearly higher loss than text.
**Beside:** plain texts, names, step 0, two ready-made vector models built into macOS, all 45 steps (exploratory).

**Reading, fixed now.** *(1) yes:* a trained model's raw states already hold some of the likeness; it is there to be built on. *(1) no:* raw averaged states do not show it; **this says nothing against a trained layer**, since ordinary vectors went from .17 to .69 in one study only by training on pairs. Neither says that a *second* space is needed: its rival is an ordinary map trained on the same pairs.
**Withdrawn before the run:** I told the owner that the distance from this figure to 73% is what an HRLR layer would have to close. It is not: 73% is another, stronger model *reading the whole pool*, ~~and 62% of it comes from the names alone.~~ and from the names alone that model finds 62% of the sides (54% are sides it also finds from the bare texts).
**Limits.** One model, changed by others and rounded to 4 bits; known links; about 176 candidates with the partner always there; averages lose order within a text.
**Forecasts:** inside finds more sides than words .60; (1) .42; (2) .40; names alone inside at least 24 of 158 .60; no void .85.

## Run (26 December 2026)
*09:05, nothing scored yet:* the run was stopped by the owner at about 08:46, after the states of the bare texts, plain texts and names were written in full (size checked). The program now keeps finished files and computes only what is missing; nothing else was changed.

## Result (09:17; [reviewed](../reviews/REVIEW_INNER1.md) 12:30): both not shown *by the registered cosine; the review finds that this measure hides the likeness*
> **Claim not established as first worded.** The frozen rule gives "not shown" twice and every count replays. But one component of 3,072 holds 19% of the squared length and drowns the rest. **After dividing each component by its spread, which uses no link, the same states find 87 of 158 bare sides (plain 81) against 58 (50) for shared words, links 26 to 8, p = .0015.** Recomputed by me: [same figures](../../results/INNER1/recheck_divided.txt). Exploratory: chosen after the failure was known, on the same links (five of the reviewer's eight measures turn the verdict). Words in mixed order, divided, already find 56 to 68, so much of it is choice of words. *It needs fresh links.* **[INNER2](INNER2.md), 13:22: on fresh links, at the same step, it does not hold (.358 against .351); a step in the middle of the second round leads there, seen afterwards.** Struck lines below are corrected by the review; its scripts: `results/INNER1/review/`.

Controls hold: a bare text finds its own plain text in 160 of 206 cases (150 needed); a wrong partner drawn by lot 5.7 of 206; loss per token 5.24 as written, 9.32 shuffled. ([score](../../results/INNER1/score.txt), [loading](../../results/INNER1/states.txt))
|79 links, 158 sides, partner among the first five (chance about 5)|bare|plain|name|
|---|---|---|---|
|shared words|**58**|50|3 (so by construction)|
|**inside the model**, step 42 of 44|**45**|64|21|
|its word vectors only (step 0)|53|45|22|
|macOS sentence vectors / context vectors|44 / 39|37 / 41|18 / 21|
|inside, words in mixed order|27|27|–|

1. *Inside beats words, bare:* links 10 to 17, p = .94: **not shown**.
2. *As written beats mixed order, bare:* 23 to 13, p = .066: **not shown**, undecided: with two other shuffles p = .029 and .115 (review).

**By the reading fixed beforehand:** ~~the raw averaged states of this model do not sort these known links better than shared words do.~~ a *plain cosine* of the raw averaged states is not shown to sort these links better than shared words (minus 8 points, 95% -18 to +1). *This says nothing against a trained layer.*
**Beside, decides nothing:** on *plain* texts the states find 64 against 50 for words (21 to 13, p = .11), and order matters clearly there (29 to 7, p = .0002). With names only the model's inside and the ready-made vectors find 18 to 22, about four times chance. ~~No ready-made space reaches half of the sides.~~ With a plain cosine none does; the model's states divided by their spread do.
**The high loss was looked into** (after the score; `experiments/inner/check_pass.py`): after "The capital of France is" the model gives "Paris" a loss of .1, "Rome" .1; leaving out the norm between rounds, one round or three rounds, or the other turning order all make it worse (8.4, 9.0, 15.3, 5.6 against 4.8). The pass is right (ordinary prose costs 2.9, review); ~~the model is a chat model, and~~ terse text is unusual for it, and the first word after the opening token alone costs about 25. Inside a chat the loss is hardly lower (4.72 against 4.8), which I had left out.
**Limits:** one small, altered, rounded model; averages over tokens; one step chosen on 48 sides; a few very large components ~~may~~ *do* drown the rest in a plain cosine (without the largest three the bare texts find 80, not 45) (values up to 2,030), which no rule here corrected.
**Forecasts:** more sides than words (.60) no; (1) (.42) no; (2) (.40) no; names at least 24 (.60) no, 21; not void (.85) yes. ~~*Four of five too hopeful about what the raw states hold.*~~ *Four of five events did not happen (two had been given .42 and .40). They concern the plain cosine, not what the states hold.*
