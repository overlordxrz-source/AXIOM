# GATES1: logic formulas with self-made helpers (24 December 2026)
*Counts, exact, no learner. [Registered before](../../research/preregistrations/GATES1.md); [figures](n4.txt); code [n4.cpp](../../experiments/gates/n4.cpp), [n4pair.cpp](../../experiments/gates/n4pair.cpp), [kinds.py](../../experiments/gates/kinds.py). Status: [reviewed by a fresh agent](../../research/reviews/REVIEW_GATES1.md) with own code: every figure and the drop upheld; the general conclusion in the second half was wrong and is struck through.*

**Dropped for capability 3 by the rule fixed beforehand:** only 12 kinds of helper have at least two inputs (limit: 32), and 11 of them shorten something. Whoever tries them all side by side pays at most 12 times what someone pays who is told the right one, and only once per field.

|all 65,536 functions of four inputs|result|
|---|---|
|mean size without a helper|7.9 gates, largest 15 (parity; the known value)|
|shortened by at least one helper|99.9%|
|still shorter with the definition charged to that single function|85.8% (my forecast "under 20%" was wrong at this price). **Counted in words, each argument one word: 13.0%, all by xor** (reviewer)|
|best single helper for all functions|saves 5.0 gates per function; its 4 gates of definition are paid by the first one *on average* (on 55% of single functions)|
|the test "is f = g(h(some inputs), the others)?" names a helper that saves|8.5% (my forecast "at least half", given 45%, did not come true). **The test says little:** always answering "a and (b or c)" without looking does so for 99.85%, because on average 10.6 of the 12 helpers save (reviewer)|

**Limits.** The rule's first half could not fail: that there are 14 kinds in all is known on paper, so the gate taught little; the count should have come before the registration. One gate per use, whatever the number of inputs, is a cheap price: "a and b and c" as one gate is an abbreviation, no insight. So 85.8% overstates what helpers are worth. The number 12 does not depend on that price. Four inputs only; sizes, not the cost of finding formulas. Two programs agree on the case without a helper and on xor.
*Withdrawn from my notes the same hour:* "sharing a part saves at most one gate" (search summary of a preprint, arXiv 2603.08033). As summarised it is false: parity of three inputs takes 9 gates as a formula, 6 as a circuit. The paper itself was not read.

## What this shows beyond this world (corrected after review)
**What stands:** that the starting language cannot write the answer within a size is *never enough by itself.* Rivals must be allowed to define helpers too, and then blind trying pays at most 1/p times the told price (p: its share for the right helper), if success can be checked; only once per field if a failure also counts against a helper. p is set by the language we supply. With right/wrong answers and free calculation, experience can only improve an order. **With other questions, or with calculation charged, it can do more, and there capability 3 can be tested.**

**The reviewer's counterexample to my "in any world"** ([code](../../experiments/gates/review_gates1/toy.py)): the answer is 10 hidden bits; 10 of 1,000 instruments show them, the same ones throughout a field. At most 11 tests per problem: any order of answers 1.07%, any method without memory at most 1.2%, someone who knows the instruments 100%. With all practice charged and nothing told: 26,332 tests for 400 problems against 205,000. *Experience says what to ask, the problem answers.* Built for the purpose; it does not show that a natural world like this exists.

**What a usable test needs** (reviewer, accepted; now requirement 14): the total bill with practice and calculation; language and rivals frozen (blind definer, word-level editor, the same experience used only as an order, a fresh start with the same questions); the helper on the table, neither stored nor a small edit of something stored, and success gone without it *and*, separately, without the experience; a margin over every rival, fixed beforehand.

### The first version (withdrawn parts struck through)
Yesterday's note names three ways in which a representation can do more than a search order ([5b](../../research/foundations/H3/CARRIED_OVER.md)). The third was "the starting language cannot write the answer within the size allowed", and I recommended it as the deciding property in the handoff. **It does not decide anything once the rivals may define helpers too.** And they must be allowed to, otherwise the learner is simply given a larger language.
Let blind trying give the needed helper the share p of its budget. Then, once per field:
- **Short helper** (p not small): blind trying finds it for at most 1/p times the told price. No experience needed. This world: 1/12.
- **Long helper** (p tiny): blind trying fails, and so does everybody else, *unless* the missing bits come from somewhere: (i) from the problem, by questions that say more than right or wrong; (ii) from steps on the way that already pay; (iii) from experience.
- ~~Gains from (iii) alone are, counted in tries, always a better order over helpers. That is capability 2, one level up.~~ Only with right/wrong answers and free calculation. The list also forgot calculation (a helper can be short to write and dear to build), the statement of the problem, and what we supply.

**Consequence for our definition of capability 3** ([section 3](../../research/designs/CONSTRUCTING_KINDS.md)). Its point (b), "not reached by the best method without memory at the same budget", and the wish "not merely a better search order" ~~cannot both be met by counting tries, in *any* world. So looking for a world with that property was the wrong search. What can be tested is **where the bits of a new representation come from**, with the object itself on the table:~~ (wrong, see the counterexample; and the proposal below has no pass mark: blind trying of the 12 helpers meets it.)
1. ~~it was not stored, and taking it away makes the success vanish (as before);~~
2. ~~its bits are booked to three accounts: blind trying, answers from the problem, experience;~~
3. ~~rivals may define helpers as well, and edit stored ones word by word (requirement 13).~~
~~This changes a definition that serves the owner's question, so it is a proposal, not a decision.~~ Withdrawn; the definition of capability 3 stays as it is.
