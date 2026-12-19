# Ideas ledger (owner's ideas, verbatim, with readings and tests; append only)

Credit rule: "your idea led to X" only when an entry shows a direct line from the words to X and X survived
independent review.

## I-1: zoom in, compare regions by distance, simulate a fake one: 2026-12-18
Context: answers to four questions sent after the Vagalinski line stalled. Q1: when you look at a problem in more
detail, does anything about the best solution stay the same? Q2: if something changes with detail, does it change
by the same rule in every problem? Q3: which two unrelated problems are solved the same way, for a reason in the
problems? Q4: what must a second problem share with the first for a trick to transfer?

Words:
1. "well depends, for example if you zoom fine into a circle ud see the curve look like a stretched parabola or wtv
   and you can probably make it out but theres also some shapes that change and arent symmetric or uniform, maybe
   expliring different areas at the zoom level in correlation to their distance between each other, their
   difference, and like simulating a fake one. to see how well it matches with reality then improving that idk"
2. "depends on the detail tho might b realted to my answer fo 1."
3. "lowk how HRLR works"
4. "lowk related to my anser for 1."
Plus: "these are my opinions tho you can ask yourself these questions too and do and try both versions mien and urs"

Readings:
- **(a) Scaling limit ("circle looks like a parabola").** As the problem is described more finely, the best
  reasoning, rescaled, converges to one limit object. That limit is what stays the same. For F010 the candidate
  limit is the manuscript's continuum reader. Its skip threshold is sharp: c = 8y/(1+8y), which is 3/13 for
  (n,K) = (4,2) and 1/5 for (3,2).
- **(b) Structure function ("explore areas … in correlation to their distance … their difference").** Measure how
  much the best decision differs between two situations as a function of their distance, and use the shape of
  that curve (its exponent) as the invariant. Problems with the same exponent would be "solved the same way".
- **(c) Analysis by synthesis ("simulate a fake one, see how it matches reality, improve").** Fit a cheap model of
  the best reasoning at coarse detail, use it to predict the fine-detail optimum, measure the miss, refine. The
  invariant is whatever the coarse model gets right at every scale.
- **(d) Universality** (my extension of a + b, tying in Q3 and Q4). Two unrelated problems "work the same way" if
  their zoom limits coincide, as different physical systems share critical exponents. Then a trick transfers (Q4)
  when the two problems agree at the zoom level where the trick operates. This is my reading, not the owner's
  words.

Tests:
- (a) Resolution series of the discretised F010 (F022), both query grids. Prediction: the discrete optimal
  threshold converges to 3/13 for (4,2) and to 1/5 for (3,2), within one grid step at g = 32 (p .55). The two query
  grids converge to the same threshold (p .7). Kill: thresholds that wander, or limits that differ between the two
  grids.
- (b) After (a): the distance-difference curve of optimal policies in F010 versus a second domain. Untested.
- (c) After (a): from g = 4 and 8 alone, predict the g = 16 and 32 thresholds and values. Untested.
- (d) Needs a second domain with an independent continuum limit. Untested.

Outcome: reading (a) **passed its first test on F010, not reviewed** ([F022 reading](results/F022/READING.md)): the discrete optimum's cutoff converges to the continuum value (the exact rounding law first reported was withdrawn after review; it settles near c, within a step or two). Reviewed (REVIEW_F022_F023): established with caveats. Outcome so far: **opened a direction** (validated zoom procedure). Not a result about cross-domain structure. It validates the zoom procedure for reading (d), which needs a second domain. Readings (b) and (c) untested. Reading (d), first try (F023, not reviewed): shortest paths with independent weights show no adaptive gain at all, so the zoom comparison had nothing to compare. A gain appears only with a conservation coupling. The live lead is which couplings create adaptive value ([F023 reading](results/F023/READING.md)).

### My own answers to the same questions (asked to try both versions)
1. What survived refinement in F021 was the "enough is known, move on" cutoff, not the mechanism shares.
2. Measure how quantities converge with detail: rates and exponents, not raw values.
3. Problems whose zoom limits coincide (the universality reading, d).
4. A trick transfers when the two problems share the coarse structure the trick uses. This converges with the
   owner's answer 4.

### I-1 follow-up (2026-12-18): the "which couplings create value" lead → F024 saddle test (not reviewed)
A saddle (one hardest input beats every fixed plan) explains all observed zero-gain cases. Breaking it is necessary
but not sufficient: the blind test was 2 of 4 (PAIR missed). See [F024 reading](results/F024/READING.md). Outcome for
I-1 overall: **opened a direction** (zoom procedure, coupling question). No cross-domain invariant yet.

### I-1 readings (b) + (c) tested (2026-12-19; not reviewed): F025 (full-shuffle fake) and F026 (local-shuffle sweep)
- **(c) the fake as null model.** It removed a candidate: "A = M" in F010 is mostly carried by its observation
  geometry (F025).
- **(b) + (c) local shuffles.** These locate where the gain lives. In F010 and CAP it lives in coarse structure
  (fine shuffles change nothing); in SUM it is fragile. A shared carrying scale across domains is closed (W6 missed).
- **New post hoc hypothesis H-robust** (A = M goes with robustness to fine scrambling) awaits a blind test.
- Outcome: **opened a direction**; nothing established.

**Ledger note (2026-12-19).** H-robust (F026/F027, withdrawn) was my post hoc pattern, not the owner's idea. Its
withdrawal does not count against I-1. What I-1's readings actually produced: (a) a validated zoom procedure; (c) a
null model that removed a candidate; (b) + (c) a way to locate where a gain lives.
