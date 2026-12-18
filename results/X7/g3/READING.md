# X7 G3 reading · the "told" ceiling (protocol research/preregistrations/X7_G3.md, timestamped 04:18:38 GMT before the run)

Exit 0, stderr only the timing line, 150 records, 217 s.

## Deviation (disclosed): helper fixed after the stamp
The registered helper `told_table` (which rebuilds the unique table to compare it with T) searched without
propagation, and it stalled on record 8 for over 30 minutes.
- The run was stopped. Its 7 records are kept as `results/X7/g3_aborted_v1/`.
- `told_table` now reuses the propagating search of `count_sigma`. The counting code is unchanged; the only
  other change is an optional argument that records the first σ.
- The rerun is deterministic. Its first 7 records are identical to the aborted ones apart from timing, and its
  deduction outcomes equal G2's on all 50 paired instances.
- New helper file SHA-256 prefix: a25f0023f33ea92b.

## Results
**(A) G2's 50 instances, paired with z3 untold:**
|f|told unique|told multiple|z3 untold|cross-tab (told, z3)|
|---|---|---|---|---|
|.04|7|3|10 timeout|(unique, timeout) 7; (multiple, timeout) 3|
|.05|7|3|4 unique, 2 multiple, 4 timeout|(u,u) 4; (u,timeout) 3; (m,m) 2; (m,timeout) 1|
|.06|8|2|8 unique, 2 multiple|(u,u) 8; (m,m) 2|
|.075|10|0|10 unique|(u,u) 10|
|.10|10|0|10 unique|(u,u) 10|

**(B) Grid, fresh seed 7730, 20 draws:** told unique at .01: 0; .02: 0; .03: 1; .04: 10; .05: 16. Deduction
completes 0, 0, 0, 0 and 2. Every "unique" reconstruction equals T. "None" never occurs on O givens.

## Forecasts, scored as worded
|id|prob.|outcome|hit?|
|---|---|---|---|
|T1 soundness|.98|0 none, all unique = T|yes|
|T2 (A) told-unique ≥ 48/50|.70|42/50|**no**|
|T3 (B) f=.05 ≥ 19/20|.75|16/20|**no**|
|T4 (B) f=.02 ≤ 3/20|.80|0/20|yes|
|T5 told threshold ≤ .05|.75|no f in the grid reaches 19/20|**no**|

Brier .331. 2 of 5 true. Overconfident: the practice probe gave 5/5 at .05, and the counted rate is 16/20.

## Reading
* ~~**Being told "it is O" added no information wherever z3 decided.** In all 36 paired instances where z3 gave a verdict, told and untold agree (32 unique, 4 multiple; unique-as-group ⇔ unique-as-O), and no instance is unique as O but multiple as a group.~~
  **Corrected by the author before review (2026-12-18), because the 36/36 agreement is mostly forced by logic:**
  - If the completion is unique as a group, it is unique as O, because the true table T is itself an O-table.
    So the 32 unique agreements hold **by construction**.
  - The only cell that is not forced is "multiple as a group". There, told could have been unique, if the other
    group tables were of non-O groups. It happened in **4 of 4** such instances (two each at .05 and .06): every time,
    the alternatives included another copy of O. That is the whole empirical content, and n = 4 is tiny.
  - The told advantage is real where z3 timed out (.04: 7/10 told-unique; .05: 3 more). Whether it is information or
    only compute there is **unknown** until those instances are decided without a time limit.
* **Consequence for X7 and HRLR.** On sparse givens, "which group it is" is a speed-up, not missing information, at
  least on these instances. If the timeout instances behave like the 4 decided multiple ones, a learned component that recognises O earns credit only as compute saved (not yet shown, n = 4),
  at equal correctness. The metric (learned − untold)/(told − untold) must be scored in time-to-correct-answer, not
  in accuracy with unlimited compute.
* ~~**The told threshold is about .05, in a band from .04 to .05:** 10/20 at .04 and 16/20 at .05, on a fresh
  seed.~~ *[Review correction 7: by the preregistered ≥ 19/20 definition the told threshold is **above .05** (16/20 at .05).]* The untold-z3 threshold is about .06 to .075, and deduction's about .075 to .10. The honest band where
  recognition matters is narrow: f ≈ .04 to .06.
* Open: whether a z3 run without the 240 s limit would decide the .04 instances the same way (does information
  equal compute there too?). That is a bounded, slow check. Run it before any gate that claims an information gain.

## After independent review (2026-12-18, [REVIEW_X7_G2_G3](../../../research/reviews/REVIEW_X7_G2_G3.md))
G3's numbers are **established**: the full rerun is identical apart from timings. The joint claim was **not established
as argued** (the author's correction above was incomplete). It is now settled by the reviewer's own computation:
- **Of the 14 z3 timeouts, 4 are multiple as a group by logic** (told multiple implies untold multiple), so only 10
  were open. The reviewer's classification solver (all 15 groups of order 24, built and checked pairwise
  non-isomorphic; now `experiments/x7_groups24.py` and `x7_classify_decide.py`) decided all 10 in ≤ 1.3 s, and all
  10 are **unique as a group**: f = .04 draws 1, 2, 4, 5, 7, 8, 9, and f = .05 draws 4, 8, 9. A z3 run with each
  group's table fixed agrees on .04 draw 8. The author checked the 15-group construction again (15 tables, no
  invariant ties, relabelled-copy controls pass).
- **No group other than O fits at f ≥ .04, in 90 of 90 instances.** So told and untold have the **same solution
  sets** there, not just the same verdicts. "Which group" adds information in exactly one counted instance:
  grid f = .03, draw 14.
- **Corrected statements** (corrections 1, 3, 4):
  - The untold *uniqueness* rates equal the told rates. What was called the "untold threshold .06–.075" is **z3's
    decision threshold**, not a uniqueness threshold.
  - **For information, the recognition band is empty at f ≥ .04.** For compute it exists only against z3 (≥ 240 s
    against about 0.02–0.2 s). Against classification-based search (≤ 1.3 s) the gap is about 1 s.
  - The commit message of 128b413 ("'which group' is a compute shortcut, not information") claimed this before it
    was shown. It is now shown for f ≥ .04, by the reviewer's computation and not by the G3 argument.

**Consequence for X7.** On sparse givens of O, a learned "recognise the group" component cannot add correctness at
f ≥ .04, and its possible speed credit is about 1 s against a conventional classification solver. **This target is
closed for the learned-knowledge gate.** It remains only at f ≤ .03, where almost nothing is unique even when told
(1/20 at .03).
