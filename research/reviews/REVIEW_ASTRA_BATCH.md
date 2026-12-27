# Astra's note "When can one problem pay for another?" checked (27 December 2026, 12:28 to 12:31, by the primary session, which did not write it)
Subject: [AXIOM-batch.pdf](../external/astra_2026-12-27/AXIOM-batch.pdf), nine pages. Astra's programs were **not opened**; own program from the text of the paper: [check_batch.py](../../experiments/batch/check_batch.py), [log](../../results/BATCH/check.txt).

**Verdict: holds as stated, inside its model.** Every proof was read step by step and no gap was found (reading by one agent, not a referee). Every number tried comes out the same.

|what|how checked|outcome|
|---|---|---|
|7 alone, 14 for two without anything shared, 10 if the first is finished first, 8 together (r = 3); 6, 2 and 48 best plans for 1, 2 and 3 problems|all sets of readings, rank of the bought rows|same|
|same family, r = 2 (1 to 3 problems) and r = 4 (1 and 2)|same|same|
|"neither part works alone"; one more reading after the finished first problem is not enough|same|holds|
|cost n·c + β and the counting formula from L = (m over c) on|40 made-up finite systems with 3 tests, at the threshold and one above, every plan on every possible world|80 of 80 the same|
|lamp model, 3 and 4 tests: costs and counts|own counting; 3 tests also world by world for 1 to 3 problems (6 readings and 6 plans against 7 and 27, [log](../../results/BATCH/three_lamps.txt))|same|
|proofs of Lemma 1, Prop. 2, Thm 3, Prop. 4, Thm 5, Prop. 6, Thm 7, Thm 8|read; Thm 3's bound on the number of types, the role of independent private rows in Prop. 6 and the rank count in Thm 7 redone by hand|no fault found|

Not checked: more than 4 tests in the general theorem, the growth law, adaptive plans (argument read only), r above 4.

**Three limits to say aloud whenever it is quoted.**
1. Only readings are counted. *That* the two problems share the offsets is told to the solver; finding it is free in the count.
2. Against finishing the first problem first, the saving is r - 1 readings and does not grow with the number of problems: for two problems 10 to 8, never more than a third in this family (3r + 1 against 2r + 2); for ten problems 34 to 32.
3. The family is built so that the parts fit. It shows that such cases exist, not that they are common.

**Known outside** (three searches with general words, no paper read): that problems *without* anything in common cannot be solved together more cheaply is proved for question-asking models ([direct sum](https://arxiv.org/abs/1004.0105)); that two parties each hold what the other lacks is the core of [index coding](https://www.ee.technion.ac.il/people/zivby/papers/indexing/indexing.full.pdf). The exact statement here was not found, which is a fact about three searches.

## What it means for AXIOM
- **VC, second half:** page 4 gives two worlds in which every single problem looks exactly alike, readings and answers included, and yet the best way of solving three together differs in cost and in number. What decides lies *between* the problems (which unknown they share) and cannot be seen by looking at each one alone. That is a proved case of "same look, other build, other best way", in a constructed world and not across real fields.
- **A fault in our own design:** SHELF1, SHELF2, WAY1 and HOLE1 put only *finished* things on the shelf. Theorem 8 says that this throws something away: two unfinished problems can be worth more to each other than a finished one is to the next. **A shelf should also hold open problems, with what each one lacks.**
- **Nearest tried:** two failing descriptions combined (small machines, I-2: +23 per 100 on one set, nothing on the hard one); CHAIN1 (two notes needed).
- **Test that follows (idea, nothing registered):** a pile of half-solved problems from different trades, each lacking one thing; a few of them hold what another lacks. Does the inner step find the pairs, against shared words and lot, and does the solver then finish both? Finding is charged. Misleading partners (lack fits, value does not carry over) belong in it.
