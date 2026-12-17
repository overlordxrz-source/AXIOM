# H2 ceiling · There is room above the fixed probe on every law tested; a judge with remembered evidence recovers most of it when its model of the world fits, and can lose to a one-number rule outside its model — numeric toy, [reviewed with caveats](../reviews/REVIEW_H2_ceiling.md)

*Withdrawn after review: "learning the law may be claimed for sparse laws" (two learned numbers do as well), "shape, not range" as a general account, and "experience fixed which law, not what kind of law" as a general statement.*

[Signed protocol with code hashes](../preregistrations/H2_ceiling.md) · [code and frozen scorer](../../experiments/h2_ceiling.py) · [raw](../../results/H2_ceiling/run.json) · [score](../../results/H2_ceiling/score.json) · [our check of the review](../../results/H2_ceiling/check_review.stdout). Exact Bayes with a hand-written model, **not a neural network, not HRLR**. One deletion, immediate gain.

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
* **Unlabelled experience is worth something here.** Sixteen remembered episodes beat none on all 16 laws, for both judges. The win counts over *fixed* do not show this: *broad* already wins on 9 of 12 with no memory and 10 with it. *Fixed* never sees the memory, so beating it is not an equal-evidence win.
* **At equal evidence, our two-magnitude judge is not shown to be better than one number in general** (C7, 8 of 12, needed 9). This is a limit of that judge, not of learning a law's shape. A free-shape rule (any distribution of magnitudes from 0 to 2, fitted to the same 17 episodes) beat *scale 16* on 10 of the same 12 laws and lost on none (exploratory, reviewer and us). On our 120 fresh main laws it beat *scale 16* on 94 and clearly lost on none, and reached the bar of 9 in 8 of 10 sets (reviewer: 15 of 20); *broad* did in 3 of 10. The free-shape rule has a limit too: above its own top magnitude of 2 it lost to *scale* on 9 of the reviewer's 17 exponential laws, though on none of our 4 laws there. A fair registered test of shape learning is still open.
* **On sparse laws one number is too few** (C9, 4 of 4). Two are enough: a rule told the sparse form, learning only signal size and how many slots are filled, does as well as *broad* (+.115 against +.116; on 40 fresh sparse laws +.133 against +.132; exploratory). Outside sparse laws it often fails. So C9 does not show that the full shape must be learned.

## The pattern behind it (post hoc)

* Where the judge's assumption is right or nearly so (two magnitudes, including sparse), *broad 16* beat *scale 16* on 10 of 10 laws. Among the six laws with eight magnitudes it won on two and lost on four: the three exponential laws, and slightly on normal0 (−.010).
* **On these three exponential laws the limit was the number of magnitudes, not their range** ([same episodes](../../results/H2_ceiling/posthoc.stdout)). Raising the top magnitude from 1.5 to 2.0 changed almost nothing. On one coarse grid with the same memory, allowing three magnitudes instead of two moved the gain over *fixed* from −.050, −.028, −.004 to +.080, +.046, +.081.
* **This does not generalise.** Once a law holds a magnitude above 2, *broad* cannot believe in so large a signal and deletes it. On the reviewer's 17 such exponential laws it averaged 2.22 worse than *scale 16* (worst 12.8), and raising its limit to 2.6 recovered 2.00. On our own 3 it averaged .47 worse (worst .98). So range matters too.
* Going from 0 to 16 remembered episodes helped on these laws, by .10 to .22; going to 64 did not.
* There *broad 64* promised .12–.18 more per episode than it delivered. On two-magnitude and sparse laws that gap was at most .023.

## Limits

1. The model of the world was written by us; only its settings were inferred. Memory assumes the judge is told that the law has not changed.
2. *Broad* computes 856 posteriors per episode: about 2.1 seconds for 4,096 episodes against .0002 for *scale*. Nothing is compared at equal compute.
3. The usefulness judged is immediate. H2 is about delayed usefulness in learning systems; nothing here touches that.
4. Laws were drawn from generators we chose; counts out of 12 depend on that mix. The sparse group lies inside what *broad* assumes. C6 and C7 were adjusted after reading the law list, before any evaluation. C9 was close to a replication: the pilot had already shown *broad 16* ahead of *scale 16* on both old sparse laws (+.104, +.261). **C2 and C4 depend on the draw of laws:** on the reviewer's 20 fresh sets they reach their bar 4 and 17 times, C7 2 times, C1 and C9 every time.
5. Inferring a distribution from many noisy cases is old (Robbins' empirical Bayes; James–Stein shrinkage). No novelty is claimed.
6. AX14's learned judge winning on 6 of 12 does not rescue it: the fixed probe is weak when most slots carry signal (it loses to doing nothing on one law), and the judge lost on all four sparse laws.

## Next, a lead only

Let the judge notice that its own model is wrong, for example by comparing what it predicts with the next noisy look, and fall back to the one-number rule or try a richer model. Use the two-number and free-shape rules as rivals, and include laws beyond the judge's range. Test on fresh laws. That is a small, concrete version of rejecting a misleading analogy.
