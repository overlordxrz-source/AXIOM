# Can the long-term directions become one architecture? (22 December 2026)
**Answer: four of the five can share one loop without sharing one fate. A common currency is a plan: none of the sizes below is measured in it yet.** An idea of organisation, not evidence. The loop is [HRLR loop version 3](HRLR_LOOP_V3.md); nothing is built. *Status: my proposal, corrected on 23 December after [review](../reviews/REVIEW_LOOP_DESIGN.md), part B (verdict: revise).*

## One currency
The bill for a problem can be split in five, but the parts overlap: in gate A, search *is* the money lost on failed attempts. Each direction claims to lower one or two parts. Pathways and Before the Ding claim the same one by different means, another attempt and a stopped attempt:

**bill = learning and storing + questions and tests + search + checking + money lost on attempts that fail**

|direction (whose)|part it claims to lower|in the loop|size known so far|
|---|---|---|---|
|**Representation change** (owner)|search: fewer things left to find|reduce|16.4 bits of description on the 80 physics formulas that need a search (13.7 for a learner that knows which variables its problem has), 14.5 on all 120, when supplied (not tries, tests not charged); the kinds are [met](../../results/LOOP/L1_L2_READING.md) after 1 to 31 problems, whether a learner can use them is open|
|**Minimum necessary information** (owner, I-3; F010)|questions and checking: ask only what can change the decision|ask, choose tests, check|exact for sorted prices (F010). In X14's testbed four well-chosen questions beat four random ones by 1.1 ± .4 points with a standard rule; a choice in hindsight by 3.9 (biased upward), so some room is left ([review](../reviews/REVIEW_I2_I3.md))|
|**Complementary pathways** (owner, I-2)|failed attempts: what one way misses another finds|keep a covering set, run orders side by side|toy: if on each later problem the best of three may be used at no charge, three covering strategies lose .003 against .012 for the three best ones (difference .009 [.007, .011] over 20 worlds); physics: links and contents err on different formulas, 2.2 times cheaper together at equal success but [0.6, 5.0], and no gain in the typical bill (.95 [.73, 1.26]). Both examples are *choosing* among sources, which the next table does not count for this direction|
|**Before the Ding** (owner)|failed attempts: stop hopeless ones, continue those about to succeed|decide when to stop|in gate A 83% of the spending (contents, at most 10⁶ tries each) goes to the dearest four of 41 structures (34% without memory; recomputed in the review), so stopping early could save money, though it would solve nothing more; whether anything visible foretells success is open. On 40 small networks hidden measures did not foretell the jump (that toy could not decide)|
|**Recursive improvement** (founding brief)|learning: each new world mastered after fewer problems than the last|everything the loop stores about *its own* steps|nothing measured. The brief places it after the others, and I agree|

*These sizes come from different toys and must not be added up.*

## How each stays falsifiable alone
A whole that works proves none of its parts, and a whole that fails refutes none. So each direction except recursive improvement keeps a test outside the loop, with its own stopping result, and none may borrow success from the others.

|direction|its own test|it has failed there if|it may not claim|
|---|---|---|---|
|Representation change|side check: does a change of description found by short trials, all charged, without being told the hidden function, lower the cost of functions that need several bits at once?|random changes of description, or the same amount of training without any change, do as well|gains from a supplied textbook set|
|Minimum information|given the same model, does choosing questions by the decision beat choosing by plain uncertainty, at equal price?|less than 10% lower expected loss, on cases fixed in advance where the computed optimum beats plain uncertainty by at least 20%|that few questions mean good understanding|
|Complementary pathways|instances on which *every* source fails: solve them without their answers|random recombination at the same price does as well|instances where some source was right (that is choosing, not combining)|
|Before the Ding|modular addition, 20 runs to fit, 20 to forecast; rivals: recent history of held-out loss and margin|hidden measures add under .05 of explained variance, or the interval includes 0|hindsight: any measure that needs the known solution|
|Recursive improvement|number of problems until the bill stops falling, in the 2nd, 3rd, 4th world|no fall against a learner that starts there with equal budget. *This is the loop's own main measure, so there is no separate test yet; and a fall would show transfer between worlds. Self-improvement would need a further arm in which the stored prices and yields of the loop's own steps are re-dealt*|a fall within one world (that is ordinary learning)|

## Where they really touch (each a testable statement, none established)
1. **Representation × information.** A reduction is worth looking for only if its test costs less than the search it removes times the chance that it holds. In physics a kind of reduction removes 9 to 16 bits of description where it applies. All tests on single inputs and pairs together cost about 500 calls for the median formula that needs a search (review count). Where tests on pairs and triples of inputs dominate, the balance can tip.
2. **Pathways × memory.** What to keep is what the kept set still misses, not what scored best ([T3, T4](../assessments/2026-12-22_TRANSFER_CORRECTION.md)). But for variants of a known problem the present winner with most slack is about as good (.004 [.001, .008] worse than the best record after 30 or more problems, better after one or three).
3. **Ding × pathways.** Side-by-side runs need a rule for moving budget. A forecast of success is that rule; without one, equal shares cost at most the number of runs.
4. **Information × lower bounds.** The short F010 proof says what makes a set of doubts irreducible: enough *disjoint* conflicts, each expensive. For problems whose doubts are intervals this gives a checkable reason to stop asking. It fails when not knowing *which* conflicts matter costs extra (equal weights: 2/7 against 1/2).
5. **All × recursion.** If the loop stores the price and yield of its own steps, "improving itself" becomes measurable as in the table. Nothing more should be read into the word.

## Order
Nothing here changes the approved order: X16's reading, then the loop's first gate (version 3), the change-of-description side check, Before the Ding once. X13 and X15 stay paused. The first four tests in the second table can run in any order and do not wait for the loop. The fifth is the loop's main measure.

## What would make this map wrong
If two directions turn out to lower the *same* part of the bill by the same means, they are one direction and should be merged. If the parts of the bill cannot be measured separately in the first built loop, the common currency is only a picture.

## Added 24 December 2026
- **"One currency" needs a price list.** For the same 200 functions and 4 questions, trying all pairs wins memory and waiting time and search from both ends wins work ([assessment](../assessments/2026-12-24_SMALLEST_SUFFICIENT_STRUCTURE.md)). So no number names the best strategy until memory, work and waiting have prices.
- **Candidate for what is shared between fields (conjecture):** not the best structure but the map of borders between best structures as prices change.
- **Before the Ding, corrected:** in the small circle world what looked like a property of a network was partly the moment at which its practice was cut off. Any forecast from inside must beat that ordinary cause (optimiser memory, size of the weights) first.
- **Recursive improvement:** its first concrete trial was withdrawn (STRAT1, part B). A separate test now has a rival: peeling, and a plain look-up.
- **Outcome of ORIGIN1:** the ordinary cause was enough, and tuned settings remove most of the wait. A world without a wait cannot test "understanding before success".
