# Independent review of H3-E2 smoke

**Established as stated** for the engineering packet at c8db2e5 only. Prior art differs from H3-E1b by testing the new projection wrapper. No external actions or full training. Scratch under scratch/review_h3e2_smoke. Prediction .95 exact replay met. Zero errors or warnings across replay and numerical audits.

## Replay

1. PASS. With OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and VECLIB_MAXIMUM_THREADS set to 1 and PYTHONDONTWRITEBYTECODE=1, ran `.venv/bin/python -m experiments.h3e2_smoke` via scratch check.py with 60 s and 1 GiB monitor. Raw x100 and projection controls, free logits equality and finite updates are enforced by raising checks. Exact stdout saved as scratch run.jsonl, byte identical to results/H3E2_smoke/run.jsonl. Exit, seconds, peak bytes and comparison output follow.

```
0 4.725125583005138 359530496
      12 scratch/review_h3e2_smoke/run.jsonl
       0 scratch/review_h3e2_smoke/err
      12 total
cmp=0
905f0cb3fa56dda592ba06f3c40f36f7a33ab8f17a7ce3c0276fc6dbae516aa5  scratch/review_h3e2_smoke/run.jsonl
```

2. PASS. Scratch audit.py used standard Python on committed JSONL. Full Cartesian product once each, 45 eligible and four steps each. Active step count, min and max encoder norm, min transition norm, then fixed count, max RMS error, max fixed variance and bound.

```
base 16 0.24234296140705833 5.1387059558532435 0.15480428108494043
detach_enc 16 0.0 0.0 0.17707478981308244
24 1.7881393432617188e-07 0.5569751858711243 1.0227272727272727
```

## Attacks and premises

1. PASS. From raw build_splits with seed 211 and 48/0/0, bypassing tensorize, counted 47 nonempty operations. Same-encoding requirement removes two more. Exact output for split counts and zero-based encoding mismatches follows.

```
{'train': 48, 'val': 0, 'T_iid': 0, 'T_enc': 0, 'T_comp': 0, 'T_len3': 0, 'T_xdom': 0}
[(44, 'graph', 'e3', 'e1'), (46, 'graph', 'e1', None), (47, 'graph', 'e3', 'e1')]
```

This is a fresh balanced draw, not a prefix of the larger seed-0 dataset.

2. PASS. Seed reset before identical within-arm construction. Wrapper adds no parameters. Initial CE agrees across modes in each arm and scale group, initial TP agrees across active modes. No claim of matching H weights to V.
3. PASS. Flattening preserves squared norm. In exact arithmetic each projected target has squared norm at most dimension d, including the epsilon branch. Sum of centered squares subtracts b times squared mean from total, so mean sample variance is at most bd/((b−1)d) = 45/44. Identical targets can still give zero variance and denominator 1e−6. Unit RMS is empirical on eligible input and first-step states only. Zero input would remain zero.
4. PASS. Target under no_grad, source detached before transition only in detached mode. Attached norms reject accidental universal disconnection. The norm measures base.enc only, excluding slots/proj. Unused gradients count as zero. CE still trains the encoder.
5. PASS. Four repeated updates on one batch and one seed provide no evidence of generalization, long-run stability, or mechanistic attribution.
