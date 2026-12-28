# LOST2: does the model hold the right answer at an inner step, beyond what its output shows, and lose it before the end? (registered 28 December 2026, 10:57 EET, before any counted question)
**Question (owner, [28 December](../directives/2026-12-28_BEFORE_THE_DING_REACHED_AND_LOST.md)):** "Can a model reach the correct answer internally, subsequently lose it, and output something wrong on that same attempt?" "Any proposed internal signal must outperform what we can already tell from the model's output probabilities on unseen examples."
**Scope, said beforehand:** this follows the *depth* of one pass (44 steps, one digit answered at once). It does not follow a *written* attempt in time; there the pilot had 32 of 32 right, so harder written tasks are needed. That line stays "never done", whatever comes out here.
Nearest tried: [SLIP1](SLIP1.md), different now: there the output's second choice was right in 88% of the slips, so no inner signal could have won; the inside was compared alone, not on top of the output; and nothing asked whether it was still there at the end. Here: kinds of question where the second choice is often wrong too; the reader of the inside *also has the output*; a check that tells "lost" from "badly said". [LOST1](LOST1.md): the model's own last layer has nothing to say after round one, so a fitted reader is needed. [Answer Geometry](../reviews/REVIEW_ANSWER_GEOMETRY.md): small network, hidden state 76.7 against output 72.9, early and last state not compared.

**Rivals and how each is met**
1. *The output already tells.* The output reader **A** gets the ten digit scores, their order and neighbours, the chance of any digit, the likeliest other word, the commonest digits and the digits one can copy from the question. Everything else must improve on A, on questions not used for fitting.
2. *The reader works the answer out itself from ingredients.* The deciding reader is fitted on **the other kinds of question only** and carried over; on the kind itself it may fit two numbers (how far to trust it). It cannot learn there how to subtract or count. It must also beat itself at step 8 of 44.
3. *It is still there at the end, only badly said.* The inner reader's ten scores are guessed back from the last state, without right answers. Lost means: the real scores tell more than the guessed ones, *and* more than a reader fitted on the last state.
4. *Some right answers must be lost anyway* (the [toll](../foundations/DING/REACHED_AND_LOST.md)). The number of attempts right inside and wrong outside is reported next to the number A foretells; the bare number decides nothing.

## Set-up
Local 3B model, thinking off, its likeliest word. [Questions](../../experiments/lost/tasks.py), [asking](../../experiments/lost/ask.py), [reader](../../experiments/lost/inside.py), [rules](../../experiments/lost/inside_rule.py). Questions of equal length are asked together; the last layer is computed in full precision, because in the model's own half precision the scores jump by up to .3 (grouped and single asking then agree to .0001). Kept: ten digit scores, the twenty likeliest words, inner state at the last word after steps 8, 22, 29, 33, 36, 39, 41, 43, 44. The step is picked from 22 to 39 on fitting questions only.
**Kinds scored** by one rule for all, on 200 pilot questions each ([pilot](../../results/LOST2/pilot.jsonl)); when it was written, the pilots of *above*, *near* and *place5* had not been seen, the others had: begins with a digit in at least .90; right in at least .10 more than the commonest digit and than the best copy, and at most .90; second choice right in at most .60 of the wrong ones. **Scored, 2,500 new questions each:**
|kind|right|commonest digit|best copy|second choice right, of the wrong ones|
|---|---|---|---|---|
|*ratio*: 1296 divided by 144|.61|.19|.11|.54|
|*rest*: remainder of 390 by 7|.31|.14|.14|.33|
|*digit*: which digit stands at place 7 of nine|.48|.15|.23|.41|
|*count*: how often a word stands in a list|.53|.16|.14|.43|

**Not scored, 1,000 new questions each, only to fit the carried reader:** *diff* (.96 right), *letters* (second choice right in .73), *sums* (begins with a digit in .77), *near* and *place5* (copying does better than the model). Dropped: *above*, *cups*, *last*.
Attempts that do not begin with a digit are left out and counted. No question text twice, none from a pilot.

## Reading (kinds pooled with equal weight, 95% ranges)
- **Reached inside:** the carried reader gains log loss over A (range above 0, in at least two kinds of their own) and at least .01 right answers (range above 0), and beats itself at step 8.
- **Reached inside and lost:** also ahead of the last state and of its own scores guessed back from the last state, both ranges above 0. If not: **reached inside, not said; not shown to be lost.**
- Only a reader fitted on the same kind gains (same limits): **helps, perhaps only with ingredients.**
- **Nothing useful beyond the output, at any step:** both readers and every single step surely gain less than .02 right answers, *and* the planted control below is found.
- Else **undecided.**

**Controls, read before the real right answers are used:** right answers drawn from A's own chances (must not read "reached" or "helps"); the same with a mark planted in 8% of the attempts in steps 22 to 39 (must read "reached and lost") and in steps 22 to 44 (must read "not said"). If the empty control gives a find: void. If a planted mark is missed, "nothing" becomes "undecided". On made-up states the three came out as they should ([trial](../../results/LOST2/made_up.txt)); there a mere comparison with the last state would have called the badly said case lost, the guessing back did not.
**What each outcome changes.** *Lost:* find the step that overwrites it and try to hold it back (reading is not yet using). *Not said:* look at why training left the last layer so. *Ingredients:* no claim about answers. *Nothing:* with SLIP1 the inner line is closed for this model, and the Ding goes on along written attempts.
**Forecasts** (ledger #560 to #565): reached and lost .05; reached, not said .07; ingredients .25; nothing .32; undecided .26; void the rest. A reader of the last state on the same kind beats the output .25.
**Limits, known beforehand:** one small model; straight-line readers; "lost" means lost for this reader; questions the model answers badly at once; arithmetic and lists only.
