# When is a view with exceptions still worth having, and what does it cost to find? (27 December 2026, 19:58)
**Status:** derived by the primary session, counted in made-up worlds, forecasts and failures in [VIEWS1](../../preregistrations/VIEWS1.md). **NOT REVIEWED.**
**Question** ([the owner and Astra, 19:35](../../directives/2026-12-27_USEFUL_VIEWS_WITH_EXCEPTIONS.md)): "Under what conditions does a representation remain useful despite exceptions? How cheaply can a solver recognize its usefulness without already knowing the underlying decomposition?" It starts from the reviewer's counterexample to [KNOWN_PIECES, section 6](KNOWN_PIECES.md): with 1 of 12 operations moving two parts my finder failed in 200 of 200 worlds, although the view was worth a great deal.

**Words.** A *view* is a way of writing down the state. It has g *parts*, each with s possible values; h operations belong to each part. A *clean* step changes only its own part; an *exception* also throws a second part. e = share of exceptions. *Look* = finding out what one operation does at one place. *Both ends* = searching from the start and backwards from the goal until they meet: the strongest rival that knows no view.

## 1. The counterexample, answered
The finder failed because it insisted that *all* changes made by one operation point the same way. If instead the observed changes **vote** and the most common directions win, the view is found in 100 of 100 worlds (31 symbols) and 40 of 40 (53), with 36 looks and 159 sums. Whole bill, finding included: **497 against 2,335** for both ends, and 712 against 5,321 in the larger world.

## 2. When a view survives: the staircase
Keep k parts open and leave the other g - k as they are, already right. An operation of an open part can be used if it is clean or if the part it throws is open too, that is with chance (1 - e) + e(k - 1)/(g - 1). Long ways exist among places with at most k parts wrong if on average more than one usable step leads on (the usual border for random nets). So the view's *width* is

**k(e) = the smallest k with k·h·[(1 - e) + e(k - 1)/(g - 1)] > 1**

and going by "most parts right first" costs about s^k looks, against s^g with memory only and about s^(g/2) from both ends.

- **Exceptions do not break a view, they widen it, one stair at a time.** The first stair ends at e = 1 - 1/h: with 4 operations a part a view may be wrong at three quarters of all places and still split the question completely.
- **In large worlds a view beats searching from both ends exactly if k(e) < g/2.** Three parts: only on the first stair. Five parts: also on the second.
- *(Derived, not counted:)* if **every** operation always moves two parts, k is only about the root of g/h. With many parts even such a view, without one clean step, should be worth a lot.

**One half is proved, for this sort of world** (each operation's table a random rearrangement, each place an exception with chance e independently, the part thrown and its new value by lot).
**Theorem.** *Fix a set K of k open parts; all others are right and stay untouched. Let mu = k·h·[(1 - e) + e(k - 1)/(g - 1)]. If mu < 1, the mean number of places from which the goal can be reached inside K is at most 1/(1 - mu), however many symbols there are.*
*Proof.* Go backwards from a place y in K. For each of the k·h operations of open parts exactly one place differs from y only in the operation's own part and is led to y if the step is clean: chance 1 - e. And (k - 1)(s - 1) further places differ from it also in one other open part and are led to y if the exception hits just that part and value: chance e/((g - 1)(s - 1)) each. Together mu on average, for every y. On a way without repetition all steps are drawn independently, so there are mu^n such ways of n steps on average; the sum over n is 1/(1 - mu). ∎
So **below its stair a view fails for good:** with only k parts open the goal can be reached from a handful of places out of s^k, and the bigger the world the smaller that share. ([Counted](../../../results/VIEWS1/basin.txt): bounds 1.25, 5.00, 2.50, 1.43, 1.84; found with the most symbols 1.24, 5.17 ± about .25, 2.48, 1.42, 1.77; above mu = 1 it grows with the world, 86 to 685.) Ways that change the open set as they go are not covered.
**The other half is an argument, not a proof:** that above mu = 1 the search really succeeds with about s^k looks. It treats the net of steps as random and leaves out constants. That half is counted:
|parts, operations a part, exceptions|foretold k|exponent, small worlds|exponent, large worlds|both ends / view, smallest to largest large world|
|---|---|---|---|---|
|4, 3, 30%|1|1.02|1.14 [0.99, 1.34]|14.6 -> 67.3|
|4, 3, 90%|2|**1.63**|2.09 [1.83, 2.37]|1.0 -> 0.9|
|5, 1, 80%|3|**2.34**|3.22 [2.78, 3.68]|1.3 -> 0.4|
|5, 2, 90%|2|2.11|1.53 [1.21, 2.01]|2.9 -> 9.6|
|5, 3, 30%|1|.89|1.02 [0.72, 1.18]|99.0 -> 920.8|
|5, 3, 90%|2|1.69|1.81 [1.40, 2.38]|2.8 -> 7.8|
(In square brackets: 95% range over 2,000 redraws of the worlds. The row 5, 3, 30% is still being counted for 241 symbols.)
Small worlds: 7 to 31 symbols, geometric means; large: 61 to 241 symbols (third row 31 to 121), medians, 60 worlds each. **In the small worlds the law failed by the letter in two of six cells**; I blamed their size, wrote down what must then happen in large ones, and that is what the last two columns test. All three foretold signs came: the exponent lies nearer to k than to any other whole number in every row (the fourth only just: 1.53), the lead shrinks where k > g/2 and grows where k < g/2, and it stands still where k = g/2 (second row; not foretold by me in words, though it follows). The border itself (h = 2, 4, 6; 31 to 101 symbols) came out on the foretold side in six of six: exponents 1.08, 1.01, 1.17 under it, 1.74, 2.12, 2.02 over it.
**Two things the first reading missed.** Exceptions also help the rival: they are short cuts, so the goal comes nearer and searching from both ends falls from 2,086 to 359 looks at 50%. A view can therefore stop paying while it still works. And where the rival needs fewer than about 350 looks nothing pays, because finding alone costs about 200.

## 3. What finding costs
- **It does not grow with the world.** 36 to 43 looks up to 50% exceptions, about 75 to 96 at 70%, about 350 to 400 at 90%, the same with 31, 53 and 101 symbols, while the saving grows with every symbol. So for each view on a low enough stair there is a size of question from which on finding it pays.
- **Exceptions that scatter do little harm, exceptions that are regular do much.** If an operation throws now this, now that, the wrong directions share the votes. If it always moves the *same two* parts, there is no clean direction to vote for: with every operation like that the vote finds the view in 2 of 100 worlds, and with 6 of 12 it misses it in 6 of 40 although the view is worth having there. **So my claim "every useful view can be found in few looks" is withdrawn.** A vote over pairs of changes finds nearly all of them, but costs 5,800 sums and more and hardly ever paid (once in 42 rows).
- **Not in the bill:** I told the finder that the parts are mixed by plain sums and that there are three. That is knowledge of the *sort* of view.

## 4. Need a solver know beforehand that a view is good?
**No.** Work by the view and by the best other way in turn. *The cost is at most twice the cheaper of the two, plus what finding cost.* (Proof: whichever is cheaper is done when the other has used as many looks.) Every step is a real look, so a false view wastes time and never gives a false answer. In a large question the bet costs a factor of 2 at worst and wins a power of s.
**Signs to be had beforehand,** without knowing the parts (hidden view, 17 kinds of world, rank correlation with the saving; *looked at afterwards*): how much of the view a step leaves alone .92 and .91; cost of shallow practice questions the solver sets itself -.98 and -.94. **Both fail with locks** (an operation works only while another part stands right): .65 and -.70 to -.73. With locks shallow questions are cheap in *every* view, right or wrong. Practice on easy questions then says nothing about hard ones.

## 5. VC, HRLR, Before the Ding: what is and is not connected
- **VC** (which way is cheapest is decided by the build): here yes, and by a number, k against g/2. The best way changes from "by the view" to "from both ends" where k crosses g/2. Built worlds only.
- **HRLR** (finding the view): possible here at a price that does not grow with the world, *if the sort of view is known*. Which sort to look for is the part a far field could supply; tested separately in [PURE1](../../preregistrations/PURE1.md).
- **Before the Ding** (progress visible before the answer): visible progress goes with the saving (.85 and .80), but it is known only after solving, is partly true by construction, and the same visibility (.73 to .75) stands beside savings from .2 (a loss) to 2.8. **By the rule fixed beforehand: no general connection shown.** Useful view and visible progress are not the same thing; locks tear them apart.

## 6. Limits and relatives
Worlds built by me; goals by lot; exceptions by chance and only one extra part; in section 2 the view is given; searching with the view from both ends at once was not tried and may be cheaper still. Nothing here is about language models.
**Known elsewhere:** the border is that of random nets and branching processes. A *width* in which the cost of planning is exponential, and goals solved one after the other, are known from planning ([Lipovetzky and Geffner 2012](https://gwern.net/doc/reinforcement-learning/model/2012-lipovetzky.pdf), search summary only). One search on 27 December (summaries only) found work on dividing planning problems by [which variables act on which](https://arxiv.org/pdf/1105.5460), on [measured thresholds of solvability in random planning problems](https://users.aalto.fi/rintanj1/papers/Rintanen04phase.slides8.pdf) and on [sequences of searches of bounded width](https://arxiv.org/pdf/2412.08574), but not the formula for k(e). One search is little: novelty unconfirmed.
