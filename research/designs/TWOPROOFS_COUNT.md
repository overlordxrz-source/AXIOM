# TWOPROOFS: a count before any design. Draft, 1 January 2027, written before the data were seen. Nothing downloaded, nothing registered.
**Question (VC, first half; the open question FORESEEN_GROUPS):** where people have left two or more proofs of one theorem, does the set of things already proved decide which proof is cheapest, and how much is lost by always taking the same one?
Overlap: repeats the subject of GROUPS1 (needed facts shared between theorems) and, on paper, ONLINE, DETOUR and SHARED_WORK; new: real material with several ways for one question.
**Nearest tried:** [GROUPS1](../../results/GROUPS1/READING.md), different now: another library, and more than one proof per theorem; there every problem had one known proof, so no saving could be counted.

**Material:** Metamath's set.mm (public, 52 MB). Waits for the owner's yes to this download. [STAIRS_COUNT](STAIRS_COUNT.md) named it as a candidate on an earlier occasion; never used.

**What its documentation says, and why it matters** ([conventions](https://us.metamath.org/mpeuni/conventions.html), [labels](https://us.metamath.org/mpeuni/conventions-labels.html), read 1 January):
- "ALT" marks a less preferred proof of a theorem. The main proof is the one that needs fewer axioms; a shorter or clearer one that needs more becomes ALT. So the pairs are *chosen*: they lean towards "short but leaning on more" against "long but leaning on less". That favours finding a dependence on what is known. It is no sample of questions.
- "OLD" is a longer proof replaced by a shorter one and removed within a year: mostly polish, not a second way. Counted apart, never in the main figure.
- "ALTV" is another version of a statement, not another proof: left out.
- The pages do not say how many there are.

## Count, in this order; stop at the first miss
1. **Pairs.** Theorems with exactly the same statement and hypotheses (compared by program, not by name) and different proofs. Out: OLD, ALTV, pairs in which one proof just cites the other, pairs that share more than .8 of the facts they cite. **Go on only with 200 or more.**
2. **Prices.** Price of a proof when a set K is already proved: the steps of the proof itself plus the steps of every fact it needs, directly or through others, that is not in K. Each fact counted once. Circles (one proof resting on the other) are left out and reported.
3. **Room.** K = nothing; K = all earlier theorems; K = what one *other* part of the library needs (parts by the library's own chapters, 20 drawn beforehand). In how many pairs does the cheapest proof change with K, and what does always taking one proof cost beyond the best? **Go on only if it changes in at least a fifth of the pairs and the best fixed choice loses at least 5% of the summed price.**

If 1 or 3 misses: a line in the list, and the question rests. If both hold: registration with forecasts, half the chapters kept unseen, and as rivals "the proof with fewer own steps", "the one with fewer cited facts" and a count of cited facts already in K.

**Already foreseeable, so no finding:** that the cheapest proof *can* change with K follows from the prices by arithmetic. What is not known is how often and how much in proofs by people.

## Change of material, 1 January 2027, 17:30 GMT or so, before any data were seen
The owner has not answered about the download and asked to go on, so the count is made first on **Lean's core library (Init, Std), installed on this PC with Lean**. Nothing is downloaded. Overlap: the library was read before by X18, GROUPS1, LIVE1 and gate C (there "copies" were thrown out); new: the copies are the subject. Used material, so whatever comes out is exploratory. Metamath stays the better second collection, if the owner says yes.
- **Same statement:** the same expression up to names of bound variables and universe names, compared by Lean. Names of theorems are not looked at. Theorems that Lean makes by itself are left out; what such helpers cite counts for the theorem that uses them.
- **Different proofs, as above:** neither rests on the other, directly or through others; at most .8 of the cited facts shared (shared / all cited by either). If both cite nothing, they count as the same proof.
- **Prices, two ways that must agree:** (a) every fact still to be proved costs 1; (b) it costs the number of different sub-expressions in its proof. Programs wrote many of these proofs (simp, omega), so (b) is no human effort.
- **Parts:** the folders two levels deep (Init.Data.List, Std.Data.HashMap, ...). Of the parts with at least 50 theorems 20 are drawn (seed 1).
- One pair a statement: with three or more proofs, the two first in the library.
- **Stops unchanged:** at least 200 pairs; the cheapest proof changes in at least a fifth of them; the best fixed choice loses at least 5%, under (a) and under (b).
- **Forecasts:** 200 pairs .35; if so, changes in a fifth .5, loss of 5% .35.
