# X16, the one rescue attempt: does another starting point recover the loss?
*23 December 2026. Written after gate 2 was scored and [reviewed](../reviews/REVIEW_X16_G2.md), before any of these networks exists. The plan of 22 December grants every negative one attempt at its likeliest cause; then it closes, whatever comes out.*
**Likeliest cause** (review, finding 1 and 2): optimisation from a random start. `spec` hardly learned to orient surfaces. Started from X14's network, 1,050 steps beat it on trained kinds (three seeds, exploratory, other unfamiliar families than ours).
|arm|seeds|starts from|then|
|---|---|---|---|
|`warm`|0–5|X14's network of the same seed (practised at home)|16,000 steps on `spec`'s population|
|`cont`|0–5|gate 2's `spec` of the same seed|the same: 16,000 further steps on the same population|
`cont` is the control for "simply more steps": both have 32,000 in all. Same training function, pairs on, new problems (data seed + 100), peak rate 5e-4 instead of 1e-3 in both arms, as in the reviewer's short runs. Mac only, two lanes, about 2.5 hours.
**Test.** Gate 2's evaluation, same cells and random numbers. *Control of the code:* `home` and `spec` must reproduce their gate 2 scores exactly.
**Fixed verdicts** (unfamiliar families, matching with 64 readings, `spec`'s population; intervals as in gate 2)
1. `warm` − `home`: at least half the loss recovered and the interval above 0 → **THE RANDOM START WAS THE MAIN OBSTACLE.** Below 3 points → **THE NEGATIVE STANDS.** Otherwise → **A PART.**
2. `warm` − `cont` above 0 with its interval → the starting point matters, not only the number of steps.
Also reported: trained kinds; the loss at home; the share kept by a partner in a wrong turn is not computed.
**Forecasts.** Verdict 1: main obstacle .15, a part .40, stands .45 · verdict 2 .55 · on trained kinds `warm` − `home` at least 5 points .7.
**Then the testbed of X9 to X16 closes.** The families are spent; a pass would be about optimisation in this toy world, not about cheaper discovery.

## Files (SHA-256)
|file|hash|
|---|---|
|experiments/x16/rescue.py|0b2fbfc8e7e9bf231231bd21f20831eaefd03f2c22cb5629e9db847830d48cfd|
|experiments/x16/rescue.sh|98147d8a54247563589611ae23367a3db806935d2c774daf0f8a9ce70cbf168d|
|experiments/x16/train16.py|21739c1dbaba43e93df04a4f9a65bf2f926370812a75ed74357a7dda0cfc652c|
|experiments/x16/g2.py|e6357e782dca2562e802a3cfc1b39e421f6ccd962c83e02acbfaa55bc842b734|
|experiments/x16/score_g2.py|e4008a63cb6df0b7577da379c83940d5d4ea33d6b3fb5812d44f1e18f5e9f6e7|
|experiments/x14/x14.py|19780dabe415d53642bbfa47d18b110d518e7be4256a96aaf5d0f3c90c990021|

## Amendment, 23 December, ~02:55 GMT (first two networks still training, nothing evaluated)
The final version of the review came after the stamp. It found that short practice on the changed population made warm networks *more* turn-blind than X14's were, and it now calls training from a random start "a likely cause", not the likeliest. The fixed verdicts, arms and forecasts stay. **Also reported, without a verdict:** the share of matching a partner in a wrong turn keeps (review, finding 2), and the total training loss of `spec`, `warm` and `cont` on identical batches.
**Duration corrected:** about 175 s per 1,000 steps with two lanes and other work, so 4 to 5 hours, not 2.5.
