# X1c · When answers cannot be checked cheaply, unchecked transfer on a near miss errs about half the time, and at a 50% decoy prior detection pays only in a band of error costs — numeric, [reviewed with caveats](../reviews/REVIEW_X1c.md)

**Registered result.** Five of six forecasts hit; **the decision-boundary forecast C-f missed.** Task: predict the presented state after a random word of 4,096 actions (direct simulation: 4,096 queries; checking an answer costs the same). On every clean instance, including the random-bijection presentation, applying the group mechanism once per oddly used action (REDUCE) was exact for a median of 6 queries. On near-miss decoys, unchecked transfer was wrong 45–52.5% of the time, close to the 1/2 predicted before running. Detection cut decoy errors (to 11.7% with 32 independent question states) but cost a mean 195–862 queries of testing per instance, and on decoys a mean 1,491–3,706 queries including the fallback to simulation.

[Signed protocol](../preregistrations/X1c.md) (03:29:49 GMT) · [runner](../../experiments/x1c_predict.py) · [frozen scorer](../../experiments/x1c_score.py) · [raw](../../results/X1c/main/run.jsonl) · [score](../../results/X1c/main/score.json) · [post hoc envelope](../../results/X1c/main/envelope_posthoc.json)

|Forecast|Result|
|---|---|
|C-a (.95) TRY exact on clean E0/E1, REDUCE exact on clean E0/E1/E2, TRY wrong on ≥95% of E2|hit (0, 0, 100%)|
|C-b (.70) TRY decoy error in [.35, .65] at each m|hit: .525, .525, .45 (m = 2, 4, 6)|
|C-c (.75) FRESH-32 accepts fewer decoys than WALK-32 (m = 4, 6)|hit, narrowly: 40% vs 46% (not statistically supported: paired McNemar p = .47)|
|C-d (.60) DET-FRESH-32 decoy error ≤ .20|hit: .117 (0, .075, .275 for m = 2, 4, 6)|
|C-e (.85) DET-WALK-8 cheaper than DIRECT on clean instances at every k|hit (medians 148 on E1, 396 on E2, against 4,096)|
|C-f (.55 for the λ = L part) best route REDUCE at λ = 0, a DET route at λ = L, DIRECT at λ = 100L|**miss**: REDUCE was still best at λ = L|

Totals over all 240 instances per route (half decoys, an arbitrary stated prior): DIRECT 983,040 queries and 0 wrong; REDUCE 1,624 and 59; TRY 3,360 and 100; DET-WALK-8 206,639 and 39; DET-FRESH-8 264,492 and 32; DET-WALK-32 499,537 and 18; DET-FRESH-32 567,414 and 14.

## What it says

* **In this toy the relative value of the two supplied mechanisms depended on the task.** Without detection, the group mechanism costs the same under both presentations here (median 6 queries), whereas in X1 the try-then-verify route cost 15.6× more under E2 at k = 16. With detection charged, the gap here is 2.7× (DET-WALK-8, 396 vs 148). REDUCE's exactness under E2 is guaranteed by construction (the hidden dynamics are commuting involutions), not discovered.
* **A near-miss analogy is wrong on about half of random instances, with no systematic bias.** The decoy's defect is itself a bit flip, so the transferred answer is wrong exactly when the numbers of defect events on the true path and on the transferred path differ in parity. Before the confirmatory run (the pilot had already shown 5/10), the analysis predicted a rate near 1/2; observed .45–.525. The reviewer's derivation predicts correctness on 240/240 decoy instance-routes. A near miss is also harder to reject than a plainly wrong analogy: the translation test rejected every E2 instance but accepted 40–86% of m = 4–6 decoys, whose answers were then wrong about half the time.
* **Detection pays only in a band (post hoc).** Total = queries + λ × wrong answers, minimised over routes. At a 50% decoy prior, unchecked REDUCE is best for λ < 2.4·L; detect-first routes for 2.4·L < λ < 7.2·L (FRESH-8, then WALK-32, then FRESH-32; bootstrap 95%: lower edge 1.8–3.1 L, upper edge 5.5–12.3 L); plain simulation above. The band depends heavily on the prior (reviewer): 4.7–59 L at 10% decoys, 2.1–2.4 L at 90%; almost empty at k = 16; with m = 2 decoys alone simulation never takes over. The C-f miss itself is robust (0 of 2,000 resamples flip it).
* **Question quality (C001).** At an equal *number* of question states, nearly independent states (FRESH) accepted fewer decoys than random-walk states (40% vs 46% at t = 32; 76% vs 86% at t = 8): a difference in the predicted direction that is not statistically supported (paired McNemar p = .47 and .13). Per query the comparison is mixed.

## Limits

* Mechanisms and detectors are supplied; presentations stand in for domains; no learning. The decoy family is one kind of near miss (an additive defect), which is what makes errors coin flips. A defect that compounds would behave differently.
* The detector order (TRANS before INVC) is suboptimal here: INVC licenses REDUCE, which needs no coordinates. Fixed before running; not tuned.
* The 50% decoy prior and the λ grid are choices. The envelope is post hoc and specific to this mix, k range and L.
* Ten instances per cell, one seed, one L. Within an instance every route sees the same instance and word.
* The self-test's decoy assertion (≥ 15 of 20 wrong at m = 1) contradicts the 1/2 analysis; it passes with probability about .014 and is not a valid control. DET re-tests the start state s, an overcharge of k queries per run. C-a's REDUCE part and C-e are near-certain by construction: harness checks, not evidence about transfer.
* The scorer was frozen with the protocol and smoke-tested only on relabeled pilot rows. Raw output was committed before scoring.
* No novelty: property testing, query complexity and decision theory are standard. The contribution is the cost accounting inside AXIOM's programme and the contrast with X1.

## Corrections after review (2026-12-16)

[Independent agent review](../reviews/REVIEW_X1c.md): established with caveats; no registered outcome changes. Withdrawn wording, quoted verbatim from 262c02f:

|Withdrawn|Why|
|---|---|
|"In X1 (search), the nonlinear presentation cost 5–9× more than the affine one."|Misquotes X1 (3.63–9.1×) and compares detector-charged with uncharged routes.|
|"Accessibility depends on the task, not only on structure and presentation."|REDUCE's exactness under E2 is built in; narrowed to this toy.|
|"wrong exactly when the number of defect events along the true path is odd"|Wrong condition: parity of the true path versus the transferred path.|
|"Before running, the analysis predicted a rate near 1/2"|The pilot had already shown 5/10.|
|"An almost-right analogy can therefore be worse than a confidently wrong one: it is right just often enough to pass casual checks."|Never tested.|
|"cost 150–1,700 queries per instance"|Not reproducible; replaced with means.|
|"rejecting false analogies is worth its cost only when a wrong answer costs a few direct solves, not much less and not much more"|Holds at a 50% decoy prior only.|
|"Question quality (C001), first signal … caught more decoys"|Not statistically supported.|
