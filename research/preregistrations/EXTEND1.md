# EXTEND1: can a system build a useful extension of its own language? (registered before the run, 24 December 2026)
*A calibration in a made world. Design and paper results: [LANGUAGE_EXPANSION](../designs/LANGUAGE_EXPANSION.md). Changed after [review](../reviews/REVIEW_LANGUAGE_DESIGN.md) and five practice rounds (fields 900000 to 960011, never counted; [outputs](../../results/EXTEND/practice/); what they changed is listed at the end). Program [extend.cpp](../../experiments/extend/extend.cpp), reader [read.py](../../experiments/extend/read.py).*

**World.** Functions of one name u, values 0 to 30, calculation modulo 31. Old words: u, the 31 numbers, +. A field has a secret scrambling table φ (a random permutation, not a line). A field = 10 training tables, fully known to every arm, and 20 test functions. A test function is asked at places in one fixed order; from the 6th answer on the first listed function that fits is proposed (one question each); not listed = 31 questions.
**What the examples cost:** 10 tables of 31 questions each, the same for every arm, so it cancels in every comparison. With calculation also equal, *functions solved* orders the arms by total bill.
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
*Verdicts of the system.* About the field: "common structure" if its word explains at least two tables, otherwise "nothing found". About 40 further functions, scored against the truth (10 lines, 10 short and 10 long expressions with φ, 10 noise): *before* the extension "outside my language" if the first four answers break equal differences, otherwise "inside"; *after* it "rule found" or "nothing found".
**What paper already says:** "outside" is provable, and wrongly missing it has chance 1/961. A line that is not listed is proved inside, so "too long, search on" is the right diagnosis there. For a *single* function outside, "too long" and "no structure" look the same: "nothing found". Only structure shared by several functions separates them. Two unrelated tables cannot explain each other by luck (about 10⁶ in 31³¹), so fields of pure noise test the code, not the idea. **Open is only the middle:** how much noise the system can stand.

**Part 2, a new abstraction.** φ is given. A secret helper h(x, y): a random expression of W words (φ, +, numbers, x, y; φ at least twice). Half of the functions use h. Training: h in expressions of 3 to 5 words, others 4 to 8 words. Test: harder, 5 to 7 words with h, others 8 to 14 words. W = 0 (no helper exists), 5, 7, 9, **11**, 13. No arm knows that a helper exists, its length or its shape, except that *one* helper with one or two places may be added.
|arm|what it is|
|---|---|
|plain|all of B on the old words|
|order|2/5 of B on the old words, then the frequencies of the *old* words learned from the explained training tables. Experience as an order only|
|order_x4|the same with 4 B (*longer exhaustive search*)|
|storeall, besttable|training tables as words (all; the most useful one)|
|editor|explained expressions with any one place, then any two places, replaced by anything of up to 5, 3, 4 words; the rest as *order*|
|compress|the helper that shortens the explained expressions most (Stitch's objective, own version)|
|**effect**|the helper, taken from the same candidates (the first 50 or so in the order of *compress*, as far as 1/5 of B reaches), that saves most search on the training tables|
|effect_part|the same, but only helpers with *one* place. Those are parts of solved expressions, stored: **reuse, not abstraction**|
|blind|helpers in order of length, not formed from experience; chosen by the same score, with shorter trial lists (a third) so that more helpers get a turn, 3/10 of B|
|foreign|*effect*, but its training tables come from a field with another h (*experience removed*)|
|hindsight|the candidate that turns out best on the test itself: ceiling for any better way of choosing (W = 9, 11). Part of its lead is automatic, because it is the best of about 50 looks at the test|
|told|h given, with the same kept list and learned order as *effect*|
Simplification needs no arm: merging equal functions and keeping the shortest does it for all.
**Part 3,** a helper with one place, W = 5, 7, 11; training with h 2 to 4 words, test 5 to 7. On paper storing and abstracting coincide there.

**Main test (one).** Part 2, W = 11, 200 fields (seeds 1000 to 1199), functions solved out of 20. *effect* passes if its lead over **each** of plain, order, storeall, besttable, editor, compress, blind and foreign is at least 0.5 on average with its 95% interval above 0. **Otherwise self-made helpers are dropped here and the world is not enlarged.** *order_x4* is reported, not part of the rule.
**Wording of a pass:** "forms a useful *abstraction*" only if *effect* also leads *effect_part* by at least 0.5 with its interval above 0. Otherwise: "reusing parts of solved expressions pays", which is possibility 1, not 2.
**Second test (recognition).** Part 1, 60 fields each: with 5 of 10 tables noise the verdict "common structure" in at least 80% of fields; with 7 of 10 in at least 60%. Controls, not tests: pure noise at most 1 of 60; no noise at least 55 of 60.
**Reported without a verdict:** all other lengths (60 fields each); *cautious* = effect if the net saving on the training tables is at least 5 bits, otherwise order (threshold fixed here); possibility 3 as two gaps: hindsight − effect (choosing better) and the share of fields with h itself among the candidates (finding better candidates).

**Forecasts** (ledger): main test passes .60. "Abstraction" (effect over effect_part) .50. *blind* within 0.5 of *effect* at W = 7: .75. *effect* below *plain* at W = 0: .85. *effect* below *order_x4* at W = 13: .55. Recognition with 5 noise tables reaches 80%: .65; with 7 reaches 60%: .50. In part 3 *effect* leads *storeall* by less than 0.5 on average over W = 5, 7, 11: .55.

**Complexity.** The claim "changes the complexity of future problems" is allowed only if the calculation the helper is worth grows with the length W. *order_x4* gives one point: a helper about as good as four times the calculation is a *factor*, not a new growth law.

**What a pass would and would not mean.** A pass: under these supplied rules a system can form, from its own solved problems, an abstraction that no solved problem shows as such and that pays at an equal total bill. Supplied: "one helper, one or two places, cut from solved expressions", the world, the easy-to-hard step from training to test. No new idea: library learning is known ([X9 prior art](../prior_art/X9_HIGHER_ORDER_LIBRARIES.md)). Not covered by any outcome: natural problems, existing tools (Stitch and DreamCoder are not on this Mac, own version of the objective only), improving the mechanism itself.
**Separately falsifiable, untouched by either outcome:**
- *Representation discovery* (this project's capability 3): counts against it if, in a natural collection, the best rival with the same questions and total does as well once helpers may be defined by all.
- *HRLR:* counts against it if finding a relation in language-free form gives no lead over the same system without that step.
- *Vagalinski Conjecture:* keeps its own test in the repository; nothing here bears on it.

**What the practice rounds changed:** plain search solved 90% at first, so test functions became harder than training functions; helpers are chosen by search saved, not by the number of tables explained; experience used as an order beat helpers in round 2, so all arms list by probability and *order* became a main rival; φ became a permutation because random tables lose information when nested; *foreign*, *hindsight*, W = 0 and all-noise fields were added. In the last round (12 fields, W = 11) *effect* led by 1.25 to 2.3, *plain* being the closest: the choice of W = 11 as the main test was made after seeing this. In a fifth round (10 fields) after *told* had been given the same kept list and order, *effect* led *plain* by 1.0 ± 1.9 and *effect_part* by 1.0 ± 0.8, so 200 fields instead of 100.

*Asked for by the outside review of 24 December ([text](../external/2026-12-24_CHATGPT_119040_REVIEW.md)):* the reordering rival and the blind short-helper search are frozen here before the run; forming, ranking, running and checking are charged.

**Added after run and review, 24 December (nothing above was changed):** the registration lacks a strong rival, search from both ends. The registered pass stands; what it means is much less. [Reading](../../results/EXTEND/READING.md).
