# LOST2: what came out (28 December 2026, 13:50 EET; NOT REVIEWED)
[Registration](../../research/preregistrations/LOST2.md) · run: [answers](run.jsonl), [log](run_log.txt) · [controls](controls/) · [real](real.txt) · [last state in right answers](last_right.txt) ([program](../../experiments/lost/last_right.py))
**Question (owner, 28 December, 09:25):** can the model reach the right answer inside, lose it, and write something wrong on the same attempt? Any inner signal must beat what the output's own chances already tell, on unseen questions.

**Controls first** (read and committed before any real right answer was used): empty → nothing found; mark planted in steps 22 to 39 → "reached inside and lost"; mark planted in steps 22 to 44 → "reached inside, not said". All as registered.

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
1. **Nothing was lost.** Whatever the states hold beyond the output is still there at the last step; no inner step is ahead of it. On these four short tasks, with this 3B model, there is no sign of "reached, then lost".
2. **No sign that the answer itself sits inside.** A reader that cannot learn the task (fitted on other kinds) gains next to nothing over the output's own chances set right. A reader fitted on the kind gains 3.6 points, but it can compute the answer from what the states hold about the numbers (registered meaning: no claim about answers).
3. **Most of the gap is in the output already.** Ratio: written right .556, the output's own chances set right .862. The rival named by the owner takes most of what an inner reader could add.
4. Forecasts: nothing .32, ingredients .25, undecided .26, not said .07, lost .05: ingredients came. "A same-kind reader of the last state beats the output" (.25): yes.

**Limits.** One model, four kinds of one-word answers, one reading per question, readers of one sort (linear). Written attempts step by step are a different question and still never done.
