# X1c · When answers cannot be checked cheaply, a near-miss analogy gives a coin flip, and detecting it pays only in a narrow band of error costs — numeric, review pending

**Registered result.** Five of six forecasts hit; **the decision-boundary forecast C-f missed.** Task: predict the presented state after a random word of 4,096 actions (direct simulation: 4,096 queries; checking an answer costs the same). On every clean instance, including the random-bijection presentation, applying the group mechanism once per oddly used action (REDUCE) was exact for a median of 6 queries. On near-miss decoys, unchecked transfer was wrong 45–52.5% of the time, close to the 1/2 predicted before running. Detection cut decoy errors (to 11.7% with 32 independent question states) but cost 150–1,700 queries per instance.

[Signed protocol](../preregistrations/X1c.md) (03:29:49 GMT) · [runner](../../experiments/x1c_predict.py) · [frozen scorer](../../experiments/x1c_score.py) · [raw](../../results/X1c/main/run.jsonl) · [score](../../results/X1c/main/score.json) · [post hoc envelope](../../results/X1c/main/envelope_posthoc.json)

|Forecast|Result|
|---|---|
|C-a (.95) TRY exact on clean E0/E1, REDUCE exact on clean E0/E1/E2, TRY wrong on ≥95% of E2|hit (0, 0, 100%)|
|C-b (.70) TRY decoy error in [.35, .65] at each m|hit: .525, .525, .45 (m = 2, 4, 6)|
|C-c (.75) FRESH-32 accepts fewer decoys than WALK-32 (m = 4, 6)|hit, narrowly: 40% vs 46%|
|C-d (.60) DET-FRESH-32 decoy error ≤ .20|hit: .117 (0, .075, .275 for m = 2, 4, 6)|
|C-e (.85) DET-WALK-8 cheaper than DIRECT on clean instances at every k|hit (medians 148 on E1, 396 on E2, against 4,096)|
|C-f (.55 for the λ = L part) best route REDUCE at λ = 0, a DET route at λ = L, DIRECT at λ = 100L|**miss**: REDUCE was still best at λ = L|

Totals over all 240 instances per route (half decoys, an arbitrary stated prior): DIRECT 983,040 queries and 0 wrong; REDUCE 1,624 and 59; TRY 3,360 and 100; DET-WALK-8 206,639 and 39; DET-FRESH-8 264,492 and 32; DET-WALK-32 499,537 and 18; DET-FRESH-32 567,414 and 14.

## What it says

* **Accessibility depends on the task, not only on structure and presentation.** In X1 (search), the nonlinear presentation cost 5–9× more than the affine one. Here (prediction) the group mechanism needs no coordinates at all, and both cost 6 queries. The same hidden structure under the same presentation was cheap or expensive to exploit depending on the question asked of it.
* **A near-miss analogy gives a coin flip, not a systematic error.** The decoy's defect is itself a bit flip, so the transferred answer is wrong exactly when the number of defect events along the true path is odd. Before running, the analysis predicted a rate near 1/2; the observed rate was .45–.525. An almost-right analogy can therefore be worse than a confidently wrong one: it is right just often enough to pass casual checks.
* **Detection pays only in a band (post hoc).** Total = queries + λ × wrong answers, minimised over routes: unchecked REDUCE is best for λ < 2.4·L; detect-first routes for 2.4·L < λ < 7.2·L (FRESH-8, then WALK-32, then FRESH-32); plain simulation above 7.2·L. With these detectors, rejecting false analogies is worth its cost only when a wrong answer costs a few direct solves, not much less and not much more.
* **Question quality (C001), first signal.** At an equal *number* of question states, nearly independent states (FRESH) caught more decoys than random-walk states (accepted 40% vs 46% at t = 32; 76% vs 86% at t = 8). Per query the comparison is closer, since FRESH states cost about k/2 queries each. On the envelope, FRESH-8 enters before WALK-8.

## Limits

* Mechanisms and detectors are supplied; presentations stand in for domains; no learning. The decoy family is one kind of near miss (an additive defect), which is what makes errors coin flips. A defect that compounds would behave differently.
* The detector order (TRANS before INVC) is suboptimal here: INVC licenses REDUCE, which needs no coordinates. Fixed before running; not tuned.
* The 50% decoy prior and the λ grid are choices. The envelope is post hoc and specific to this mix, k range and L.
* Ten instances per cell, one seed, one L. Within an instance every route sees the same instance and word.
* The scorer was frozen with the protocol and smoke-tested only on relabeled pilot rows. Raw output was committed before scoring.
* No novelty: property testing, query complexity and decision theory are standard. The contribution is the cost accounting inside AXIOM's programme and the contrast with X1.
