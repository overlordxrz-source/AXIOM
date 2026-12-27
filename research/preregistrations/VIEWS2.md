# VIEWS2: from what size of question on does finding and using a view pay, everything charged? (registered 27 December 2026, 20:34, before the run)
**Why:** the [review of VIEWS1](../reviews/REVIEW_VIEWS1.md) overturned my headline "whole bill 497 against 2,335". The rival was weak (searching from both ends gets up to ten times cheaper if the next open place is taken by lot), and the bill left out the sums that turn each new place into the view. With both put right the view paid in **none** of the 42 counted rows. By the exponents it must pay in larger worlds; nobody has counted where. The owner asked for exactly this: "Compare against the strongest available alternatives, charge for discovery and verification."
Nearest tried: [VIEWS1](VIEWS1.md), different now: the reviewer's stronger rival, all sums in the bill, worlds up to 967 symbols (900 million places), the view also used from both ends. New program, written anew: experiments/views/breakeven.c.
**Set-up:** 3 parts, 4 operations a part. Five kinds: no exceptions; 30%, 50%, 70% of places; 1 of 12 operations always moves two parts. 53, 101, 241, 479, 967 symbols; 200 worlds each (100 at 967). Goal: a reachable place by lot. Ways: both ends by lot, both ends oldest first (rival = the cheaper of the two by geometric mean); the view one-ended (oldest first; by lot) and from both ends (by lot).
**Bill of the view:** what finding cost (looks and sums, as counted at 101 symbols, 53 for the operations kind; it does not depend on the number of symbols) + looks + c for each place turned into the view, c = 3 (one sum a part) and c = 9 (every product counted). Main way fixed beforehand: from both ends. The rival's own bookkeeping is not charged; that favours the rival. Checking needs no extra item: every step is a real look, so a way found is a way.
**Controls:** the backward look is checked to be the exact inverse of the forward look; at 53 and 101 symbols the means must agree with the reviewer's within the noise.
**What decides:** the *break-even size* of a kind is the smallest counted size from which on the bill is below the rival at every larger counted size. If at 967 symbols with c = 3 the bill is not below the rival in at least 4 of 5 kinds, then "finding and using a view pays" is withdrawn altogether for these worlds and only the exponents of a *given* view remain.
**Seen before registering:** about six single worlds while testing the program.

## Result (20:48; [table with both view ways and both rivals](../../results/VIEWS2/read.txt); not reviewed)
Rival's looks divided by the whole bill (finding + looks + 3 for every place turned into the view); above 1 finding and using the view pays. In square brackets: 95% range over redraws of the worlds.
|exceptions|53 symbols|101|241|479|967|967, 9 a place|967, looks only|
|---|---|---|---|---|---|---|---|
|none|.72|.91|**1.31** [1.16, 1.46]|1.66|1.76 [1.46, 2.13]|.72|6.5|
|1 of 12 operations always moves two parts|.65|.91|**1.21** [1.07, 1.36]|1.28|1.78 [1.49, 2.10]|.73|6.6|
|30% of places|.64|.82|**1.20** [1.06, 1.36]|1.82|2.64 [2.28, 3.13]|1.07|10.0|
|50% of places|.49|.78|**1.22** [1.09, 1.36]|1.82|2.68 [2.24, 3.18]|1.08|10.2|
|70% of places|.46|.63|1.07 [.95, 1.15]|1.47|1.91 [1.59, 2.18]|.77|7.3|

Controls: the backward look was the exact inverse of the forward look in every check; at 53 and 101 symbols the rival by lot agrees with the reviewer's (3,282 against 3,557 without exceptions); every search ended.
**By the rule:** with one sum a part, finding and using the view pays at 967 symbols in all five kinds. **Break-even size: between 101 and 241 symbols** (a question with 1 to 14 million places) in all five *against both ends by lot; not against a walk, see the review below*, at 70% not yet clear of chance at 241. If every single product is charged, the lead at 967 symbols is a bare 7% in two kinds and a loss in three.
**What it means:** the view saves *looks* early (from ~~53~~ 101 symbols on in every kind, against the walk) and *thinking* late. Whether a useful view is worth finding therefore depends on the price of a look against the price of a thought: where looks are dear (an experiment, a long calculation) it pays in small questions already, where looks are as cheap as sums only in large ones.
**Limits:** made-up worlds, 3 parts, 4 operations a part; the sort of view told; the rival's own bookkeeping free; the finder's bill taken from 101 symbols (53 for the operations kind), not run inside the large worlds; exponents not refitted; a cleverer rival may exist, as the last one did.
Forecasts: #553 yes, #554 no, #555 yes.

## Review (20:54): established with caveats; the break-even size is not a property of the view
[The same reviewer](../reviews/REVIEW_VIEWS1.md) (last part; no longer a fresh eye, the rival was the reviewer's) replayed cells byte for byte and agreed with an own program at 241 symbols, then found a **still better rival**: a *walk* from both ends, one operation by lot at the newest place and on from there. It needs about half the looks where there are no exceptions. My bill against the best rival (three sums a place):
|exceptions|101|241|479|967|
|---|---|---|---|---|
|none|.43|.64 [.56, .74]|.84 [.72, .97]|.93 [.76, 1.09]|
|1 of 12 operations|.47|.59 [.51, .69]|.78 [.67, .90]|1.15 [.93, 1.35]|
|30% of places|.67|1.10 [.97, 1.22]|**1.44 [1.13, 1.70]** (60 worlds)|not run|
|50% of places|.76|1.13 [1.00, 1.22]|**1.93 [1.41, 2.38]** (40 worlds)|not run|
|70% of places|.60|.99 [.88, 1.07]|not run|not run|

(Best of all four rivals counted, the walk in most cells; [my reading](../../results/VIEWS1_review/z_best_rival_author.txt) of the reviewer's outputs; the two cells with fewer worlds were cut short for time.) **Clearly above 1 only in the two cells in bold. In the counterexample, one odd operation, not shown at any size.**

- **So "between 101 and 241 symbols in all five kinds" does not stand.** The walk is at the level estimated for ways that use no structure (about 1.5 s^1.5 looks; an estimate, not a bound, two cells lie a little below it). A rival that uses exchangeable operations was not tried.
- The view can be made better too (first the operations of parts that are still wrong, which the vote tells for free): with both sides improved break-even is again at about 100 to 240 symbols. Found afterwards, not registered, no confirmation.
- The column "9 a place" is an upper bound; a clean step needs only three products.
- **The sentence that stands:** the exponents (about 1 against 1.5) let one expect that finding and using the view pays in the end (drawn out, not refitted here); *where* depends on how well both sides are built, in our tries somewhere between 100 and more than 1,000 symbols.
