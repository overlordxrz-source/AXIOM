# Review of MAPS1 (24 December 2026)
*Independent reviewer, no stake; own code, `carry.py` not imported. Reviewed: [the check, 4d](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md), [registration](../preregistrations/MAPS1.md). Scripts named in brackets are not in the repository but in `/private/tmp/claude-501/s/578582102183/scratchpad/review_maps1/` (temporary).*

**In short**
1. **A (experience pays) holds,** recomputed and repeated on 400 new lives per cell.
2. **B (telling parts apart) is "no",** for six cells and for five, under either reading of "below 1".
3. **C is "yes" only as registered. As worded in point 4 it falls.** The rival *edit* was built weak: a whole formula was one place to redraw. If it may change one word at a time, as *parts* and *whole* can, it beats *parts* in all five main cells: clearly in three (8 to 12%), by only 4% in "full, words" and "wide, words". The five cells share seeds and orders.
4. Several sentences in points 1 to 4 need correction (list below). The capability label is fair.

## 1. The figures, from the raw file [recompute.py, own bootstrap, 10,000 resamples]
- All 15 ratios and intervals in the table are right. Unrounded, "=" parts / whole is .975 [.948, 1.003].
- B: by point estimate four of the five distinct cells (four of six) are not below 1; by my interval all five, "=" only just (on my fresh lives "=" is below 1: .97 [.95, .99]). "No" needs three. A: all below 1. C as registered: all below 1. The "broken" rule did not fire (2.9 to 4.4).
- The cells are not independent repeats: they share seeds and orders, and the fresh bill is the same number in both ways of bookkeeping.

|sentence in 4d|what the file says|
|---|---|
|"About 38,500 draws fresh"|**wrong for "wide": 35,436.** Range 35,400 to 38,600|
|"10,400 to 13,300 with experience"|right for *parts* only; *whole* 10,300 to 13,600|
|"two thirds to four fifths is the first three kinds"|right for *parts* (.69 to .78) and *whole* (.68 to .80); *everything* .57 to .64. Partly built in: *whole* and *parts* use nothing from a single find, so kinds 1 and 2 cost the full fresh price|
|"the later ones become 10 to 30 times cheaper"|**too strong.** True for kinds 8 to 10 (*parts* 10 to 31, *whole* 10 to 37). Kind 4: 3.5 to 5.3 times. Kinds 4 to 10 together: 6.6 to 11 times (*parts*)|
|goal blocks 1.10 to 1.19|right, all intervals above 1. Left out: blocks by exits, where *parts* wins once (full, words .95 [.93, .97]) and loses in "=" (1.08) and full, pair (1.04)|
|control: *parts* 3 to 4 times|2.9 to 4.4, right|
|control: *whole* 2.5 to 4 times|means right (2.5 to 4.0), but **a few disasters make them**: the dearest 10 of 200 lives carry 50 to 69% of the bill. Typical life 1.07 to 1.08 times fresh; intervals as wide as [1.9, 6.9]. For *parts* the typical life is 2.2 to 2.9 times: the harm is general|
|half and half: 1.07, "gives up about 40%"|1.07 to 1.08; 35 to 44% dearer than *parts*, 33 to 35% dearer than *everything*, the arm it is mixed from|
|"=" blocks by exits, edit better, 1.26|right, [1.23, 1.30]|
|*told* about twice as cheap; halves the control|2.13 to 2.22; .50 to .53, right|

- **"Nothing was gained last night because there was only one kind to earn the practice back": not supported.** Here one earlier kind already saves 40 to 46% on the next (*everything*), unless that earlier kind is dead ends: then 0 (ratio .98 to 1.05, 39 lives per cell) [firstkind.py]. Last night practised dead ends. So *the wrong kind of practice* is the likelier reading; that is my inference, last night's runs (another builder, 4,000 draws of practice) were not repeated.
- "It trusts too soon" is supported: after three finds with one goal, *parts* gives the operation word the strongest trust in 99% of cases, against 5 to 8% after three mixed finds [trust.py].

## 2. The world and my own simulation
- Rules [soundness.py, sound_more.py; own executor, own path code, own maps]: up to 60 listed rules per kind and language, all sound except 2 of 60 twice ("4 exits, max", rules that also cut an exit: lucky, at most 6 of 96 there). Random unlisted rules: 0 accepted. One-word changes: 16 of 1,800 passed three maps, all for "3 exits, max"; the ones retried fail on half of 12 maps. The counts are sound enough.
- Blind luck per kind agrees exactly in all three languages. My exact chances for the word-level editor agree with real redrawing (12 comparisons, largest 1.9 standard errors), and full redrawing equals *fresh* [sim.py check].
- 400 lives per cell, seeds 900000 to 900399 [sim.py, readsim.py]: parts / fresh .35 .30 .32 .29 .30; parts / whole .97 [.95, .99], 1.01, 1.03, 1.00, 1.02; parts / edit .85 .87 .83 .89 .84. The published sizes are confirmed.

## 3. Fairness, and the attack on C
- No leak found by reading: only *told* touches the rules of the current kind when choosing. Kind names, maps and later kinds are not used.
- **The handicap of *edit*.** To turn a + b into max(a, b) it must redraw the whole formula (1 in 80 for a given one); *parts* learns operation and leaves separately. My rivals were all written before the first run; same menu, same way of choosing:

|random order, ratio of mean bills|"="|full, words|full, pair|wide, words|wide, pair|
|---|---|---|---|---|---|
|**parts / word-level edit**|**1.12** [1.09, 1.16]|**1.04** [1.01, 1.08]|**1.09** [1.04, 1.13]|**1.04** [1.01, 1.07]|**1.08** [1.05, 1.11]|
|whole / word-level edit|1.16|1.04|1.06|1.04|1.06|
|parts / word-level edit, equal mix of the four strengths, from the first find on|1.53|1.67|1.63|1.67|1.64|
|word frequencies with the same mix and start / that editor|1.49|1.48|1.44|1.47|1.42|

- So with equal treatment on both sides stored rules, edited, are cheaper, by 4 to 11% in the registered style and by 29 to 33% in the best form I tried. In blocks by goal *parts* is 18 to 37% dearer; in blocks by exits level in two cells, dearer in three.
- Replaying old rules first (draws charged) [sim2.py, readsim2.py]: useless in "="; in full and wide *parts* gets 3 to 5% cheaper, the coarse *edit* 1 to 2%. It does not rescue the coarse *edit* (parts / replay + edit .84 to .90; with replay on both sides .81 to .86). With replay on both sides, *parts* against the word-level editor loses in "=" (1.12) and "full, pair" (1.06 [1.03, 1.10]) and is level in the other three (.99 to 1.02). *My first version learned a replayed rule twice, which spoiled the choice of strength; those figures are discarded.*
- A fresh floor makes the word-level editor 8 to 13% dearer, so its absence was no handicap.
- *Whole* and *parts* are held back by ignoring a single find: an equal mix of strengths from the first find on is 5 to 13% cheaper than *whole*. Separate groups do not win there either (1.04 to 1.13), so B stands.
- *Edit* was never run in the scrambled control. Mine [control.py] hides only part of the words, so it does not fill the gap: against fresh, *whole* 1.06 to 1.26, *parts* .86 to 1.06, *everything* .70, coarse edit .73 to .77, word-level edit .59 to .64.

## 4. "At most twice the draws"
Right for **expected** draws, per kind and for the whole life: the mixture finds a rule at least half as often as fresh does, and the fresh price of a kind does not depend on the past. Every row of the raw file obeys it (largest 1.79). It is not a promise for one lucky or unlucky life. The price can be lower than stated: half fresh, half *whole* costs 15 to 19% more than *whole*, not 40%.

## 5. Capability
"2 at most, no new representation" is fair. With section 3 it should be said more plainly: *in random order, stored rules plus word-by-word editing (capability 1 with editing) save at least as much*, so the gain is no evidence for more than that. "Later kinds are combinations of parts already seen" is true late, not early: exits and goal both met before in 12% of cases at kind 3, 47% at kind 5, 86% at kind 8 [novelty.py].

## Not checked
All rules one by one; `test_carry.py` was read, not rerun; other worlds, sizes or draws of kinds; the full control for the editors; last night's runs themselves; "for the first time in these map toys".
