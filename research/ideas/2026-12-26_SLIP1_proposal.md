# SLIP1: was the right digit still inside when the model wrote a wrong one?
*Proposal. Not registered, nothing run.*

**Question.** Before the Ding, within one attempt: the model is right so far, then slips. Was the right answer inside at that moment, beyond what its output shows?

**Nearest tried.** Answer Geometry (small network: hidden state 76.7, output 72.9). DING3 (draft, never run) cuts ROOM1's tries: about 11 pairs, sorted by agents. INNER1, INNER2, LAYER1: same model, likeness of texts. *Different here:* a program marks every step. Published: right results are readable inside despite wrong output (arXiv 2507.12379); no comparison with output scores found there. No novelty claimed.

**Material.** The local 3B model solves 1,000 generated six-step sums, one line per step, always taking its likeliest word, so no slip is an unlucky draw. A separate pilot of 60 sets the number size: about half should slip. Only each sum's first wrong digit counts.

**Measure.** Just before that digit, simple readers name the right one. All train on the same rows, slips included, and are tested on other sums:
- *inside:* one middle step, chosen on training sums only;
- *rival 1:* the output's ten digit scores;
- *rival 2:* the visible numbers and the written digit (the reader does the sum, or learns "one off").

**Controls.** Shuffled labels must fall to chance; the written digit must be readable from the same step. Otherwise, or under 300 slips: void.

**Reading, fixed now.** About 400 slips give a standard error near 3 points.
- **Yes** (my odds .20): inside beats the better rival by 10 points or more, 95% interval above 0. The right digit was there and got lost. Next: push that step towards it and see whether the output follows; readable is not yet used.
- **No:** the interval ends below 10. No large hidden lead here; DING3's inner-state part is dropped for this model.
- **Otherwise:** cannot tell.

**Limits.** Sums only, one altered model, not lines ahead.

**Cost.** About 75 minutes of writing, then reading the states. No download. After ROOM1, WHY1 and BOXES; own registration, fresh review.
