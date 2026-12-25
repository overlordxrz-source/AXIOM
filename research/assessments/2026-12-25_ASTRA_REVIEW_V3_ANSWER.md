# Answer to Astra's review of the package v3
*25 December 2026. Astra's text: [review](../external/astra_2026-12-25_v3/AXIOM-v3-outside-review.md). Every point was replayed and judged by a fresh agent: [check](../reviews/CHECK_ASTRA_25DEC_V3.md). The owner's decisions of the same day: [message](../directives/2026-12-25_YES_TO_OEIS_AND_CLOSING.md).*

**Numbers.** Both of Astra's programs give the same output here. All results on the loop count are confirmed, also by a separate recount: 1,708 of 5,894 loops need two helpers; 19 pairs leave 138; 19 groups leave 52; fourteen groups already leave only 93. No fault found.

**The five HRLR tests.** Of 18 points, 9 are right, 7 partly right, 2 were already in our text. All five tests were rewritten (third version), attacked again by two fresh agents on [logic](../reviews/REVIEW_HRLR_TESTS_V3_LOGIC.md) and [size](../reviews/REVIEW_HRLR_TESTS_V3_SIZE.md), and rewritten once more: [fourth version](hrlr/ASSESSMENT.md), section 5.
|test|taken over|
|---|---|
|T1|"Does the example add something to the dictionary?" is a reading of its own. The stop needs all three ways of handing over to fail. The sentence "then T3 cannot pass on solving" is withdrawn|
|T2|same length and way of writing; the blind rule "fewest shared words" counts as chance; a fifth of the questions have no true relative; the reader must be above chance|
|T3|A must also beat scrambled relations (C) and both hand-made codes joined; "not shown better" no longer counts as "equally good"; kinds of build never seen are reported apart|
|T4|a swap *within* one method is needed before anybody may say "structure". Not your exchange of two roles, though: that is a mere renaming, which the address is trained to ignore. One relation is turned round instead. A method label alone gets its own name|
|T5|single pieces with equal tries, and each piece with a wrong partner, are the rivals. Problems are no longer picked by result|

**Not taken over, with reasons.** *Balanced word overlap among true links (T2):* a far relative is defined by few shared words; balancing it away would test something else. *A reader for the hand-made code only (T3):* in the checker's model a poorer address with a reader beats a better one without, so every arm gets a reader or none does. *Crossing both pieces as a gate (T5):* it needs four checkable answers per problem, so problems made by us; it is reported for a sample instead.

**Found by the checker, missed by Astra and by us.** (1) Kinds of build, not problems, decide the size of T1: 20 kinds are far too few, about 120 are needed, with 8 problems each and (second round) four answers per problem. (2) Our sentence that the two demands of T3 "only rebuild" the hand-made code is false. (3) T2's verdict hangs on the size of the pool. (4) T3 never compared with handing over nothing. (5) Nobody had said who writes the dictionaries.

**Found in the second round.** T1 could pass because any list of the problem's quantities helps; T2 could say "no second space needed" when reader and address were equally poor; T3's gate in solving could hardly be passed even by a truly better address (15 points in finding times a relative worth 10 gives 1.5 points); nothing demanded that false links are rejected before HRLR is called supported. All repaired. **A third agent then attacked that version** ([review](../reviews/REVIEW_HRLR_TESTS_V4.md), twelve changes, taken over): three passes could still be earned by something useless, two of them because I had joined the two earlier reviews badly.

**The cheapest route.** Astra's 1 + 1/n is right against the sentence in the message to the owner, which had dropped a condition that [HYPOTHESES.md](../../HYPOTHESES.md) already contained. The exact condition is now [written down and proved](../foundations/H1/ATTAINED_OPTIMUM.md), and proved a second time by a [fresh agent](../reviews/REVIEW_ATTAINED_OPTIMUM.md): every question with a valid route has a cheapest one exactly when the step prices hold no endless descent; there are finitely many cheapest ones exactly when, besides, no step is free and no price is shared by infinitely many steps. The "if" halves are a known lemma of 1949.

**The loop field** is closed for the wipe test for good; its table stays as a [test bench](../../results/PAIRS1/BENCHMARK.md).

**OEIS.** Rule: [OEIS1](../preregistrations/OEIS1.md). Paused without a verdict: a safety filter stopped one judging agent; its cards still need a judge, so rule and partial counts are held back from you for now. Other sources: [SOURCES](hrlr/SOURCES.md), none found that fits. Astra's own example, triangulations of polygons, lies in a reserved field and is not used.
