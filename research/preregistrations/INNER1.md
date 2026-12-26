# INNER1: do linked situations already lie close together inside an ordinary trained model?
*Registered 26 December 2026, 08:40, before any inner state was computed. Program `experiments/inner/{nb,inner1}.py`. The owner's question: [where would HRLR live](../directives/2026-12-26_WHERE_DOES_HRLR_LIVE.md).*

**Question.** HRLR is a second *latent* space joined to a model's own. Before a layer is trained: do the raw inner states of a trained language model sort situations from different fields by shared law better than shared words do? Our literature search found no study that looks at this. *No training here.*
**Model.** Nanbeige4.3-3B, 4 bit, a changed ("uncensored") copy that was already on this Mac; 22 layers run through twice, so 45 steps with the word vectors as step 0. Loaded by my own program; the model's own code was read in full for the loop (norm after each round, nothing added between) and not executed.
**Material.** [MATCH1](MATCH1.md): 206 situations as bare text, plain text and name; the same pools (other fields only), first five, 79 deciding links.
**Place of a text.** Average of the inner states over its tokens (the first, empty token left out), minus the average over all 206 texts of the kind; likeness = cosine. No field labels, no links used. **The step** is chosen once, on the bare texts of the 24 links that do *not* decide (highest mean of 1/rank), then used for everything.
**Rule**, one-sided sign tests per link, .05, two separate verdicts:
1. *Inside beats words:* bare texts, inner states against word overlap (58 of 158 sides, known).
2. *Relations, not only vocabulary:* bare texts as written against the same words in mixed order, both through the model. If mixing costs nothing, the states carry the choice of words, not how things are related.
**Void** if the bare text finds its own plain text among the first five in fewer than 150 of 206 cases, or a wrong partner drawn by lot is found more than 12 times of 206 on average, or the model gives shuffled text no clearly higher loss than text.
**Beside:** plain texts, names, step 0, two ready-made vector models built into macOS, all 45 steps (exploratory).

**Reading, fixed now.** *(1) yes:* a trained model's raw states already hold some of the likeness; it is there to be built on. *(1) no:* raw averaged states do not show it; **this says nothing against a trained layer**, since ordinary vectors went from .17 to .69 in one study only by training on pairs. Neither says that a *second* space is needed: its rival is an ordinary map trained on the same pairs.
**Withdrawn before the run:** I told the owner that the distance from this figure to 73% is what an HRLR layer would have to close. It is not: 73% is another, stronger model *reading the whole pool*, and 62% of it comes from the names alone.
**Limits.** One model, changed by others and rounded to 4 bits; known links; about 176 candidates with the partner always there; averages lose order within a text.
**Forecasts:** inside finds more sides than words .60; (1) .42; (2) .40; names alone inside at least 24 of 158 .60; no void .85.

## Run (26 December 2026)
*09:05, nothing scored yet:* the run was stopped by the owner at about 08:46, after the states of the bare texts, plain texts and names were written in full (size checked). The program now keeps finished files and computes only what is missing; nothing else was changed.
