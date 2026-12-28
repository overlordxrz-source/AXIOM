# LOST2: what came out (28 December 2026, 13:50 EET)
**Status.** [Reviewed](../../research/reviews/REVIEW_LOST2.md) by a fresh agent at 14:00: **the registered reading stands, with caveats.** The rule was applied as registered and every number reproduces; three of my sentences said more than was shown and are struck through below. **The deciding reader is nearly blind on two kinds**, so "not reached" is there a limit of the instrument. Reviewer's files: [review/](review/).
[Registration](../../research/preregistrations/LOST2.md) · run: [answers](run.jsonl), [log](run_log.txt) · [controls](controls/) · [real](real.txt) · [last state in right answers](last_right.txt) ([program](../../experiments/lost/last_right.py))
**Question (owner, 28 December, 09:25):** can the model reach the right answer inside, lose it, and write something wrong on the same attempt? Any inner signal must beat what the output's own chances already tell, on unseen questions.

**Controls first** (read and committed ~~before any real right answer was used~~ before the real readings were computed; wording of the reviewer; the commit title 53800687 says the old words): empty → nothing found; mark planted in steps 22 to 39 → "reached inside and lost"; mark planted in steps 22 to 44 → "reached inside, not said". All as registered.

**Reading by the registered rule: THE INSIDE HELPS, PERHAPS ONLY WITH INGREDIENTS; not shown that the answer was reached.**
|four kinds, 2,500 questions each, equal weight|gained over the output set right|
|---|---|
|reader carried over from *other* kinds (decides "reached")|log loss +.0031 [+.0014, +.0049]; right answers **+.0025 [−.0015, +.0065]** (needed: .01)|
|its edge over its own scores guessed back from the last state|+.0003 [−.0004, +.0010]|
|reader fitted on the *same* kind, best inner step|right answers **+.036 [+.028, +.044]**|
|the same reader at the **last** state|right answers **+.036 [+.028, +.043]**; the inner step is not ahead of it (log loss −.008)|

|kind|written right|output set right|same-kind reader, last state|
|---|---|---|---|
|ratio|.556|.862|.939|
|rest|.309|.329|.326|
|digit|.474|.554|.591|
|count|.437|.624|.655|

**What it means.**
1. ~~**Nothing was lost.** Whatever the states hold beyond the output is still there at the last step; no inner step is ahead of it. On these four short tasks, with this 3B model, there is no sign of "reached, then lost".~~ **Not shown to be lost.** The rule tests "lost" only after "reached", so it is silent here. In right answers no inner step beats the last state (pooled +.0001 [−.006, +.006]). In log loss there are small traces: the carried reader's inner step leads the last state by +.004 [+.002, +.006], all of it recovered by guessing back (badly said, not lost); in digit the same-kind reader at steps 39 to 41 leads the last state by +.012 to +.017; in count both conditions of "lost" hold within the kind (reviewer).
2. ~~**No sign that the answer itself sits inside.** A reader that cannot learn the task (fitted on other kinds) gains next to nothing over the output's own chances set right.~~ **Not shown in a form shared across kinds.** The deciding reader (fitted on other kinds) gains next to nothing. **But it is nearly blind:** at step 39 a probe carried over from other kinds reads the right ratio digit at .112 and even the digit the model *writes* at .097, below the commonest digit (.131), while a probe fitted on ratio reads .868 (reviewer, [probe](review/probe_39.txt)). A code shared by all kinds appears only at the output (step 44: .61). So for ratio and rest "not reached" is a limit of the instrument, not a finding about the model. A reader fitted on the kind gains 3.6 points, but it can compute the answer from what the states hold about the numbers (registered meaning: no claim about answers).
3. **Most of the gap is in the output already.** Ratio: written right .556, the output's own chances set right .862. The rival named by the owner takes most (.81 of the distance, pooled) of what ~~an inner reader could add~~ these readers, fitted on about 2,000 questions, added; that is a floor (with half the questions the gain falls from .036 to .022).
5. **The last state holds more than the model writes** (added after the review). Step 44 is the state the output is read from, yet a reader fitted on the kind reads ratio right in .97 of the questions against .556 written. Whether that is the answer or its ingredients is not decided: in ratio the gain is already +.070 at step 8 of 44.
6. **Why the controls did not warn.** The planted mark was one direction per digit, shared by all kinds: the best case for the carried reader. A planted mark must be written the way the real signal could be, here differently in each kind; otherwise a found mark says nothing about a blind reader.
4. Forecasts: nothing .32, ingredients .25, undecided .26, not said .07, lost .05: ingredients came. "A same-kind reader of the last state beats the output" (.25): yes.

**Limits.** One model, four kinds of one-word answers, one reading per question, readers of one sort (linear). The same-kind reader was not checked against step 8 (it would pass: +.053). Written attempts step by step are a different question and still never done.
**What LOST2 does not answer** (reviewer): whether the answer is reached in a form of its own kind (blind for ratio and rest); whether what same-kind readers find at the last state is answer or ingredients; the owner's "subsequently" for written attempts.
