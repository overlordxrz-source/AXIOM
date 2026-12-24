# GATES1: do logic formulas with self-made helpers give a world for capability 3?
*Written and committed on 24 December 2026, before the count at four inputs. Counts only, no learner. Follows points 8, 9 and 13 of [the requirements](../designs/CONSTRUCTING_KINDS.md).*

**Idea.** Formulas of AND and OR (inversion free, one gate each) provably cannot write some functions within s gates; with one helper (a function of two or three inputs, used at one gate per use) they can. A helper would be a representation the start does not have. *Seen before writing this:* three inputs, exactly ([code](../../experiments/gates/n3.py)): parity needs 9 gates as a formula.

**Fair play.** Every arm may define helpers. Otherwise the learner is simply given a larger language.

**Known on paper, before counting.** There are 256 functions of three inputs. Trying them in turn costs at most 256 times what someone pays who is told the helper, once per field. So blind search in the larger language is never far behind.

**Count, exact, all 65,536 functions of four inputs, every kind of helper (functions of up to three inputs, up to swapping and inverting):**
1. *Room:* on how many functions does the best helper save gates, (a) not charged, (b) with its definition charged to one function?
2. *Blind luck:* in how many of the kinds does a helper help at all, that is, how few must be tried?
3. *Does the problem give the helper away?* Test without memory: is f = g(h(some inputs), the other inputs)? The inputs' table shows this at once. On which share of the functions with a saving does this name a helper that saves?

**Stop: dropped for capability 3 if** at most 32 helper kinds have to be tried (blind trying then costs at most 32 times the told price, once per field), **or** the test in 3 names a saving helper for at least half of the functions that have one. Not enlarged until it passes.
