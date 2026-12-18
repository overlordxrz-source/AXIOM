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
1. **The same mechanism is classified differently at different resolutions.** In (3,2,8) the optimal reader is
   F010's own: read x2; if x2 ≤ 2/8, skip x1 (its range is *small*, not zero) and read x3; otherwise read x1.
   - On a coarse grid (g ≤ 4) the small ranges are zero, the skip is an exact (a) skip, and the remainder is 0.
   - On a fine grid the same act becomes a value-dependent choice, so it counts as remainder (c) (63–100%).
   - **So the F020 shares are not invariant under refining the domain.** They cannot serve as a cross-domain
     invariant as defined.
2. **The "one deeper structure" reading. This is known framing, not our hypothesis** (see the advisor check
   below). Exact predictability
   and exact irrelevance are the *zero-value boundary* of one continuous mechanism: an observation changes the
   value of information of the remaining reads, and the reader re-ranks them. The F020 types are where a value hits
   exactly zero. "Strategy switching" is the general case. F021 shows the boundary moving with resolution; it does
   not prove the unification. A graded decomposition (skip when a coordinate's remaining value is below that of its
   alternative) would make (a) and (c) one class by definition. That is why it was not built.
3. **For F010 specifically,** observations change only ranges, never weights (no (b), no (a′) in any cell). The
   whole adaptive gain is *graded predictability*: the "certification by order" of Corollary 2.8, now seen through
   this vocabulary.

**Scope.** Discretised model only (n ≤ 5, g ≤ 8, t restricted to midpoints), worst case. Not reviewed.

## Checks added after the advisor's review (same day, before independent review)
`experiments/f021_trees.py` prints the first two levels of an optimal tree (`trees.txt`).
- **Coarse cells (4,2,4) and (5,2,4), remainder 0:** read x2. x1 is skipped (x3 read instead) **only at x2 = 0**,
  where x1 is exactly determined. Everywhere else x1 is read.
- **Fine cells (5,2,8) and (4,2,16):** read x2, then skip x1 whenever x2 ≤ 2/8 (respectively ≤ 4/16), and read x1
  otherwise. The threshold stays near 1/4 in value as the grid refines. The exactly-determined case (x2 = 0) is a
  shrinking part of it, so the remainder is dominated by the same skip.
- Only two levels were printed. Other changes of order deeper in the tree are not excluded.
- **Resolution curve for (4,2):** remainder share 0, 0, .625, .667 at g = 2, 4, 8, 16 (`run_g16.jsonl`; 4,845
  inputs; A = 13/512, N = 19/512).

**Prior art for item 2.** Re-ranking the remaining reads by their value of information, with exact predictability
and exact irrelevance as the cases where that value is zero, is standard decision theory: Howard's value of
information (1966), and in sequential form the adaptive-submodularity and adaptivity-gap literature already listed in
research/foundations/H1/F010_NOVELTY.md. Recorded as **known framing**. What F021 adds is only the small
observation that the exact (a)/(c) boundary moves with the resolution of the domain.

**Consequence: the planned next step is WITHDRAWN.** Testing whether the (a)/(b)/(c) shares are an invariant across
Boolean formulas and shortest paths would measure the definition, not the domains. The shares are not stable
under refining a single domain.

## After independent review (2026-12-18, [REVIEW_F021](../../research/reviews/REVIEW_F021.md)): established with caveats
The replay matches in all 16 cells. The reviewer's own exact implementation matches in 8 cells. For K = 2 the tree
check is complete (two levels): the graded skip is forced, and adding that one skip closes the whole gap.
Corrections:
- **Depends on the t grid.** The headline numbers ("63–100%", threshold "near 1/4") hold for **t restricted to
  midpoints**. With grid points included in t (`experiments/f021_fullt_check.py`, author's own check, output in
  `fullt_check.stdout`):
  - the g = 8 shares fall to about .50–.58 (reviewer), .50 in the author's cells;
  - the threshold falls to about 1/8 (3/16 at g = 16, reviewer);
  - (3,2,4) and (4,3,4) then have gaps, with remainder 0. **Both D1 misses are artefacts of the midpoint choice.**
  - What survives either way: remainder 0 on coarse grids, positive on fine grids, and a threshold that stays
    positive as the grid refines. So the shares still change with resolution.
- **C1, K = 3:** skipping x1 never closes the gap there. The act is "after reading x1, skip x2 when x3 is small",
  the same act moved to the tail.
- **C2:** in K = 2 cells, "skip x3 when its range is ≤ 5/8" closes the gap equally well. Calling the act "graded
  predictability" depends on the order of the list; it is an interpretation, not a result.
- **C3:** in (3,2,8) the skip is forced only at x2 = 1/8; at 2/8 either read is optimal.
- **Citation pointer:** research/foundations/H1/F010_NOVELTY.md does **not** list adaptive submodularity or Howard
  (1966). Both are cited from memory and were not read this session. The VOI framing is still recorded as known,
  but unverified as cited.
