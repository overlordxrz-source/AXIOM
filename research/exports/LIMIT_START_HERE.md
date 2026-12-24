# Start here: how much can a carried-over way of discovering save?
*Material for an outside reader, 24 December 2026. Everything needed is in this folder. You are asked to find errors, not to approve. Nothing here is claimed to be new.*

## 1. What the project asks
The project (AXIOM) asks whether knowledge gathered in one field can make discovery in later, unfamiliar fields cheaper and cheaper. Its owner separates **four capabilities**:
1. retrieving a known solution, 2. learning a better search order, 3. constructing, by itself, a representation it did not have before, 4. improving the mechanism that finds such representations. **3 and 4 are the aim.**

And **three forms of complementarity:** (1) different paths solve different problems; (2) different paths hold partial information that, combined, solves problems neither solves; (3) combining them yields a reusable representation that helps on unfamiliar problems.

This folder is about one theoretical piece: a system's stored contents are wiped, only its *improved way of discovering* is kept, and it enters a new field. How much can that save, and what does the answer say about capabilities 2 and 3?

## 2. Definitions
- **Field:** a sequence of problems with solutions S_1, S_2, …, S_n. **Try:** propose one candidate and hear right or wrong.
- **Way of discovering M:** a program that turns the history of this field into probabilities for the next solution, M(S_k | history). ℓ(M) is its length in bits in a fixed language where no program is the beginning of another.
- **Surprise** of a solution under M: log₂ 1/M(S_k | history).
- **Newcomer:** knows the language, not M. It weighs every M′ with 2^(−ℓ(M′)) and updates by Bayes' rule.
- **Budget B:** the number of tries allowed per problem.
- **Shown / own finds only:** after each problem the newcomer is told the solution / it knows a solution only if it found it.

## 3. Statements and proofs
**S1. Tries and information** (Wyner 1972 and Massey 1994 in substance). For any order chosen from knowledge K, with S one of N candidates and T the number of tries: H(S|K) − log₂(1 + ln N) ≤ E[log₂ T], and the order by probability reaches E[log₂ T] ≤ H(S|K).
*Proof.* Given K, T and S determine each other, so H(T|K) = H(S|K). With q(t) = 1/(t·h), h = 1 + 1/2 + … + 1/N ≤ 1 + ln N: H(T|K) ≤ E[log₂ T] + log₂ h. For the second part, the candidate at place t has probability at most 1/t. ∎
*Scope.* This is about the mean of log₂ T (typical tries). The mean of T itself, the bill, can move by far more or far less than the bits say: with one candidate at probability .999 and a million others sharing the rest, knowing S is worth .031 bits, and the mean number of tries falls from 501 to 1.

**S2. The information limit, solutions shown.** For every sequence S_1 … S_n: Σ surprise(newcomer) − Σ surprise(M) ≤ ℓ(M).
*Proof.* The weights 2^(−ℓ(M′)) add up to at most 1 (Kraft). The mixture gives the sequence at least 2^(−ℓ(M)) · M(S_1 … S_n). Take logarithms. ∎

**S3. The same limit when only own finds count, in the form that survives.** Let O_k be what the newcomer observes on problem k (a solution found, or "not among the candidates I tried"). For the newcomer's own policy: Σ log₂ 1/P_new(O_k | O_<k) − Σ log₂ 1/P_M(O_k | O_<k) ≤ ℓ(M).
*Proof.* As S2: which candidates are tried is a function of the history, the same under both, and cancels. ∎
**But S3 says nothing about the solutions the newcomer did not find, and so nothing about how many problems are solved.** A miss says very little. Simulated ([code](../../experiments/ladder/unseen.py), [output](../../results/LADDER/unseen.txt)): 90 ways (6.5 bits), 720 candidates per way, 400 problems. At 72 / 360 / 720 / 7,200 tries per problem a newcomer who sees only its own finds solves 7.5 / 139 / 354 / 396 of the 400, with M 40 / 200 / 400 / 400. Counted over all solutions, found or not, the surprise saved is then 2,128 / 800 / 271 / 29 bits, against 6.5 if solutions are shown: no paradox, about the same 6.5 bits are paid again on every problem until the first find. The lead on *observations* never exceeds 6.492 bits ([check](../../results/LADDER/observed.txt); this only tests a proved identity). M is judged here on the *newcomer's* path, not on its own; that is why S3 does not limit the number of problems solved.
*Until 24 December S2 was stated in the project without this condition. The first review had passed it.*

**S4. How long the newcomer may lag.** Let M solve each problem of the field, from an empty history and within the budget B, with probability at least q, independently for each problem. A newcomer that on each problem draws a way M′ with probability 2^(−ℓ(M′)) and spends the whole budget on it finds its first solution after at most 2^ℓ(M)/q problems on average.
*Proof.* On each problem M is drawn with probability 2^(−ℓ(M)) and then succeeds with probability at least q. ∎
**And no newcomer can be much faster, in a simple case.** Let there be N ways, equally likely, each with V equally likely candidates of its own, and let the statement of a problem say nothing about the way; q = B/V. Then every newcomer needs, averaged over the ways, at least N/(2q) problems until its first find.
*Proof.* Until the first find every reply is "wrong", so the tries follow a fixed plan (given the random numbers), and each planned try is right with probability 1/(N·V). The chance of a find within n problems is at most nq/N; add up 1 − nq/N over n from 0 to N/q. ∎
*Scope.* The first solution is not yet the way itself: recognising it can take far longer. The lower limit is for equally likely ways with separate candidates; a general one is open.

**S5. The limit in computing** (Levin's search). If solutions can be checked, a newcomer that runs every M′ with the share 2^(−ℓ(M′)) of the time finds a solution in at most 2^ℓ(M) times the time M needs, switching aside. M must list its candidates, checks are included, and each way runs on its own history.
So in a shared language nothing is ever strictly *unavailable*. "Previously unavailable" has to mean: beyond the budget before, within it afterwards.

**S6. Where search order and representation cannot be told apart.** If the only access to a problem is "test a candidate, hear right or wrong", and computing between tests is free, then, for one problem at a time, every solver, however it represents things inside, is an order of candidates (which may depend on the problem's statement, on earlier knowledge and on random numbers).
*Proof.* Until the first success every reply is "wrong". The next candidate therefore depends only on the things named and on the number of tests made. ∎
**Consequence.** S1 and the lower limit in S4 assume such a world; S2 and S3 hold beyond it, but they measure surprise only, not computing. In such a world, counting tries can never show capability 3 as distinct from capability 2. A representation can do more than an order only if (a) there are other questions than "is this candidate right?", for example about a whole set of candidates, or (b) computing is charged and the description makes it cheaper, or (c) the new description contains candidates that the old language cannot write, at all or within the allowed size. S5 charges computing and so belongs to (b). (c) needs a restricted language; in a language that can write every program it falls back to (b).

**S7. What foresight can be worth.** k stores of knowledge each propose an order. A signal φ seen beforehand saves on average at most I(J; φ) ≤ log₂ k doublings of tries, where J is the store that ends the search *when the shares of tries are the best ones given φ*. (Not simply "the store that is faster": with that reading the statement is false, [counterexample](../../results/LADDER/after_review2.txt), item 3.) For "memory or none" at most a factor of two over running both. Proof in [WILL_MEMORY_HELP](../ideas/WILL_MEMORY_HELP.md), section 1.

**S8. When combining can work at all.** A combiner exists exactly if the sources' internal states together determine the answer. Combining only their *final answers*, by a rule that treats all answers alike, cannot solve a problem every source fails if answers have no parts, except by elimination or by guessing among the answers nobody proposed. Proofs: [I2_I3_THEORY](../ideas/I2_I3_THEORY.md), Propositions 3 to 5.

## 4. What each statement rests on
|assumption|used in|if it fails|
|---|---|---|
|newcomer has the same language|S2 to S5|no limit at all; with a translator of c bits, ℓ + c|
|newcomer is shown every solution|S2|only S3 is left; S4 says how long a newcomer waits for its first solution|
|mixing over all ways costs nothing|S2, S3|S5: up to a factor 2^ℓ in computing|
|right or wrong about one candidate is the only reply, computing is free|S1, S6, the lower limit in S4|the limit is about the wrong thing; see (a) to (c)|
|solutions can be checked|S5|no such search|
|"saving" means surprise (typical tries)|S1, S2|total tries can differ by any amount|
|M is fixed during the field|S2|a kept part that grows: ℓ is its length at the end|

## 5. What was measured, and how firm it is
|finding|status|
|---|---|
|LIVE2: replacing the best word order by the learner's memory|**dropped** by the rule fixed beforehand; reviewed|
|LIVE2, pairs: memory + cosine closes .87 more per 100 [.38, 1.35] than the best two word orders (strict .58 [.10, 1.00])|**exploratory,** seen afterwards; form 1 only. No order without memory was tried that is as strong as cosine and as different from it. Capability 1 or 2, not 3|
|Small machines that never stop: a supplied rule (group places by the machine's reaction) proves 250 of 342 leftovers|checked with a second program; the rule was *supplied*, so this is not capability 3|
|Two failing descriptions combined (form 2)|**not shown.** First reported as negative with a faulty control: the random partner's products were more than twice as large. At equal size: +23.4 per 100 [12.9, 31.8] over random partners on 167 machines not selected against the pair, +1.5 [−2.1, 5.2] on the 228 hard ones. ~~But asking more of *one* source does at least as well~~ (withdrawn later on 24 December: that source was larger; at similar size undecided): on those 167, pair 93, one source asked at two places 125; for a second pair on 96 machines 62 (random partners 39) against 71 at equal size. Looked at afterwards|
|Descriptions that worked on other machines|prove 241 of 508 cases within 10,000 moves, fresh random ones 189 (+10.2 per 100 [5.5, 15.0]); at 100,000 moves the lead is 3.7 (the reviewer's own run finds none there); learning not earned back. Capability 1 or 2|
|**Random** descriptions at equal cost, on the 254 hardest|about as good as the supplied rule as it was run, with room for 200 classes (177 against 173; ratio 1.02 [.96, 1.09]); with room for 1,000 classes the rule is better, 208 against 187 (looked at afterwards). By a stop rule fixed beforehand no learner is built in this world. 5 of the 342 leftovers do stop; no method ever "proved" one of them; the other 337 never stop (they pass the proven maximum of 47,176,870 steps)|
|Form 3, capabilities 3 and 4|**never shown here**|

## 6. Questions for you
1. Is S2 right, is its condition complete, and is S3 the right repair? Can the lower limit in S4 be made general (unequal weights, overlapping candidates, learning from misses), and what is the right statement for *recognising the way*, not only for the first find?
2. What exactly connects bits saved to computing saved? S1 speaks of typical tries, S5 of a worst factor. Is there a useful statement in between, for total cost under a budget?
3. Is S6 right, and is its consequence fair? Are (a) to (c) complete? Which of them is the most promising place to test capability 3?
4. Does S5 make "a previously unavailable representation" a matter of budget only? Is there a stricter meaning that can still be tested?
5. A system whose kept part grows without limit escapes the bounded saving. Is there a known result for how fast ℓ must grow for discovery to become *progressively* cheaper?
6. Is the [outline of a fresh test](../designs/COMPLEMENTARITY_CONFIRMATION.md) for forms 1 and 2 fair to both sides? What is missing?
7. Which published results already contain S2 to S6? We know of: Solomonoff and Levin; Schmidhuber's OOPS (2004); Mahmud and Ray (2007); no-free-lunch theorems; bandit problems with one-sided feedback. We have not checked them all.

Please separate: proved, standard, your judgement, and guesses.

## 7. Reading order
1. [CARRIED_OVER.md](../foundations/H3/CARRIED_OVER.md), the note itself, with withdrawn sentences struck through, and its [first review](../reviews/REVIEW_CARRIED_OVER.md); then the [second review](../reviews/REVIEW_LIMIT_AND_RANDOM.md), which covers the additions of 24 December and an earlier version of this page. Its corrections are worked in and its main new figures [recomputed](../../results/LADDER/after_review2.txt); the corrected wording itself has not been reviewed again.
2. [COST_OF_EXPERIENCE.md](../foundations/H3/COST_OF_EXPERIENCE.md), [WILL_MEMORY_HELP.md](../ideas/WILL_MEMORY_HELP.md), [I2_I3_THEORY.md](../ideas/I2_I3_THEORY.md): definitions and proofs behind S1, S7, S8.
3. [CONSTRUCTING_KINDS.md](../designs/CONSTRUCTING_KINDS.md) and its [review](../reviews/REVIEW_NEVER_AND_KINDS.md); [READING_RUNGS.md](../../results/NEVER/READING_RUNGS.md): the small machines.
4. [LIVE2.md](../../experiments/loop3/LIVE2.md), its [review](../reviews/REVIEW_LIVE2_RESULT.md), the [pair figures](../../results/LOOP3/live2/union_diagnostic.txt).

## 8. Run the checks
Needs Python 3 with numpy and a C/C++ compiler (`cc`, `c++`). From the top folder:

```
python3 run_checks.py
```

It rebuilds the small programs and compares the results of S2 to S4, S7 and the random descriptions with the stored outputs (`quick` leaves out the random descriptions, about four minutes). The other counts have code and stored outputs here, but are not part of this run: `rungs.py`, `synth.py`, `pairs2.py`, `pairs3.py`, `redraw.py`, `roomier.py`. **LIVE2 cannot be rerun from here:** its library and engine are not included, and by the project's rules it is not to be rerun.
