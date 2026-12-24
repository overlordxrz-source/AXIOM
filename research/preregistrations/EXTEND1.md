# EXTEND1: can a system build a useful extension of its own language? (registered before the run, 24 December 2026)
*A calibration in a made world. Design and paper results: [LANGUAGE_EXPANSION](../designs/LANGUAGE_EXPANSION.md). Changed after [review](../reviews/REVIEW_LANGUAGE_DESIGN.md) and four practice rounds (fields 900000 to 950001, never counted; what they changed is listed at the end). Program [extend.cpp](../../experiments/extend/extend.cpp), reader [read.py](../../experiments/extend/read.py).*

**World.** Functions of one name u, values 0 to 30, calculation modulo 31. Old words: u, the 31 numbers, +. A field has a secret scrambling table φ (a random permutation, not a line). A field = 10 training tables, fully known to every arm, and 20 test functions. A test function is asked at places in one fixed order; from the 6th answer on the first listed function that fits is proposed (one question each); not listed = 31 questions.
**One total for everybody:** B = 1,000,000 calculations per field, everything included: listing, explaining the training tables, forming and testing candidates (31 per two-place table), edits. Equal functions are merged. Words are listed in the order of their probability; without experience every kind of word is equally likely.

**Part 1, a new word from outside.** φ is not known; nothing in the training tables can be written in the old language. W = 0, 3, 5, 7 or all 10 training tables are pure noise.
|arm|the new word|
|---|---|
|random; first|a random table; the first training table|
|first_x4|the first training table, four times the calculation (*longer search*)|
|storeall|all 10 tables become words|
|best|the table that explains most of the others|
|rebased|starts from *best*, then tries every short function of it as the word instead|
|told|φ|
*Verdict of the system:* "common structure" if its word explains at least two tables, otherwise "nothing found". Also asked of 10 expressions of 15 to 20 words and 10 new noise tables.

**Part 2, a new abstraction.** φ is given. A secret helper h(x, y): a random expression of W words (φ, +, numbers, x, y; φ at least twice). Half of the functions use h. Training: h in expressions of 3 to 5 words, others 4 to 8 words. Test: harder, 5 to 7 words with h, others 8 to 14 words. W = 0 (no helper exists), 5, 7, 9, **11**, 13. No arm knows that a helper exists, its length or its shape, except that *one* helper with one or two places may be added.
|arm|what it is|
|---|---|
|plain|all of B on the old words|
|order|2/5 of B on the old words, then the frequencies of the *old* words learned from the explained training tables. Experience as an order only|
|order_x4|the same with 4 B (*longer exhaustive search*)|
|storeall, besttable|training tables as words (all; the most useful one)|
|editor|explained expressions with any one place, then any two places, replaced by anything of up to 5, 3, 4 words; the rest as *order*|
|compress|the helper that shortens the explained expressions most (Stitch's objective, own version)|
|**effect**|the helper, taken from the same candidates, that saves most search on the training tables|
|blind|helpers in order of length, no experience, chosen like *effect*|
|foreign|*effect*, but its training tables come from a field with another h (*experience removed*)|
|hindsight|the candidate that turns out best on the test itself: ceiling for any better way of choosing (W = 9, 11)|
|told|h given|
Simplification needs no arm: merging equal functions and keeping the shortest does it for all.
**Part 3,** the same with a helper with one place, W = 5, 7, 11. On paper storing and abstracting coincide there.

**Main test (one).** Part 2, W = 11, 100 fields (seeds 1000 to 1099), functions solved out of 20. *effect* passes if its lead over **each** of plain, order, storeall, besttable, editor, compress, blind and foreign is at least 0.5 on average with its 95% interval above 0. **Otherwise self-made helpers are dropped here and the world is not enlarged.** *order_x4* is reported, not part of the rule.
**Second test.** Part 1: "common structure" in at most 5 of 100 fields of pure noise, and in at least 95 of 100 fields without noise.
**Reported without a verdict:** all other lengths; *cautious* = effect if the net saving on the training tables is at least 5 bits, otherwise order (threshold fixed here); possibility 3 as two gaps: hindsight − effect (choosing better) and the share of fields with h itself among the candidates (finding better candidates).

**Forecasts** (ledger): main test passes .70. *blind* within 0.5 of *effect* at W = 7: .75. *effect* below *plain* at W = 0: .90. *effect* below *order_x4* at W = 13: .45. *compress* loses to *effect* by at least 0.5 at W = 11: .80. Second test, noise half: .80; other half: .85. In part 3 *effect* leads *storeall* by less than 0.5 on average over W = 5, 7, 11: .75. *hindsight* leads *effect* by at least 0.5 at W = 11: .60.

**What a pass would and would not mean.** A pass: under these supplied rules a system can form, from its own solved problems, an abstraction that no solved problem shows as such and that pays at an equal total bill. Supplied: "one helper, one or two places, cut from solved expressions", the world, the easy-to-hard step from training to test. No new idea: library learning is known ([X9 prior art](../prior_art/X9_HIGHER_ORDER_LIBRARIES.md)). Not covered by any outcome: natural problems, existing tools (Stitch and DreamCoder are not on this Mac, own version of the objective only), improving the mechanism itself.
**Separately falsifiable, untouched by either outcome:**
- *Representation discovery* (this project's capability 3): counts against it if, in a natural collection, the best rival with the same questions and total does as well once helpers may be defined by all.
- *HRLR:* counts against it if finding a relation in language-free form gives no lead over the same system without that step.
- *Vagalinski Conjecture:* keeps its own test in the repository; nothing here bears on it.

**What the practice rounds changed:** plain search solved 90% at first, so test functions became harder than training functions; helpers are chosen by search saved, not by the number of tables explained; experience used as an order beat helpers in round 2, so all arms list by probability and *order* became a main rival; φ became a permutation because random tables lose information when nested; *foreign*, *hindsight*, W = 0 and all-noise fields were added. In the last round (12 fields, W = 11) *effect* led by 1.25 to 2.3, *plain* being the closest: the choice of W = 11 as the main test was made after seeing this.
