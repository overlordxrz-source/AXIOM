# X4b · Does the learned LAW decide which tables a wheel body serves, and can a mixed set find the right one by trying?

DRAFT until stamped. Follows [X4a](../experiment_reports/X4a.md) and its review's exploratory test. One-layer transformer, not HRLR.

**Sources.** Same wheel, sensors and recipe as X4a; only the law differs. *sum* u+v, *neg* −(u+v), *diff* u−v, all mod one turn. 6 valid bodies each, seeds from 5100, 5200, 5300; stopping and validity as X4a (48-candidate competence ≥ .98 to stop, ≥ .95 valid).

**Targets**, opaque relabelled tokens, 40% given, a third for validation: *add* x+y, *neg* −(x+y), *sub* x−y mod 48, two fresh relabelings and splits each; one isotope of Z48 that matches nothing. X4a's procedure, three embedding starts per body and target, the same starts for every body.

**Measure.** Accuracy on entries whose mirror was not given. Body score on a table: mean over its two relabelings of the start chosen by validation among three.

**Choosing.** Set i = {sum_i, neg_i, diff_i}. For each target all nine tries run 500 steps; the try with the best validation so far is finished. Nothing tells the rule which law fits. Comparator with the same nine tries: three bodies of ONE law.

**Forecasts.**
* Q1 (.65) On add and on neg, the matching bodies beat each of the other two laws, p ≤ .01 (exact, 6 v 6) and by ≥ 20 points.
* Q2 (.45) The same on sub.
* Q3 (.60) Matching bodies average ≥ .60 on add and on neg.
* Q4 (.55) The chosen try has the matching law in ≥ 90% of 36 cases (6 sets × 6 targets).
* Q5 (.65) Averaged over the three tables, mixed sets beat the best single-law set by ≥ 15 points at equal tries.
* Q6 (.93) No fit on the isotope reaches validation ≥ .9.

**Kill.** If Q1 fails on add, "the law transfers" is withdrawn and X4a stands only as "wheel beats midpoint".

**Known in advance.** For bodies that apply their law exactly, off-diagonal failure is forced by algebra (X4a review), so the empirical content is whether learned bodies are that exact, and whether trying finds the match.
