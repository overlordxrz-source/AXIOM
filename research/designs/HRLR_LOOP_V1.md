# The smallest complete HRLR loop: a design (22 December 2026)
**WITHDRAWN 23 December 2026 after [independent review](../reviews/REVIEW_LOOP_DESIGN.md) (verdict: revise, do not run gate L-a). Replaced by [version 3](HRLR_LOOP_V3.md). Reasons: (1) the rule named below as the claim under test is false as stated: min, max, and, or can move inputs as well as any other operation, and in physics plus and times obey the same laws while one pays 74% of the time and the other 2%; (2) learned from laws, it would still be a frequency under a condition, on a supplied list of laws; (3) the saving possible from a better order of tests is about 8% of the physics bill at equal success, not "a factor of a few"; test calls were overestimated 8 to 18 times; (4) one memory dummy was the treatment itself, and several table entries went beyond their sources. All exact replacements are in the review, section A10. The text below is kept as it was.**

**Design only, second version, not independently reviewed. Nothing here is built or registered, and no compute is requested.** *The first version (commit 93d30f9) supplied the very relation it claimed to test; corrected the same evening, marked below.* Written for the owner's [directive of 22 December, point 3](../directives/2026-12-22_ROADMAP_APPROVED.md). Terms: *problem* = one unknown function to be found; *world* = a field with its own values and basic operations; *reduction* = a change of variables after which less remains to be found; *bill* = everything spent, in basic operations.

## The question, and the substitute questions it must not turn into
**Does experience lower the total bill for genuinely unfamiliar problems, again and again, when acquiring, organising, searching and checking that experience are all charged?**
Not: does memory help on variants of old problems (yes, cheaply: X6, X12); does a learner find laws in tables ([L1](../../results/LOOP/L1_L2_READING.md): once the useful laws are known, links add nothing to frequencies); do links help in one list ([X17 gate A](../../results/X17/gateA/READING.md): not shown).

## What the counts say the loop must look like
|count|result|consequence|
|---|---|---|
|X17 gate A|on physics formulas a supplied change of representation shortens the description by about 14 bits, frequencies by 4 (3 times fewer tries in the typical case); links and parts nothing shown|**the thing to be learned is the change of representation,** not a store of answers or links|
|[L2](../../results/LOOP/l2.txt)|power laws apply in 74% of formulas, joint rescalings in 42%, sums and differences in 8%. They are *met* after 1, 2 and 8 solved formulas in the median (95%: 3, 6, 31)|these three kinds, defined by hand, are usually met early inside one world. ~~Then the curve must go flat, whatever the learner.~~ *Whether use of them saturates was not measured.* Early progress in one world can therefore be a one-time gain, so "progressively" must also be tested by **changing the world**|
|[T3, T4](../assessments/2026-12-22_TRANSFER_CORRECTION.md)|in one toy: for variants the winner with most slack is about as good as the best record, for fresh problems the best record wins from about three problems on, and is the strategy fitted to the average weights; experience harms when the world reverses|the loop must be able to notice which case it is in, and to unlearn|
|[Result 2](../foundations/H3/COST_OF_EXPERIENCE.md)|running memory and no memory side by side never costs more than twice|always do so|

## The world and the problem
**Given:** a function that can be asked (values in, value out), its number of inputs, and the world's basic operations *under opaque names* (3 to 6 two-place operations and a few one-place ones, callable at a price). **Wanted:** a program made of these operations that agrees with the function on fresh inputs, including inputs outside the range used for finding it. **Paid for:** every call of the function or of an operation, in finding, testing, checking and in learning from the past.

|world|values, operations|source of problems|status|
|---|---|---|---|
|1 physics|numbers; plus, times, power, sin, exp, …|the published list, 41 to 43 structures|in the repository|
|2 bits|words of 8 to 16 bits; and, or, xor, plus, shift|known bit tricks, written down by a second agent blind to the learner|no download needed. The one public list I found (SyGuS benchmarks) states no licence and has some 20 to 30 distinct tasks|
|3 remainders|numbers mod n; plus, times|check digits, calendars, codes, as 2|to be written, sealed and stamped|
|4 graded values|0 to 1; max, min, bounded sums|as 2|to be written, sealed and stamped|
|made-up worlds, many|operations transported by a hidden relabelling, for example velocity addition for plus|generated|**controls only, never evidence**|

*Why these are one test:* in each world some inputs can be moved by an operation (x → x∘λ) so that the answer moves in a simple way or not at all. In physics that is scaling and shifting, in bits a xor mask. The **contents** differ completely; the **relation** "input moved by one operation, answer moved by another" is the same. ~~Whether a learner carries this relation over, and whether that pays, is the conjecture in a form that can fail.~~ *Corrected: the loop below is **given** this form of test, so carrying it over proves nothing.*

**What can be carried between worlds, stated openly**
|carried|is it more than a frequency?|role|
|---|---|---|
|how many inputs a useful test moves, which kind of answer movement, in which order|**no**|control arm "counts carried over"|
|**which operations are worth moving by, judged by the laws they obey.** Operations have no names here, so a learner cannot carry "plus pays". ~~It can carry "operations that can be undone, and whose order does not matter, pay as movers; those that forget (max, and, or) do not", or a law linking two operations~~ *(false, see the top)*|**yes: it links a property of an operation to its use**|**the claim under test**|

The laws of the new world's operations have to be found by calling them, and that is charged. This is the smallest form I can name of "the same relation in an unrelated field decides how to reason". It is a guess, it may be partly textbook, and gate L-a must show that it can save anything at all.

## The loop
1. **Ask** a few points (acquisition).
2. **Choose tests** in the order memory suggests: "if inputs A move by operation p with amount λ, does the answer stay or move by operation q?"
3. **Match**: which operation here plays the part of which remembered one, which input which role.
4. **Reduce** the problem for every test that holds.
5. **Build** candidates for the rest, in memory's order, beside a memoryless order.
6. **Run** each candidate and fit its constants.
7. **Check** on fresh points and outside the range.
8. **Correct**: if a later point contradicts, withdraw the program and lower the standing of the reduction or part that led to it.
9. **Keep**: the program in common form, the reductions with the conditions under which they held, what failed, and the price of each. Forget by measured use, not by age.

**What is supplied, openly:** the grammar, the *form* of the tests (an input moved by a basic operation), the check. **What must be learned:** which operations, on how many inputs, with which answer movement, in which order, which parts, and when to distrust memory. A later version would have to learn the form of the tests. That is a different and harder claim.

## Components: what exists, what is missing, how each is isolated
"Dummy" = same cost and same amount of memory, but no information. "Oracle" = the part replaced by the right answer. Room = oracle against off; if a count finds no room, the part's ablation is not run.

|part|exists|missing|off|dummy|oracle|room known|
|---|---|---|---|---|---|---|
|acquisition|I-3 count, fixed random points|choosing points by expected use|random points|points chosen for a different problem|points that settle the most candidates|small for tests (4 to 6 calls), unknown for false accepts|
|memory|X8 store, side-by-side rule; X17 counts|conditions, prices, failures|wiped after each problem|memory of another learner in an unrelated world|–|contents: 32 times at equal success in physics|
|structure|common form for formulas (X17), re-description (AX24)|common form for other worlds|raw programs|random equivalent rewriting|–|large in physics, by the census|
|matching|X12, X14 (learned, for 4 attributes); X6 (search)|matching *operations* between worlds|all assignments tried in fixed order|shuffled match|true roles|**not counted: first gate**|
|reduction|textbook set (X17)|tests built from a world's own operations|none|re-dealt: reductions assigned to the wrong problems|the reductions that hold|16 bits in physics|
|synthesis|X8 engine, X17 grammar|one engine for several worlds|size order|re-dealt frequencies|perfect order|3.6 bits beyond reduction|
|execution, checking|X8, X6|outside-range check with charged false accepts|accept on fitted points|check on already used points|true program|none for speed; it guards the claim|
|correction|withdrawal by hand only|automatic withdrawal with blame|never withdraw|withdraw at random|–|zero in a stable world, large when it reverses (T4)|
|reuse|X6: 13 to 33 times for a whole composition, nothing for a wrong piece|parts across worlds|no parts|random parts|–|not shown in physics (1.15 [0.2, 4.4])|

Each part is switched off *alone* in the full loop, and switched on *alone* in the empty loop. If the two disagree, parts depend on each other, and that is reported rather than one number.

## Rivals, at the same bill
1. No memory. 2. No memory, given in addition everything the loop spent on learning. 3. **Textbook**: fixed standard tests, then frequency order. The strongest rival in physics, by construction the wrong one elsewhere. 4. Ready-made formula search by evolution (established open tool). 5. Library learning (parts, compression). 6. A small network trained on all past solutions to propose candidates. 7. Store of answers with small edits. 8. **Same supplied form of test, no memory, fixed blind order.** Without this rival a win could come from what we supplied. 9. **Counts carried over**, no laws.
A claim about HRLR needs a win over 2, 3, 5, 6, 8 **and** 9. Beating 1 is ordinary learning.

## Controls
|danger|control|
|---|---|
|memorisation|arm 7; problems whose structure occurred before are reported separately|
|leakage|operations and inputs renamed for every problem and order; problem lists of worlds 2 to 4 fixed and stamped before the learner sees world 1; no pretrained model in any arm|
|disguised copies|two tests: same common form after any renaming of operations; and *an old program, renamed in every possible way, already solves the new problem*. Hits are removed or reported apart. X8 lost a held-out family that way|
|contents posing as relations|re-dealt reductions, same number and frequencies; and the learned rule "law → worth" with the laws dealt to the wrong operations|
|a world that gives nothing|a made-up world without any reduction: the loop must cost no more than twice no memory|
|a world that is all signal|a made-up world with unfamiliar operations: the loop must win, or it cannot see the effect|
|experience as a trap|after three worlds, one in which remembered reductions almost hold and fail outside the range|

## Measures
- **Bill at equal success** per problem (the measure that survived gate A's controls), and the **cumulative** bill with building, storing, looking up, checking and false accepts.
- **Within a world:** number of problems until the bill stops falling.
- **Across worlds (main):** that number, and the bill of the first ten problems, in the 2nd, 3rd and 4th world, against a learner that starts there with the same total budget. All 24 orders of the four worlds.
- **Break-even:** the problem from which the loop is cheaper for good, everything included.
- Four separate answers, never one: better *representation* (bits saved by learned reductions), better *order*, *retrieval*, reusable *mechanism*.

**Honest size.** Four natural worlds are four units, however many problems they hold. Such a test can show only a large and uniform effect: with four worlds the smallest possible one-sided p-value of a sign test is 1/16. It can kill the idea more easily than it can prove it.

## Gates, cheapest first
|gate|question|cost|stop if|my forecast|
|---|---|---|---|---|
|**L-a, count**|in a second world, how much of the bill are the tests, how much would a perfect order of tests save against a blind one *and* against counts carried over from world 1, and how much of that could a rule "law → worth" reach with the laws' price charged?|minutes on this Mac|less than 40% beyond carried counts|room beyond a blind order .75; beyond counts .35; reachable by laws .2|
|**L-b, controls**|does a counting version win in the made-up signal world and lose at most a factor 2 in the empty one?|minutes|either fails|.8|
|**L-c, two natural worlds, counting learner**|does experience in world 1 lower the bill of the first ten problems of world 2, against equal budget and against textbook?|an hour or so on this Mac|no gain over arms 2, 8 and 9|.15|
|**L-d, full loop**|all worlds, orders, ablations, rivals|to be estimated from L-c, owner approves|–|.05 that it beats all six named rivals together|

**Rough room for L-a, by arithmetic, not measured.** Four inputs, four operations usable from either side, answer unchanged or moved in 8 ways: 4·8·9 = 288 tests on single inputs and 6·64·9 = 3,456 on pairs, about 4 calls each: 1,200 and 13,800 calls. The remaining search costs thousands of tries. So a good order of tests could save a factor of a few, *if* most of the bill is in pairs. If single inputs do the work, there is little to save.

## What would count against the founding idea itself
~~If L-c fails while L-b passes, then with reductions as the carried relation, experience in one field did not make another cheaper.~~ *Corrected:* the form of the test is supplied, so L-c cannot refute or support "inputs moved, answer moved" as a shared relation. If L-c fails while L-a found room and L-b passes, what has failed is **the rule from an operation's laws to its worth, learned in one field and used in another**. If only the counts arm gains, that is ordinary transfer of frequencies, and it is reported as such. If L-a finds no room, the test was the wrong one and says nothing about the idea. None of these outcomes decides the larger claim, which would need another candidate for "what is the same", named in advance.

## Prior work this must not claim as its own
Finding formulas with symmetry and separability tests (AI Feynman), learned libraries (DreamCoder, Stitch, babble), forgetting for long task sequences (Forgetgol), meta-learning of search order, discovery of symmetries from data. **Possibly new, to be checked before registration:** the charged, longitudinal measurement across worlds with opaque operations, and carrying over the *relation* between operation and reduction when no content can be carried.
