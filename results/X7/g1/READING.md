# X7 G1 reading (practice seed 7710; protocol research/preregistrations/X7_G1.md, timestamped 03:04:47 GMT before the run)

Exit 0, 580 records, 30 s, one process. Summary: [summary.txt](summary.txt).

|draws complete of 20, by given fraction|.01|.02|.03|.04|.05|.075|.10|.15|.20|
|---|---|---|---|---|---|---|---|---|---|
|O (cube rotations)|0|0|0|0|1|13|17|**19**|20|
|Z24|0|0|0|0|2|16|**18**|20|20|
|Z2×Z12|0|0|0|0|4|17|**18**|20|20|

Every non-complete draw is *partial* (the fixpoint leaves empty cells); there are no refusals on correct givens, and 0 wrong cells were filled anywhere. Refusal targets at f = .40: O with 10% wrong givens, refused 20/20; random isotopes of O (all 20 non-associative), refused 20/20.

|forecast|prob.|outcome|hit?|
|---|---|---|---|
|H1 soundness|.97|0 wrong cells, 0 refusals on correct givens|yes|
|H2 O threshold ∈ {.04, .05, .075}|.55|.15 (13/20 at .075, 17/20 at .10)|**no**|
|H3 Z24 threshold below O's|.45|.10 < .15|yes|
|H4 10% wrong givens refused ≥ 19/20|.90|20/20|yes|
|H5 non-associative isotopes refused ≥ 19/20|.90|20/20|yes|
|H6 nothing completes at f = .01|.85|0/60|yes|

Brier .108 (5 of 6 hit).

**Reading.**
* The supplied tool is much stronger than the X7 draft assumed: told only "this is a group", pure deduction completes the cube group from 15% of entries in 19 of 20 draws, and from 7.5% in 13 of 20. The draft's "40%" was never measured and overstated the givens needed by about 2.7×. Completion rises steeply between 5% and 10%, slightly earlier for the abelian tables.
* **Where this engine gives no answer:** (a) givens at or below about 5% (partial fixpoints); (b) any table with wrong entries (it refuses even at 40%); (c) non-associative tables (refused).
* **Challenge to the X7 plan, before any learned-knowledge gate.** Each "refused" region has a cheap mathematical tool that might take it back, and these must be supplied as baselines first, or a learned-knowledge win would be a win over a deliberately weak tool:
  1. *Sparse givens:* propagation-forcing is not uniqueness. A backtracking solver (search on top of these rules) may show the completion is already unique, or nearly so, below 7.5%. Measure the uniqueness threshold with search before testing learned knowledge there.
  2. *Wrong givens:* a repair solver (find a largest consistent subset of givens, e.g. by deleting givens involved in contradictions, or a RANSAC-style sample-and-complete) may recover O from 10% errors. That is the strong baseline for the "noisy table" target.
  3. *Non-associative tables:* refusal is the correct answer for a "group" query. A learned rotation prior can only help if the task is changed (e.g. "complete this quasigroup built from rotations"). Then the right tool is a Latin-square solver without associativity, which must be the baseline.
* Next HRLR step: forecasts first, then the search-uniqueness threshold and the repair solver on practice seeds. Only targets that survive both qualify for an X7 learned-knowledge gate.
