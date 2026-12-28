# LOST1: does a language model have the right answer after its first round, and lose it in the second? (28 December 2026; **ended at the pilot: this model gives no answer after round one, so there is nothing to lose there**)
**Question (owner, [28 December](../directives/2026-12-28_BEFORE_THE_DING_REACHED_AND_LOST.md)):** can a model reach the right answer inside, lose it and write something wrong in the same attempt; and does a look inside beat the output's own probabilities on unseen examples?
Nearest tried: [SLIP1](SLIP1.md), different now: SLIP1 asked at one place of a written sum, where the output's second choice was right in 88% and no inner signal could have won, and it used trained readers. Here the questions are answered at once, the early answer needs no trained reader (the model runs its 22 layers twice; its own last layer is asked after round one as it is after round two), and the yardstick is the [excess over the toll the output foretells](../foundations/DING/REACHED_AND_LOST.md).
**Plan:** seven kinds of question with one digit as answer ([makers](../../experiments/lost/tasks.py)); pilot of 200 each; go on only with kinds in which the draft after round one tells more than the commonest digit and simple surface guesses. Fixed before the pilot in words, the numbers left to the pilot's size; no counted run without a registration.

## Pilot, 28 December, 10:12 to 10:24 ([answers](../../results/LOST1/pilot.jsonl), [program](../../experiments/lost/ask.py))
|kind|draft right|output right|always the commonest digit|second choice right among the wrong|draft's likeliest word|
|---|---|---|---|---|---|
|cups swapped|.09|.24|.14|.16|"**" in 200 of 200|
|short sums|.08|.28|.14|.22|"8" in 184|
|friends of friends|.12|.21|.14|.13|"**" in 200|
|counting a word|.08|.53|.16|.43|"8" in 195|
|last digit of a product|.12|.28|.24|.24|"8" in 200|
|place of the largest|.12|.19|.15|.19|"8" in 158|
|letters of a word|.15|.58|.18|.69|"8" in 200|

After round one this model's own last layer says the same thing whatever the question is ("8", or the sign for bold type). Beyond commonest digit and surface guesses the draft adds nothing in any kind. **So the plan fails at its gate; no counted run. This is "no early answer to lose at this place", not "no answer is ever lost".** The inside may hold more than the last layer can say after round one; that would need a trained reader again.
**Next:** the same question along the *time* of an attempt: the model thinks in writing and is made to answer early at many moments, by its own mouth. Registered apart.
