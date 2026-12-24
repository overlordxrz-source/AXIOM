# Can a system notice that its language is too small, and extend it usefully?
*24 December 2026. Asked for by the owner ([message](../directives/2026-12-24_LANGUAGE_EXPANSION.md)). Definitions, paper results, one proposed run. Status: [reviewed](../reviews/REVIEW_LANGUAGE_DESIGN.md), corrected (old wording struck through), section 4 replaced.*
**Earlier work here:** [X8](../../results/X8/RUN_READING.md) (stored fragments made search 1.5 to 1.7 times dearer), [X9 prior art](../prior_art/X9_HIGHER_ORDER_LIBRARIES.md) (its open points 1, 2 and 4 are this question), [GATES1](../../results/GATES/READING.md) (rivals may define helpers too), [MAPS1](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md) (a word-level editor beat the learner), [KEYS](../../results/ASK/READING.md).
**In print** (search summaries only, no novelty claimed): proving that a language cannot express something from finitely many examples ([Hu and others 2019](https://arxiv.org/abs/1905.05800), [2020](https://arxiv.org/abs/2004.00878)); when a new predicate helps (Stahl 1995); on finite sets, what a set of operations can build is fixed by the relations it preserves; library learning by compression ([DreamCoder](https://arxiv.org/abs/2006.08381), [Stitch](https://arxiv.org/abs/2211.16605)); merging equal programs is standard.

## 1. Three causes of failure, and what can be shown about each
A language = basic words plus ways to combine them. Its *reach* = everything it can build at any length.
|cause|what can be shown|how|
|---|---|---|
|**Inexpressible:** the answer is outside the reach|**provable,** often from a few solved cases|compute all answer patterns on those cases until nothing new appears. If the right pattern is missing, no search will ever find it|
|**Too long:** inside the reach, beyond the size searched|~~only by finding it~~ *that* the answer lies inside the reach can sometimes be proved without finding it (section 2, point 3); *that it is short enough* only by finding it. Otherwise: "nothing up to n words"|search on|
|**No structure**|**never provable,** only "nothing found at this budget"|–|
|(*structure exists*)|supported, with a known error rate|a rule found on m cases predicts others. Chance of a lucky fit ≤ (number of patterns tried) / (number of all patterns on m cases), *against noise only; tasks that share a structure fit each other's rules more often*|

**The trap.** Pure noise is inexpressible too. The certificate says "this language will never do it", not "an extension will help". Only predicting *new* tasks with the extension shows that.

## 2. Paper results in the smallest world with all three causes
**World.** Functions f of one name u, values 0 to 30, calculation modulo 31. A question asks f at one place. Base words: u, the 31 numbers, +.
1. **The reach of the base language is exactly the 961 lines.** (Sums of lines are lines, and every line can be built.) ~~Full saturation: 239,506 combinations~~ The last new line appears by 224,596 combinations; checking that nothing else follows takes all 462,241 pairs. Longest line 61 words ([count](../../results/EXTEND/grow.txt)). Three solved cases expose a function that breaks equal differences; a random table slips through with chance 1/31, at four cases 1/961.
2. **Compression, simplification, helpers and edits never leave the reach.** A helper defined by old words is an abbreviation: everything written with it can be written out. So on an inexpressible task all of these fail at *any* budget. *Consequence for fairness:* every rival must be given the same extra move, "add an unknown word".
3. **One new word cures it completely, whichever it is.** *Claim:* u, the numbers, + and any one table g that is not a line build *every* function. *Proof.* Subtraction is adding 30 times. g is a polynomial of degree d with 2 ≤ d ≤ 30. g(u+1) − g(u) has degree d−1, because d is not 0 modulo 31. Repeat down to degree 2, subtract the line, divide by the leading number: u². Then x·y = ((x+y)² − x² − y²)/2, and with + and × every polynomial, so every function. ∎
   **So "too small in principle" is cheap to cure *in reach*, even by a random word; most functions stay far too long. What decides whether an extension is worth anything is only how *short* it makes the tasks to come.** Possibility 2 is therefore where the substance is.
4. **What a further word costs.** ~~A helper pays only if at least 81% of the tasks use it, because breadth is paid on every task.~~ *Withdrawn:* that charged the same listing again for every task. The listing never looks at the task, so one kept list per language serves all of them ([own note](LANGUAGE_EXPANSION_own_note.md), and independently the reviewer). **Right: breadth is paid once per language. At an equal total of calculation a new word pays if it brings more of the coming tasks into the list than it pushes out.** Combinations up to 7, 8, 9, 10 words: one unknown word 9,660; 51,831; 170,642; 531,451. Two: 27,821; 161,473; 781,101; 3,515,723.
5. **Growth of the gain.** A helper that uses its argument once shortens an expression by at most a constant factor. One that uses it twice can shorten nested expressions exponentially (h(h(h(u))) written out doubles each time). ~~So helpers that *repeat* their argument are the ones that change complexity.~~ *Not the only ones:* a chain of helpers, each applying the previous one twice in a row, doubles as well.
6. **In a world of one-place functions, storing is abstracting.** Every part of a solved expression is itself a function of u, so a helper with one place *is* a stored table. Only a helper with two places needs a hole, that is, an abstraction that no solved task ever shows as such.

## 3. The owner's three possibilities
1. **Useful compositions:** abbreviations. They change cost, never reach. Pay only above the shares in point 4.
2. **New abstractions that change complexity:** (a) a new *word* from outside the reach, taken from the answers of a failed task; (b) a helper that repeats its argument.
3. **Improving the mechanism that finds them.** ~~*Ceiling:* it cannot save more than the share of the bill that goes into finding abstractions.~~ *Wrong (reviewer):* a better mechanism also finds better or earlier helpers. The ceiling is the arm that is *told*; for a chooser among given mechanisms it is the best mechanism per field, chosen with hindsight. Both are measured below. **Whether a system can improve its own mechanism is not tested in this round.**

## 4. The run
**Withdrawn before running** (first version, see git history and the review): 30 tasks searched one by one, the calculation charged again for each; no rival that tries helpers blindly; ten chances to pass.
**Outcome (24 December, reviewed): [result](../assessments/2026-12-24_LANGUAGE_EXPANSION_RESULT.md).** The self-made helper passes its registered test and loses to search from both ends without any helper.

**The test:** [EXTEND1, registration](../preregistrations/EXTEND1.md): every arm gets the same 10 examples and the same total of calculation, builds one language, and is scored on 20 new functions.
