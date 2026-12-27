# When is a clue worth more in company? (27 December 2026, 17:20)
Question from Astra, passed on by the owner: clues of which none gives the answer alone and which give it together; when is it worth looking for them, everything counted? Derived by the primary session, checked by counting and by draws ([programs](../../../experiments/skip/joint.py), [outputs](../../../results/JOINT/)). **NOT REVIEWED.** Extends [by parts](../../ideas/2026-12-27_HIDDEN_SPACE_BY_PARTS.md), which assumed that each part can be checked alone. Nearest here: F003 (nothing below k values in view tells anything), I-2 ([theory](../../ideas/I2_I3_THEORY.md), Proposition 3: *whether* parts suffice), BOXES and CHAIN1 (two notes were combined only after a hint). New here: the price.

**In one sentence:** as long as clues speak about the *answer* and answers can be checked, company never makes a clue worth more; real teamwork needs clues about something *in between*, and then it is worth searching only if one can see what that something is.

## 1. Clues about the answer: company never helps
One of N answers is true, with any chances p; checking answer i costs c_i; checks go on until the true one is met. A clue is a rule that sorts the answers into groups and tells the group of the true one. Worth of a set of clues = expected price saved.

**Theorem 1.** *The worth of a clue never grows when other clues are already known. What is worth nothing alone is worth nothing in any company.*
*Proof.* In a group the best order is by p/c, and it is best for every two answers at once: of i and j the one behind pays for the one before. So the price is sum p_i c_i + sum over pairs still in one group of min(p_i c_j, p_j c_i). A clue saves exactly the weights of the pairs it separates. Clues together save the weights of the union of their pairs, and a union grows less, the more is already in it.
*Checked:* 10,062 pairs and 45,604 triples of clues, up to 5 answers, uneven chances and prices, every order tried: 0 exceptions, 0 wrong formula values.

**The example (1 or 2; 2 or 3; so 2).** Three equal answers cost 2 checks, one clue brings this to 1.5, both to 1: each saves half a check, first or second. The clues *identify* together, but neither waits for the other.
**The only surplus: certainty.** If the last answer left needs no check, two clues can save more than the sum, but with equal prices by at most the price of *one* check (largest found: .85).
**Consequence:** in this world one may take clues one by one, always the best next one; for such sums greedy choice is known to reach at least 63% of the best possible.

## 2. Clues about something in between
Let u be a quantity that is not the answer. Clue A tells y + u, clue B tells u (both going round in a circle of N). **Alone each is worth exactly nothing, together everything** (N = 6: 3.5, 3.5, 3.5, 1 checks). Theorem 1 fails because a check tests y, not u. I call u the **hinge**.
1. **Judging each note by itself is then blind.** If a note alone says nothing about the answer, no score of "how far does this bring me" can order the notes better than lot. What *can* be seen alone is what a note is **about** (it ties y to u). Being about the thing and narrowing the answer are different; a finder for joint clues must rank by the first.
2. **"Is this note right?" is itself such a clue:** worth nothing without the note. And with one note it is worth nothing even *with* the note, if the answer can be checked at once (2.25 checks either way): one simply tries the note's answer first.

## 3. What the search costs
N equally likely answers, a check costs v, a look at a note l, joining two notes j. The shelf holds m notes of each of two sorts. The finder lets a wrong pair through with share e (a visible hinge with U values: e = 1/U; nothing visible: e = 1). A wrong pair names an answer by lot. T topics of each sort exist in the world, so the right pair is on the shelf with chance h = (m/T)^2. Then, while e·m^2 is below N, about

**gain = h·v·(N - e·m^2)/2 - 2·m·l - j·e·m^2·(1 - h/2)**

(by lot: agrees within the error in all such cases, [log](../../../results/JOINT/window.txt)). Wrong pairs lose only looks and joins, not checks, because a refused answer need not be tried again. It follows:
- **(a) Too many wrong pairs.** Nothing visible: joining stops paying when m^2 comes near N. 1,000 answers: 32 notes of each sort make as many pairs as there are answers; then even the best order of all joins needs 241 checks instead of 500, with 100 notes 412, with 316 notes 472.
- **(b) Too few notes.** The right pair is there with chance (m/T)^2, but looks cost 2ml. So a shelf pays only from **m = 4·l·T^2/(v·N)** on. *Below that the notes lose, above it each further one is worth more than the one before.* (T = 100, look .5: 5 notes -4, 20 notes 0, 50 notes +72, 100 notes +352.)
- **(c) So there is a window** between the two, and it is empty if the finder is too coarse: T = 300, e = .1: a loss at every size; e = .001: +396 at 300 notes.
- **(d) Reading once, using often** divides l by the number of problems, so it lowers the border in (b); it does nothing for (a).

**Chains.** k notes must follow one another, m candidates at each step, wrong next notes let through with share e. Wrong chains to be tried at the end: sum of (e·m)^s for s = 1 to k. **If e·m is below 1 this stays small at any length; above 1 it explodes** (k = 8: 5 at e·m = .9, 510 at 2, 488,000 at 5). If every step can be checked by itself: only k·e·m. *So a soup of m notes can be searched deeply only if the finder leaves less than one wrong continuation for each note, or if the steps can be checked one by one.*

## 4. Many concepts: the worth of a link jumps
Things can be known or not; a note of the kind "if a and b are known, so is c" is useful only when both are. A share s is known at the start, c notes fall on each thing by lot. The share known in the end is the smallest solution of x = 1 - (1 - s)·exp(-c·x^2).
**With s = 5% nearly nothing happens up to 5.4 notes for each thing (10% known), then 99.6% are known at once** (200,000 things by lot: 9.5% at 5.3 notes, 99.6% at 5.5). With notes that need only one known thing there is no such jump. It vanishes when more than 1 - sqrt(e)/2 = 17.6% are known from the start.
So the same note is worth almost nothing in a poor shelf, a great deal just before the jump, and almost nothing after it. *Its worth cannot be read off the note.*

## 5. Known and not
Known: when pieces of information complement or replace each other ([Börgers, Hernando-Veciana, Krähmer](https://mpra.ub.uni-muenchen.de/29124/), whose example is the forecast and the forecaster's record; [informational substitutes](https://ar5iv.arxiv.org/html/1703.08636)); the pair weights for guessing ([a max-cut form](https://arxiv.org/pdf/1703.01672)); the jump with its constant 1 - sqrt(e)/2 ([Moore, Istrate, Demopoulos, Vardi](https://arxiv.org/abs/math/0505032)). Read as search summaries only. The branching border e·m = 1 and the pair count are textbook. **Not found in one search, novelty unconfirmed:** Theorem 1 as a statement about checked answers, the border 4lT^2/(vN), the window.

## 6. What it means
- **HRLR.** *Likeness to the problem* is the right score for single clues and is blind for joint ones. For joint ones the hidden space must show what quantity a note is about and what is still open, and it must be sharp: a finder at .9 is a hinge with ten values and stretches the shelf only about threefold in each sort. THREE1's .86 to .92 (measured on single notes, not pairs) would not do for thousands.
- **VC.** Which way is best depends on this build: *one by one, best next* if the clues speak about the answer, *collect first, join by hinge* if they speak about what lies between. Two problems can have the same single-clue values and different best ways.
- **Before the Ding.** Section 4 is a world in which nothing seems to happen and then all does, without any change in how one learns. A possible rival explanation, nothing more.
- **Limits.** Equal chances in 3; wrong pairs name answers by lot; true notes only (misleading ones enter through e); one hinge; nothing here was tried on language or on natural notes.
