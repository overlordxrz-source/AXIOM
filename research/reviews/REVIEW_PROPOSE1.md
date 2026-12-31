# Review of PROPOSE1 (31 December 2026, by an independent Claude)
Programs and logs: [results/PROPOSE1/review](../../results/PROPOSE1/review). My rerun gives the raw bills exactly. My rivals came after the result (exploratory), chosen on practice lives.

**Verdict.** Registration followed; by the letter 1 and 2 HELD, 5 FAILED. But a one-line rule beats the learner, and .73 saves no total work.

## What falls, worst first (worlds 11-20)
1. **One sentence beats the learner.** "Short terms first; among those with two operations, the ones with three different letters first; otherwise shuffled": **.53** [.47, .59] of the registered random order, .90 [.87, .93] of the frozen order. The learner costs 1.39 [1.33, 1.47] times this rule, 1.18 with thinking free. I found it by reading the frozen order, so experience pointed to it; yet plain "most letters first within a length" gives .62.
2. **The rival was one unlucky shuffle** (seed 5, for all lives). Seven others cost .72 to .99 of it. Against a typical one the learner is at .85 [.78, .94]; against the two luckiest nothing is shown.
3. **The gain sits in worlds with a broken operation.** In 99 of 200 worlds some operation ignores an input. In the 101 others (73% of the bill) the learner is *dearer* than random order: **1.18** [1.12, 1.26]. With exactly one such operation: .31.
4. **Summed, nothing is saved:** 1.08 [1.00, 1.16]; the learner is cheaper in 49% of worlds. The .73 is a mean of ratios, carried by cheap and middling worlds; the hardest quarter holds 71% of the bill. That, not only the early worlds, is why 1 and 5 disagree. Even with thinking free a life costs 1.23.
5. **At a fixed budget there is little difference.** After 20,000 steps: learner .925 known, random order .922, my rule .934.

## The bill
- **Error, against the learner:** thinking for the whole world, up to 99%, is added to the bills at 80% and 95%. Billed as it occurs: 95% .65 [.58, .74], sums 1.05; 80% **1.07** [1.02, 1.12], not 1.90. My rule still wins.
- Price of a look-up: point 1 stops passing at about 2; 2 and 5 keep their direction even at 0.
- Look-ups in the drawers are free for all arms: one by one 40 times the bill, with a tree half of it.

## Own laws
2.30 is mostly bookkeeping: every stored law is checked again in every world. My repair (eight laws, valued by what they imply alone) costs 1.01 of sorting: the loss is gone, no gain appears. "This policy does not pay" holds; "reuse does not pay" is not shown.

## What holds
- `world.py`: my own slow closure agrees in 6 of 6 worlds, full runs reach exactly the truth, my own bill is identical in 12 of 12 runs.
- Drawers, and shuffling instead of the listed order (.57 in sums).
- Leaving out small worlds is harmless (0 of 300 fresh ones).
- "No step in common" is true of the steps; 8% of the foreign operations used are still tables the first family makes.

## Sentences to change
- "a system learned … best simple rule" → "Learned kinds reached 95% at .73 (mean of ratios) of one random order, but 1.08 of its summed bill; a one-line rule without learning did better (.53)."
- "Learning a *general* trait … did not" → "Learned kinds helped only where an operation ignores an input; my way of retrying finds did not pay."
- "To find 80% … 1.90 …" → "At 80% about equal (1.07); 1.90 was a billing error."
- "the gain was gone in a foreign family" → "no gain shown there; fewer of its worlds have broken operations (29 of 100, against 99 of 200)."
- "about 20 times too dear" → "about 9 times (geometric mean, six other worlds, to 80%); one world makes the 20."

**Keep for H2:** order matters; a learner must beat the best one-line rule, over several shuffles, in summed bills.

## One next step
Repeat with operations that all use both inputs, the one-line rule and ten shuffles as rivals, thinking billed as it occurs, summed bills as measure.
