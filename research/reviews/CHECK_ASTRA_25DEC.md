# Check of Astra's review of 25 December 2026
*Own programs and outputs: [results/ASTRA_25DEC/](../../results/ASTRA_25DEC/). Labels: proved, recomputed (from committed logs), measured (new run), read, assumed.*

**In short.** Every number of Astra's that I could recompute is right. One sentence is too strong (unseen triples), one of ours too (sortedness).

|point|Astra|did we have it?|
|---|---|---|
|1 METHOD1|right; a stronger test exists|partly|
|2 DEPTH1, BLOCK1|right with a limit|yes|
|3 ROUTE1|bank, formula, p floors right; "cannot certify" wrong for short runs|no|
|4 Decoy|right with limits; diagonal alone misleads, as Astra partly says|mostly|
|5 Two cost tables|right, proved|yes, but our rule ignores it|
|6 Sortedness|right, holds more widely|failure yes, repair no|
|7 Cheaper search|right; 36.3% on our Mac|substance yes|

**1. METHOD1** (recomputed). 8 of 9, 0 of 7, .000699, six of six, 1/64: right.
- *Fair?* As a test, yes (proved): "both solved" stays the same when the arms are swapped. As an effect size it covers these six only.
- *The other six:* 502 left only (ab); 503, 505 middle only (bc); 512 middle only (not identified); 507, 511 neither. None opposes.
- *Better:* all 12 starts, nothing selected: bc first after middle practice only 8, after left only 0, p = 1/256.

**2.** (recomputed) 0, 0, 0, 6, 9, 10 of 10; 7 of 7 against 0 of 12; seven of seven pairs; 3 block-5 solvers. Missing there, present in ours: the wide network had the costly form; without selection 5pt was learned by 10 of 12 against 0 of 12 starts.

**3. ROUTE1.**
- *Not one bank reversed:* right (read in the code). The difference is small: each of 3,600 pairs appears about 1,420 times per phase; the counts differ by 1.5% of the rows (measured).
- *Formula:* right within .0011 (random draws replayed; assumed: same torch).
- *p floors*: right. **Our registration allowed 6 pairs, with which its rule could never pass.** Harmless: 8 were usable.
- *"It cannot certify transfer to unseen triples":* **wrong for short runs.** Least share right on unseen = (right - seen) / (1 - seen), on the 4,000 test questions (measured):

|step .003|runs|least share right on unseen|
|---|---|---|
|dab, dbc|32|above .62 in 27, above .9 in 13; nothing shown in 5 (670 updates or more)|
|abd, bcd|32|.92 to 1.00 in all|
|dac|16|nothing shown in 8|
|untrained start|24|nothing shown in 17, never above .5|

"Unseen" means in the new training. This compares no arms.
- The double call was run on pilot seed 1 only (read).

**4. Decoy** (exact).
- 1 against 1.5 and log2 M bits: right. "Arbitrarily large" holds only against a newcomer that never learns; one that remembers its first find loses .5 once. That is our limit of ℓ bits (CARRIED_OVER, 2).
- Already ours: yes/no solvers are orders (5b); measure the kept length (7); the flat world, which catches this decoy. New: WIPE1's store "mechanism" can itself hold an order; the matrix of practice against test worlds.
- *The diagonal catches the decoy* (matched 1, swapped 2, fresh 1.5) *but alone misleads twice:* an order useful in every world looks like a general gain (1.5, 1.5, fresh 2; Astra's priority-only rival or our flat world catches it); a real method fitting one world looks like a preference (11 against 43.5). With yes/no replies nothing can be crossed (3 candidates: 6 finders, the 6 orders); then Astra's "label it joint" applies.

**5. SAME_MAP. Proved:** B-A is u-2v in I, 3(u-2v) in II; C-B is 4u-2v in both. For v > 0, B beats A (u < 2v) or C (u > v/2), so these two signs settle winners and ties. For v = 0, A wins alone, or all tie. ∎
Field II is field I with A moved to B + 3(A-B), plus (2,0,2) for all. The 3 is exactly the review's hidden number. SAME_MAP section 3 still compares tables.
**Measure:** if every method wins somewhere, two maps are the same exactly when the pairs sharing a border line correspond and each such pair's cost difference agrees up to a positive factor (proved: only such lines bound a region). Degree: share of the price triangle with another winner.

|pair|same|other winner|
|---|---|---|
|Astra's|yes|0|
|I in other units, renamed|if units are free|.40|
|I, one cost 3 → 3.2|no|.027|
|120 unrelated pairs, two cost models|-|under .05 in 1 of 120 each|

*Trap:* scaling columns to 0..1 brings the hidden number back (Astra's pair: .024). The review's "86%" was computed that way (read).

**6. Sortedness. Proved** (exact arithmetic, non-empty pieces): both pieces sorted: the rule asks last_L <= min_R, right. One unsorted: it errs exactly if min(last_L, min_R) = 0. So it holds for **all whole numbers except 0**, negative ones too (608,400 pairs checked). The replacement is ok_L·ok_R·[last_L <= min_R], right for all whole numbers.
*Our sentence is not fair:* outside their 0/1 lists 0\*1\*, count-1s and 0after1 fail as well (measured: [-2],[-2]).

**7. Search.** Decisions cannot change (proved from the code: the listing draws no random numbers; without need of a companion nothing reads it). Astra's saving, 3,795 million, but of 10,459: **36.3%** (calculated from arm 0; the author's run, read afterwards, agrees on every loop).

|loops|saving|
|---|---|
|11 finds without companion|98 to 99.9% (3,331 to 16 million)|
|7 finds with companion|0|
|4 misses|mps-p 75%, others 0|

One percentage is no fair headline.

**Slips of mine:** some single-file searches lacked the exclusion words. No forbidden file was opened.
