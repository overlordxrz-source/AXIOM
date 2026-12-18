# F021 reading: the F020 decomposition on a discretised F010 (prereg stamped 18:40:00 GMT; NOT yet reviewed)

Code: `experiments/f021_f010_decomp.py`. Runs: `run_small.jsonl`, `run_big.jsonl` (15 cells, all finished, slowest
0.4 s). Exact integer arithmetic.

|n|K|g|inputs|A|N|best optional-skip reader|remainder share of gap|
|---|---|---|---|---|---|---|---|
|3|2|2 / 4|10 / 35|= N|–|–|no gap|
|3|2|8|165|5/256|7/256|7/256|**1.00**|
|4|2|2|15|1/64|3/128|1/64|**0**|
|4|2|4|70|3/128|9/256|3/128|**0**|
|4|2|8|495|5/256|9/256|15/512|**.625**|
|4|3|2 / 4|15 / 70|= N|–|–|no gap|
|4|3|8|495|5/512|7/512|7/512|**1.00**|
|5|2|2 / 4|21 / 126|1/64, 3/128|7/256, 5/128|= A|**0, 0**|
|5|3|2 / 4|21 / 126|1/128, 3/256|3/256, 9/512|= A|**0, 0**|
|5|2|8|1287|21/1024|9/256|35/1024|**.933**|
|5|3|8|1287|5/512|9/512|15/1024|**.625**|

**Controls.**
- The no-skip reader equals N in all 15 cells.
- N approaches its continuum value 2^{-K}U(n−K) from below (g = 8: 87–94%).
- A at g = 8 is 68–78% of the manuscript's F(n,K). Restricting the query t to grid midpoints helps the decoder,
  so this model is a coarsening of F010, not F010.

**Skip census.** Type (b) never occurs, and neither does (a′). Every skippable situation is an exactly determined
coordinate (a).

## Forecasts, scored as worded
|#|p|outcome|
|---|---|---|
|D1 a gap in every cell with K ≥ 2, g ≥ 4|.85|**no** ((3,2,4) and (4,3,4) have no gap)|
|D2 type (b) never occurs|.90|yes|
|D3 g=8: remainder ≥ 50% of the gap|.80|yes (.625 to 1.00 in all five)|
|D4 g=2: remainder < 50%|.55|yes (0 in all three gap cells)|
|D5 A at g=8 within 25% of F for (4,2) and (4,3)|.60|**no** (68% and 78%)|
Brier .267; 3 of 5.

## What it means
1. **The same mechanism is classified differently at different resolutions.** At g = 8 the optimal reader is F010's
   own. For (3,2,8): read x2; if x2 ≤ 2/8, skip x1 (its range is *small*, not zero) and read x3; otherwise read x1.
   - On a coarse grid (g ≤ 4) the small ranges are zero, the skip is an exact (a) skip, and the remainder is 0.
   - On a fine grid the same act becomes a value-dependent choice, so it counts as remainder (c) (63–100%).
   - **So the F020 shares are not invariant under refining the domain.** They cannot serve as a cross-domain
     invariant as defined.
2. **This answers the "one deeper structure?" question for graded domains, as a hypothesis.** Exact predictability
   and exact irrelevance are the *zero-value boundary* of one continuous mechanism: an observation changes the
   value of information of the remaining reads, and the reader re-ranks them. The F020 types are where a value hits
   exactly zero. "Strategy switching" is the general case. F021 shows the boundary moving with resolution; it does
   not prove the unification. A graded decomposition (skip when a coordinate's remaining value is below that of its
   alternative) would make (a) and (c) one class by definition. That is why it was not built.
3. **For F010 specifically,** observations change only ranges, never weights (no (b), no (a′) in any cell). The
   whole adaptive gain is *graded predictability*: the "certification by order" of Corollary 2.8, now seen through
   this vocabulary.

**Scope.** Discretised model only (n ≤ 5, g ≤ 8, t restricted to midpoints), worst case. Not reviewed.
