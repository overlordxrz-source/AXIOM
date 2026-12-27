# VIEWS1: a useful view with exceptions. When does it still help, how cheaply is it found and recognised, and does visible progress foretell what it saves? (registered 27 December 2026, 19:42, before any run; exploratory, made-up worlds)
**Questions** ([the owner and Astra, 19:35](../directives/2026-12-27_USEFUL_VIEWS_WITH_EXCEPTIONS.md)): "Under what conditions does a representation remain useful despite exceptions? How cheaply can a solver recognize its usefulness without already knowing the underlying decomposition?" And: does a view that shows progress connect VC (cheapest way), HRLR (finding it) and Before the Ding (progress before the answer)? Three separate claims, each can fail alone.
**Nearest tried:** [KNOWN_PIECES](../foundations/H1/KNOWN_PIECES.md), section 6 and its [review](../reviews/REVIEW_SEEK1.md) (PIECES): with 1 of 12 operations moving two parts my finder finds nothing in 200 of 200, the view would cut 40,552 looks to 190. EXTEND1: a missing form was recognised at 50% noise, not at 70%. **Different now:** a theory that says beforehand where the view breaks; a finder that does not insist on a clean link; recognisers that are not told the parts; worlds in which "each step changes little" is true and useless.
**Nearest outside** (search summaries only): views in which commuting actions move separate parts ([Higgins and others; Caselles-Dupré and others](https://arxiv.org/abs/1904.00243); [finding them from transitions](https://arxiv.org/abs/2603.11790)); progress measures before a sudden jump ([Nanda and others](https://arxiv.org/abs/2301.05217), after Barak and others).

## Theory, written before the run
World: g parts of s symbols, h operations a part, each a table; at a place an operation also disturbs another part with chance e (an *exception*). Shown: g sums of all parts.
1. **Where the view breaks.** Solve part after part, using only steps that leave the rest alone. In each stage the other parts stand still, so it runs in a random net of s places with h arrows each, of which a share 1 - e is left. A long way exists only if h(1 - e) > 1. **So the view should hold up to e = 1 - 1/h, whatever the depth and the size of the world**; the share of worlds solved in one go should be S^(2g), S the solution of 1 - S = (1 - (1 - e)S)^h.
2. **Finding is easier than using.** Clean changes of a part all point one way, exceptions scatter. Let the directions vote: the view shows as soon as each true direction has clearly more votes than chance gives. That works for (1 - e)/e well above g/p, so with p symbols large against h: **every view that is still useful can be found in few looks.**
3. **Looks are cheap, thinking is not.** To tell the best of L candidate views apart, about log(L)/(gap squared) looks do for all of them together; trying them costs L times that in sums.
4. **Trusting is cheap.** Work by the view and by the best other way in turn: at most twice the cheaper of the two. Every step is a real look, so a wrong view costs time and never gives a wrong answer.
5. **"Each step changes little" is not enough.** If an operation works only while another part stands in a certain position (a *lock*), the view is local and still misleads.

## Run
Program `experiments/views/views.c`: 3 parts, 4 operations each, 31 symbols (29,791 places), 100 worlds a kind; again with 53. Goal: any reachable place by lot. Kinds: clean; disturbance at 10, 30, 50, 70, 80, 90, 95% of places; 1, 3, 6 of 12 operations always moving two parts; every operation moving two parts; amounts depending on the other parts; locks open at 50, 20, 10%. Ways: memory; both ends (may read facts backwards); exchangeability, told generously when its groups are right; best-first by a view: hidden, found by vote, shown symbols, wrong by lot, two thirds right. Recognisers without knowledge of the parts: (i) share of the view's symbols a step leaves alone; (ii) cost on 5 shallow practice questions the solver makes itself by walking. Visible progress: along a shortest solution, without the goal itself, the chance that the view tells which of two places is nearer.
Bills: looks and sums apart, then added one to one. **Beside:** the share of worlds solved in one go against S^(2g) for h = 2, 3, 4, 6, g = 1, 3, s = 200.

## What decides
- Theory 1 holds if every cell with s = 200 is within .05; else it is wrong or too coarse.
- Theory 2 fails if the vote misses the view in more than 10% of worlds at a share of exceptions at which the hidden view still beats both rivals.
- A **connection** of the three questions is claimed only as far as one number measured beforehand foretells the saving (forecasts f, g). If visible progress is high where the view saves nothing (locks), the connection is **not** general; that is what the locks are for.
- None of this is about language models.
Forecasts in the ledger (#528 and the six after it).

## Added 19:45, after the runs with 31 and 53 symbols, before the run with 101
Seen: exceptions hurt the view slowly but help the rival fast: they are shortcuts, the goal comes nearer (7.0 to 4.5 steps), and searching from both ends falls from 2,086 to 359 looks. From some share on, the rival wins although the view still works. **What theory 1 then says:** below e = 1 - 1/h = .75 the view's cost grows about like one part, that of both ends about like the root of the whole world; so the advantage must *grow* with the number of symbols below the border, and not above it. Run: 101 symbols (1,030,301 places), 30 worlds each, disturbance at 0, 10, 30, 50, 60, 70, 80, 90% of places; 60% also with 31 and 53. Wrong if the ratio at 30% or 50% is not larger than with 53 symbols.

## Result with 101 symbols, and a sharper test of the border (19:46, before it is run)
At 30% the advantage over both ends grew (3.43 to 4.20), at 50% it did not (2.77 to 2.74): **by the letter the prediction failed at 50%** (30 and 40 worlds; the difference is far inside the noise, but the rule stands). At 80% and 90% it fell to .26 and .15 as foretold. What the three sizes show together, seen afterwards: the view's cost grows about like p up to 60% and like p squared from 80% on, both ends like p to the 1.4 throughout.
**Sharper:** the theory says *where* the change lies, and that it moves with h, the operations a part: 1 - 1/h. New worlds with h = 2, 4, 6 and 60 worlds a cell at 31 and 101 symbols. Foretold: exponent of the view's cost below 1.5 under the border (h = 2 at 30%, h = 4 at 60%, h = 6 at 70%), above 1.5 over it (h = 2 at 70%, h = 4 at 90%, h = 6 at 95%). 70% of exceptions thus lies *over* the border for h = 2 and *under* it for h = 6. Wrong if any of the six cells falls on the other side.

## The step law (19:48, written before its run; three worlds of a try run of the program were seen, in the cell 4, 3, 30%)
**From one border to a staircase.** Keep k parts open at once, the other g - k already right. An operation on an open part may be used if it is clean, or if the part it throws besides is open too: share a_k = (1 - e) + e(k - 1)/(g - 1). A long way exists among the places with at most k parts wrong if k·h·a_k > 1. So the view's effective *width* is
**k(e) = the smallest k with k·h·[(1 - e) + e(k - 1)/(g - 1)] > 1,**
and best-first by parts right has to look through about s^k places, instead of s^g without the view and about s^(g/2) from both ends. Exceptions do not break a view, they widen it step by step. **So the view beats both ends in large worlds exactly if k(e) < g/2**: with three parts only at k = 1, with five parts also at k = 2, that is even at 90% exceptions. (Argument, not a proof: the net is treated as random and the constants are left out. *Width* in this sense is known from planning, Lipovetzky and Geffner; from memory.)
**Run** (`width.c`, hidden view given, no mixing): g, h, e and foretold k: (4, 3, 30%) 1; (4, 3, 90%) 2; (5, 3, 30%) 1; (5, 3, 90%) 2; (5, 2, 90%) 2; (5, 1, 80%) 3. Sizes s = 13 to 31 for g = 4, 7 to 17 for g = 5; 40 worlds each. Reading: an exponent within .35 of k. Wrong if a cell lies nearer to another whole number.

## Result of the step law in small worlds, and the test in large ones (19:50, written before the large run)
Exponents: 1.02 (foretold 1), **1.63** (2), .89 (1), 1.69 (2), 2.11 (2), **2.34** (3). Two of six miss by more than .35, and 5 parts, 1 operation, 80% lies nearer to 2 than to 3: **by the letter the step law failed there.** The border test before it held in all six cells (1.08, 1.01, 1.17 under; 1.74, 2.12, 2.02 over).
**A reason that can be tested:** the law speaks of large worlds. In the missed cell a chain among places with two parts open dies out after 1/(1 - .8) = 5 steps on average, and those worlds had only 7 to 17 symbols, so chains that die out are still long enough. That is an excuse until it foretells something. In large worlds it must go away.
**Run** (`big.c`, stores only the places visited; five worlds of two cells seen in a try run): the same six cells, 60 worlds a size, s = 61, 121, 241, and s = 31, 61, 121 for (5, 1, 80%) (up to 25 thousand million places); at most 20 million places stored a search, medians. Foretold: the exponent between the smallest and the largest size lies nearer to k than to any other whole number, in all six. And the law says who wins in the end: at (5, 1, 80%) k = 3 > 5/2, so the view's lead over both ends, 1.4 with 17 symbols, must *shrink*; at (5, 3, 90%) and (5, 2, 90%) k = 2 < 5/2, so it must *grow*. If one of these fails, the law is withdrawn, not mended again.

## What came out in the counted worlds (19:56; [bills](../../results/VIEWS1/bill.txt), [31](../../results/VIEWS1/read_31.txt), [53](../../results/VIEWS1/read_53.txt), [101](../../results/VIEWS1/read_101.txt) symbols)
**Failed by the letter, all kept:**
- *Theory 1, share solved in one go* (#528): one cell of ~~32~~ 64 *(corrected after review)* off by more than .05, the one exactly at the border (h = 2, 50%): .065 where 0 was foretold.
- *Theory 2* (vote): with 53 symbols and 6 of 12 operations always moving two parts, the hidden view beats both rivals and the vote misses it in **6 of 40** worlds, more than 10%. So "every view that is still useful can be found in few looks" does **not** stand. The dearer vote over pairs finds it in 39 of 40 at 5,800 sums. In every other kind in which the view beats both rivals the vote missed none or 4%.
- *Forecast d* (#531): at 50% exceptions and 31 symbols the full bill (465) is above both ends (359).
- *Forecast f* (#533): the cost of shallow practice questions does not foretell the cost of deep ones over all kinds (.29 and .35): locks make shallow questions cheap for every view.
- *Forecast h* (#535) and the *step law in small worlds* (#538), see above.

**Bills corrected on advice before review:** my first table counted the search by vote only in worlds in which the vote returned a view. Now a world without one is charged the probes, the sums and both ends. The savings "against memory" in the first tables (up to 295) are against the weak rival; what counts is the best rival against the full bill:

|exceptions|31 symbols|53|101|
|---|---|---|---|
|none|2.7|4.1|6.4|
|1 of 12 operations always moves two parts|**4.7**|**7.5**|not run|
|3 of 12|2.3|4.2|not run|
|6 of 12|.93|1.5|not run|
|10% of all places|1.8|2.7|3.4|
|30%|1.1|2.0|3.2|
|50%|.77|1.6|2.0|
|60%|.61|.83|1.5|
|70%|.37|.43|.80|
|80%|.23|.32|.22|
|90%|.11|.11|.12|
|every operation moves two parts|.11|.22|not run|
|lock open half the time / a fifth / a tenth|2.7 / 1.1 / .75|3.1 / 2.8 / 1.1|not run|

(~~best rival's looks / looks and sums of vote + search; above 1 the view pays although it had to be found~~ **withdrawn after review, see the end:** looks of the better of *my two* rivals / looks of the search + looks and sums of the vote; the sums that turn each place into the view are missing, and a simple third rival is up to ten times cheaper; geometric means)

**Which number, had beforehand, foretells the saving?** (hidden view only, 17 kinds, saving against the best rival; *looked at afterwards*) Share of the view's symbols a step leaves alone: .92 and .91 without locks, .65 with them. Cost on shallow practice questions: -.98 and -.94 without, -.70 and -.73 with. Visible progress on the way, which is known only *after* solving: .85 and .80 with locks. By the rule fixed above the connection is **not general**: with locks open a tenth of the time progress is as visible (.73) as with 80% exceptions, and the view then hardly saves (1.1) or loses (.6).

**Added 20:00, not registered:** half of the step law can be proved (a view fails for good below its stair), see [USEFUL_VIEWS](../foundations/H1/USEFUL_VIEWS.md), section 2; check `basin.py`.

## Large worlds, all cells in (20:36; [numbers](../../results/VIEWS1/big.txt))
Exponents of the one-ended view by medians, 60 worlds a size: 1.14 (foretold 1), 2.09 (2), 3.22 (3), 1.53 (2), 1.02 (1), 1.81 (2). Every one is nearest to the foretold whole number, the fourth only just (range over redraws 1.21 to 2.01); #540, #541, #542 yes. The goal here is the end of a 2,000-step walk, not a place by lot; the reviewer compared both and found no difference in the exponents.

## Review (20:36): what falls and what stands
[A fresh agent](../reviews/REVIEW_VIEWS1.md) replayed everything byte for byte and overturned the headline.
- **~~"Whole bill, finding included: 497 against 2,335."~~ Withdrawn.** (1) My rival was weak: searching from both ends gets up to ten times cheaper if the next open place is taken *by lot* instead of oldest first (618 instead of 2,335 in the counterexample's worlds). (2) My bill left out the sums that turn each new place into the view, although the registration promised looks *and* sums. With both put right (three sums a place) the view pays in **none** of the 42 counted rows. From what size on it does pay: [VIEWS2](VIEWS2.md).
- **Stands:** the vote finds a view with exceptions where the old finder failed in every world; finding does not grow with the number of symbols (it grows with the number of operations); the step law for the *one-ended* search, in 4 of 6 new cells too (it fails close under a stair and for perfect views with one operation a part).
- **Narrowed:** "beats both ends exactly if k < g/2" holds for the one-ended search only. The same view used from both ends also wins past that point.
- **Struck:** "locks tear visible progress and the saving apart". Locks break the two signs to be had *beforehand*, not visible progress (.85 with, .88 without).
