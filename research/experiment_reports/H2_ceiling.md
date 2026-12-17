# H2 ceiling · There is room above the fixed probe on every law tested; remembered evidence recovers it when the judge's model of the world fits, and loses to a one-number rule on three laws whose shape it cannot express — numeric toy, **not yet reviewed**

[Signed protocol with code hashes](../preregistrations/H2_ceiling.md) · [code and frozen scorer](../../experiments/h2_ceiling.py) · [raw](../../results/H2_ceiling/run.json) · [score](../../results/H2_ceiling/score.json). Exact Bayes with a hand-written model, **not a neural network, not HRLR**. One deletion, immediate gain.

**Setting.** An episode hides eight values: one law's magnitudes, shuffled, with random signs. The judge sees two noisy looks and deletes at most one value to save squared error. *Fixed* uses only the episode. *Broad m* and *scale m* also use the noisy evidence of m other episodes of the same law, never any answer. *Broad* works out which of 856 laws with at most two magnitudes it faces; *scale* learns only the average signal strength. *Told* knows the law and is the ceiling.

Gain over the fixed probe, per episode, averaged over laws:

|New laws|Told (ceiling)|Broad, no memory|Broad 16|Scale 16|AX14's learned judge|
|---|---|---|---|---|---|
|six with two magnitudes|+0.243|+0.176|+0.240|+0.103|+0.033|
|three "normal" laws, eight magnitudes|+0.161|+0.098|+0.149|+0.082|+0.022|
|three "exponential" laws, eight magnitudes|+0.092|-0.162|-0.006|+0.045|-0.021|
|four sparse laws|+0.116|+0.017|+0.116|+0.048|-0.035|

|Forecast|Result|
|---|---|
|C1 (.95) told beats fixed on ≥ 9 of 12|true, 12|
|C2 (.45) broad without memory, ≥ 9|true, 9|
|C3 (.15) judge that knows only AX14's two training laws, ≥ 9|false, 3|
|C4 (.85) broad 16, ≥ 9|true, 10|
|C5 (.85) AX14's learned judge wins on at most 4|**false, 6**. I was confidently wrong|
|C6 (.65) scale 16 beats fixed on ≥ 9|true, 12|
|C7 (.20) broad 16 beats scale 16 on ≥ 9|false, 8|
|C8 (.60) broad 64 gets ≥ 80% of the ceiling's advantage in both groups|**false**: 99% on two-magnitude laws, 57% on the others|
|C9 (.90) broad 16 beats scale 16 on ≥ 3 of 4 sparse laws|true, 4|

Brier score .178. Both controls (second look shuffled; wrong law) lost to *told* on all 16 laws.

## What it shows, by the registered rule

* **This test bed is worth keeping.** Knowing the law beats the fixed probe on all 16 new laws by .07 to .38. The earlier failures were not for lack of room.
* **Unlabelled experience is worth something here.** With 16 remembered episodes both memory judges beat *fixed* on most laws. *Fixed* never sees that memory, so this is not an equal-evidence win.
* **At equal evidence, working out the law's shape is not shown to be better in general** (C7, 8 of 12, needed 9). It was better on all 4 sparse laws (C9). "Learning the law" may be claimed only for sparse laws.

## The pattern behind it (post hoc)

* Where the judge's assumption is right or nearly so (two magnitudes, including sparse), *broad 16* beat *scale 16* on 10 of 10 laws. Among the six laws with eight magnitudes it won on two and clearly lost on three.
* Those three are the exponential laws: a few small values and one large one. **More memory barely helped; a richer model did** ([check on the same episodes](../../results/H2_ceiling/posthoc.stdout)). My first explanation, that each law has a signal above the judge's 1.5 limit, was wrong: raising the limit to 2.0 changed almost nothing. Allowing three magnitudes instead of two, with memory still 16, moved the gain over *fixed* from −.041, −.002, +.025 to +.080, +.046, +.081, and it then beat *scale 16* on two of the three and tied on one.
* There *broad 64* promised .12–.18 more per episode than it delivered. On two-magnitude and sparse laws that gap was at most .023.
* So experience fixed *which* law, not *what kind* of law. This resembles X5, where the system could only accept or refuse what its parts could express. The resemblance is an analogy, not a result.

## Limits

1. The model of the world was written by us; only its settings were inferred. Memory assumes the judge is told that the law has not changed.
2. *Broad* computes 856 posteriors per episode: about 2.1 seconds for 4,096 episodes against .0002 for *scale*. Nothing is compared at equal compute.
3. The usefulness judged is immediate. H2 is about delayed usefulness in learning systems; nothing here touches that.
4. Laws were drawn from generators we chose; counts out of 12 depend on that mix. The sparse group lies inside what *broad* assumes. C6 and C7 were adjusted after reading the law list, before any evaluation.
5. Inferring a distribution from many noisy cases is old (Robbins' empirical Bayes; James–Stein shrinkage). No novelty is claimed.
6. AX14's learned judge winning on 6 of 12 does not rescue it: the fixed probe is weak when most slots carry signal (it loses to doing nothing on one law), and the judge lost on all four sparse laws.

## Next, a lead only

Let the judge notice that its own model is wrong, for example by comparing what it predicts with the next noisy look, and fall back to the one-number rule or try a richer model. Test on fresh laws. That is a small, concrete version of rejecting a misleading analogy.
