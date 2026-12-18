# F010j · Does a reader beat 1/160 at (5,4)? (forecast before any code, 2026-12-18)

Known: 1/168 ≤ A(5,4) ≤ B(5,4) = 1/160 ([F010_ADAPTIVE_K23](../../research/foundations/H1/F010_ADAPTIVE_K23.md), reviewed). The grid game at G = 10 gives 7/1280 < 1/160 on the same grid as the reviewer's reader.

Plan: read out the grid-optimal policy at G = 10 (first index; then index as a function of values read). State it as a continuous reader with thresholds. Estimate its continuous regret as sup over worlds of fibre regret, with fibres evaluated exactly at vertices and the world searched on fine grids plus local refinement. **A search over worlds gives a lower estimate of a reader's regret, not a proof.** A proof of an upper bound would need a case analysis.

* J1 (.70) The grid-optimal policy's first read is not a₁ (the reviewer's reader reads a₁ first at K = 4).
* J2 (.35) A continuous reader built from the G = 10 policy has estimated regret < 1/160 (searched sup).
* J3 (.50) If J2 holds, a reader whose estimated regret ≤ 1/168 · 1.02 exists among those tried (i.e. near the one-world bound).
* Stop rule: if no reader built in this session estimates below 1/160, record the bracket as open and do not claim either direction.

## Scoring (2026-12-18)
* J1 (.70) hit: the grid-optimal first read is a₂ (G = 5 and G = 10).
* J2 (.35) hit: the read-a₂-first reader has regret ≤ 1/168 < 1/160, by proof ([note](../../research/foundations/H1/F010_ADAPTIVE_K4.md)), and its search estimate is 1/168.
* J3 (.50) hit: it equals the one-world lower bound 1/168, so A(5,4) = 1/168.
Brier (.09 + .4225 + .25)/3 = .254. Not yet reviewed.
