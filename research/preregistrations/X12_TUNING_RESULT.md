# X12 tuning round: result (development, not counted). 2026-12-19

Plan: `X12_TUNING_PLAN.md`, committed before the runs. Raw: `results/X12/dev/tune_seed90_trained_kinds.{txt,json}`. Seed 90, 4,000 steps, 160 new surfaces of four kinds the networks were trained on, zero examples, accuracy / matching percentile. The four hidden kinds were not scored for these variants.

| setting | raw output | after fitting to the population (`_c`) |
|---|---|---|
| present (pair weight 0.3) | 58.9 / 68.4 | 59.3 / 70.7 |
| A: pair weight 1 | 67.4 / 80.7 | 65.9 / 78.9 |
| **B: A, 24 sets of 24 items** | 68.4 / 81.9 | **66.3 / 80.1** |
| C: A, reference surface in half the pairs | 68.4 / 82.0 | 66.0 / 79.2 |

Untrained networks: 55.6 (`_c`). Best conventional method: 69.4 / 78.8.

**Choice: B.** The rule's yardstick, 59.3, is the `_c` number of the present setting, so variants are compared on `_c`: B beats it by 7.0 +- 1.0 points (needed: 1). The plan did not say which of the two readings to use. On the raw reading C leads B by 0.05 points, which is noise: A, B and C are not distinguishable from each other, and only "pair weight 1 instead of 0.3" is an established gain here (one seed, one split).

**What it does not show.** Nothing about unfamiliar kinds. A higher pair weight can help known kinds and still not transfer. Conventional methods still match the network on accuracy for kinds it knows.

Next, as planned: the same setting for every system, 16,000 steps, no further tuning. One check at 16,000 steps (seed 91, pairing and no pairing) sets the forecast only.
