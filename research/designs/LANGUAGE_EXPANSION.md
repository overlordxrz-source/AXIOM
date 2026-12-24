# Can a system notice that its language is too small, and extend it usefully?
*24 December 2026. Asked for by the owner ([message](../directives/2026-12-24_LANGUAGE_EXPANSION.md)). Definitions, paper results, one proposed run. Status: with a reviewer, nothing run except the growth counts.*
**Earlier work here:** [X8](../../results/X8/RUN_READING.md) (stored fragments made search 1.5 to 1.7 times dearer), [X9 prior art](../prior_art/X9_HIGHER_ORDER_LIBRARIES.md) (its open points 1, 2 and 4 are this question), [GATES1](../../results/GATES/READING.md) (rivals may define helpers too), [MAPS1](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md) (a word-level editor beat the learner), [KEYS](../../results/ASK/READING.md).
**In print** (search summaries only, no novelty claimed): proving that a language cannot express something from finitely many examples ([Hu and others 2019](https://arxiv.org/abs/1905.05800), [2020](https://arxiv.org/abs/2004.00878)); when a new predicate helps (Stahl 1995); on finite sets, what a set of operations can build is fixed by the relations it preserves; library learning by compression ([DreamCoder](https://arxiv.org/abs/2006.08381), [Stitch](https://arxiv.org/abs/2211.16605)); merging equal programs is standard.

## 1. Three causes of failure, and what can be shown about each
A language = basic words plus ways to combine them. Its *reach* = everything it can build at any length.
|cause|what can be shown|how|
|---|---|---|
|**Inexpressible:** the answer is outside the reach|**provable,** often from a few solved cases|compute all answer patterns on those cases until nothing new appears. If the right pattern is missing, no search will ever find it|
|**Too long:** inside the reach, beyond the size searched|only by finding it. Otherwise: "nothing up to n words"|search on|
|**No structure**|**never provable,** only "nothing found at this budget"|–|
|(*structure exists*)|supported, with a known error rate|a rule found on m cases predicts others. Chance of a lucky fit ≤ (number of patterns tried) / (number of all patterns on m cases)|

**The trap.** Pure noise is inexpressible too. The certificate says "this language will never do it", not "an extension will help". Only predicting *new* tasks with the extension shows that.

## 2. Paper results in the smallest world with all three causes
**World.** Functions f of one name u, values 0 to 30, calculation modulo 31. A question asks f at one place. Base words: u, the 31 numbers, +.
1. **The reach of the base language is exactly the 961 lines.** Full saturation: 239,506 combinations, longest line 61 words ([count](../../results/EXTEND/grow.txt)). Three solved cases expose a function that breaks equal differences; a random table slips through with chance 1/31, at four cases 1/961.
2. **Compression, simplification, helpers and edits never leave the reach.** A helper defined by old words is an abbreviation: everything written with it can be written out. So on an inexpressible task all of these fail at *any* budget. *Consequence for fairness:* every rival must be given the same extra move, "add an unknown word".
3. **One new word cures it completely, whichever it is.** *Claim:* u, the numbers, + and any one table g that is not a line build *every* function. *Proof.* Subtraction is adding 30 times. g is a polynomial of degree d with 2 ≤ d ≤ 30. g(u+1) − g(u) has degree d−1, because d is not 0 modulo 31. Repeat down to degree 2, subtract the line, divide by the leading number: u². Then x·y = ((x+y)² − x² − y²)/2, and with + and × every polynomial, so every function. ∎
   **So "too small in principle" is cheap to cure, even by a random word. What decides whether an extension is worth anything is only how *short* it makes the tasks to come.** Possibility 2 is therefore where the substance is.
4. **What a further word costs.** With equal functions merged:
|combinations up to n words|n = 7|8|9|10|
|---|---|---|---|---|
|one unknown word|9,660|51,831|170,642|531,451|
|two unknown words|27,821|161,473|781,101|3,515,723|
   A helper that saves one word pays never or barely; one that saves two words at 9 words pays if at least 81% of the tasks use it, and from about 45% if it runs beside plain search with the best split ([table](../../results/EXTEND/crossover.txt)). This is X8's effect, now as a number: breadth is paid on every task, depth is gained only where the helper is used.
5. **Growth of the gain.** A helper that uses its argument once shortens an expression by at most a constant factor. One that uses it twice can shorten nested expressions exponentially (h(h(h(u))) written out doubles each time). So helpers that *repeat* their argument are the ones that change complexity.

## 3. The owner's three possibilities
1. **Useful compositions:** abbreviations. They change cost, never reach. Pay only above the shares in point 4.
2. **New abstractions that change complexity:** (a) a new *word* from outside the reach, taken from the answers of a failed task; (b) a helper that repeats its argument.
3. **Improving the mechanism that finds them.** *Ceiling:* it cannot save more than the share of the bill that goes into finding abstractions. Choosing among k mechanisms saves at most a factor k over running all. In this round only that share is measured.

## 4. Proposed run: EXTEND1 (a calibration in a made world)
**Field:** 30 tasks in random order. A secret table φ (random, not a line) and a secret helper h(x), a random expression of 4 to 6 words over φ, +, numbers and x with x used at least twice. A share q of the tasks is a random expression of 3 to 5 words in u, numbers, +, φ, h that uses h; the rest are random expressions of 5 to 8 words without h that use φ. *Never told:* φ, h, the expressions.
**Two control fields:** *noise* (30 independent random tables); *too long* (30 lines with many words, no φ).
**Each task:** ask places in random order. After each answer from the fourth on, look for the shortest expression that fits; accept it when the chance of a lucky fit is below 1 in 1,000, then predict the other places. A wrong prediction counts as failure, charged as all 31 questions. No fit up to the cap of combinations: ask all 31.
**New word (every arm):** the full table of a failed task. *First* = the first one; *best* = of the first five failures, the one with which most of the other four are found (search charged).
**Arms, all with merged search by size:**
|arm|what it adds after the new word|
|---|---|
|ask|nothing; 31 questions per task|
|longer search|no new word, more combinations|
|blind word|a random table instead of a failed task|
|word|nothing more|
|store all|every solved function becomes a word|
|compress|the one-place helper that shortens all solved expressions most, definition charged (Stitch's objective, own version)|
|cost|the helper that would have saved most combinations on the solved tasks (recounted, charged)|
|random helper|a random part of a solved expression|
|editor|before searching: every solved expression with any one place, then any two places, replaced by anything of up to 3 words|
|mixture|*word* and *cost* side by side|
|told|φ and h given|
**Bill:** questions and combinations separately, everything included (failures, choosing the word, finding helpers). Main number: the *price* at which each arm breaks even with *ask* and with *word*.
**Dial:** q = 0, .25, .5, .75, 1. **Reported:** where the lead changes, not a win at one q.
**Open questions the paper does not settle:** is a failed task's table a good word, although it is φ wrapped in something? Do *compress* and *cost* find h, or something as good? Does either beat *store all* and *editor* anywhere?
**Stop rule, fixed before the run:** helpers found by the system are dropped here if neither *compress* nor *cost* needs fewer combinations than *word*, *store all* and *editor* (whole intervals, 100 fields) at any q. Not enlarged until it passes.
**What a pass would mean:** a system *can* form a useful helper in a world built to allow it. Nothing about nature, HRLR as an architecture, or the Vagalinski Conjecture; those keep their own tests.
**Existing tools:** Stitch and DreamCoder are not on this Mac. Using the real ones needs a download, so the owner's yes.
