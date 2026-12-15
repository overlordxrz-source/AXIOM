# H3-E1b · Which changes restore learning? · 2026-12-15

With a common 500-step warmup to 0.001, adding a full-weight transformation prediction loss (TP) to the slot model
left five of six seeds below 90% validation exact match at 8,000 updates. Without TP all six cleared it.
Two interventions also cleared it in all six seeds. One reduced the loss weight tenfold. The other stopped
the TP gradient at the encoder while still training the transition. The latter had better exploratory transfer
of the two. The vector model without TP still had the highest mean transfer on both tests.

Prior art: differs from H3-E1 by holding learning rate fixed across interventions, with fresh training seeds
11–16 on the same OPS-1 data seed 0. See [registration and N1/N2](../preregistrations/H3E1b.md).
This small fixed-budget comparison cannot establish what would happen at other learning rates or with longer training.

## Numeric results

The speed column counts seeds first reaching 90% at 1k / 2k / 4k / 8k / never. CE is validation cross-entropy.
The last two columns are exploratory primary-subset exact matches for held-out compositions and length three.
All means include failures. See [per-seed summary](../../results/H3E1b/summary.json).

| Cell | Change | Fails / 6 | Speed | Val | CE | Comp | Len3 |
|---|---|---:|---|---:|---:|---:|---:|
| C0 | Slots, TP off | 0 | 0/4/2/0/0 | .9902 | .00668 | .5691 | .4687 |
| C1 | Slots, full TP | 5 | 0/0/0/1/5 | .5003 | 4.135 | .1173 | .1022 |
| C2 | Weight 0.1 | 0 | 0/2/4/0/0 | .9937 | .00435 | .7273 | .6559 |
| C3 | Detach encoder | 0 | 0/0/6/0/0 | .9725 | .01594 | .8597 | .7371 |
| C4 | Moving-average target | 3 | 0/0/1/2/3 | .8484 | .116 | .1351 | .1367 |
| C5 | Moving-average denominator | 6 | 0/0/0/0/6 | .4868 | 52.87 | .0121 | .0566 |
| C6 | Vector, full TP | 6 | 0/0/0/0/6 | .6437 | .224 | .5894 | .5632 |
| C7 | Vector, TP off | 0 | 0/0/1/5/0 | .9871 | .00723 | .9824 | .9414 |

## Forecasts and interpretation

- B1 (.60), B2 (.40), B5 (.60) hit. The impairment replicated and C3 and C2 passed the registered rescue rule
  of at most one failure. The threshold measures recovery by 8k. C3 still took longer than C0 in four seeds.
- B3 (.35), B4 (.25), B6 (.45), B7 (.60 originally, revised belief .35) missed. Neither moving average passed.
  Mean early encoder gradient cosine in C1 was +.09095 across 18 samples. Individual gradients can still conflict.
  The impairment extended to the vector model.
- N1a (.70), N1b (.60), N1c (.55), N1d (.65) all hit. From 250 to 4,000 steps the logged variance grew
  2,590–167,722 fold in C1 and 211,979–510,705 fold in C6. All six seeds in each exceeded 100 fold.
  C3 cleared and C5 failed. N1b duplicates the C3 contrast. These hits are dependent.

C3 blocks both direct interference with answer learning and the encoder's ability to change scale through the TP
gradient. Growth alone cannot identify the cause or establish the rank of the change. H3-E1's verdict stands.
For a follow-up, test fixed scale crossed with detachment, retaining the no-TP and vector controls. First check
that the constrained representation still learns without TP. Register new seeds and scoring before training.

## Replay

Use commit a247c16 for the evidence. Run `.venv/bin/python scripts/h3e1b_score.py` for the grid, CE and N1.
The original `experiments/h3e1b_tp.py analyse configs/h3e1b.json` refuses overwrite. Replay only in a scratch
copy without summary.json. A scratch control deleting the final C1 seed 12 checkpoint was rejected.

## Independent agent review

[Replay](../reviews/REVIEW_H3E1b.md) established the numerical decisions with caveats. Zero replay errors.
The training driver had 36 scalar conversion warnings and no logged errors. C2 seed 12, C3 seed 12 and C4 seeds
11 and 12 reported tracked edits at run time. Their exact source remains unresolved. Counting all four as failures
changes those failure counts to 1, 1 and 5, preserving all decisions. Means are conditional on the recorded logs.
C3's zero TP encoder gradient has no defined directional cosine. The logged zero is a placeholder. Shared transition
weights and global gradient clipping allow indirect effects.
