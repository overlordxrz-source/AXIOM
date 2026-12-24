# What settles the time of the jump? Prior work, 24 December 2026

Status: first version, still being filled in (Q3, Q5 and Q6 are thin).

"The jump" = a small network that has memorised its training questions suddenly solves unseen ones ("grokking").
How each source was read: **T** = I read the relevant text, **A** = abstract only, **S** = search excerpt only.
"Mine" marks my own reasoning. "Not found" means not found in the searches counted below. It does not mean new.

## Q1. Has the variance of the jump time been split?

- **Closest precedent (T):** sparse parity, fresh samples at every step. Jump times are "quite concentrated conditioned on initialization" when only the batches change. So the start decides and batch luck hardly matters. Shown as a figure, no share given. https://arxiv.org/abs/2207.08799
- **A share, but of something else (T):** 384 settings of plain networks. Starting-weight noise is "roughly 1-2% of variance in log T_grok". That is relative to the spread across settings. Within one setting the median spread is 8%. https://arxiv.org/abs/2609.10657
- Mine: these two do not conflict. A share depends on what was allowed to vary.
- **Within one setting (T):** spread about 20%, but the seed also picks the training set, so the two are mixed. The threshold matters too. https://arxiv.org/abs/2605.18845
- **Numerical noise (T):** same start, set and order, only the number of processor threads changed: the outcome flips in 49 of 300 seeds. https://arxiv.org/abs/2607.05104
- **Order can dominate (T):** same start and data, two fixed orders finish by epochs 487 and 659, a reshuffled one stays at 0.30% after 5,000 (one seed). https://arxiv.org/abs/2603.25047

## Q2. Do starting weights choose the frequencies, and the time?

- **Exact claim (T):** the winning frequency of each neuron is "entirely determined" by the starting size and phase mismatch of its Fourier components. https://arxiv.org/abs/2602.16849
- **Not always (T):** starting strength correlates .85 with survival, but large ones sometimes lose. https://arxiv.org/abs/2405.17420

## Q3. Transplants

- **Embedding from a weak grokked network (T):** about 1,000 epochs instead of about 10,000. https://arxiv.org/abs/2504.13292
- **Only the mask of a grokked network (T):** test accuracy rises almost with training accuracy. Networks matched in weight size or in sparsity do not speed up. https://arxiv.org/abs/2310.19470

## Q4. Forecasting the jump for fresh runs

- None of the papers read so far compares its measure with held-out loss.

## Q5. Earlier training

- **Sorted lessons (T):** growing-pool curricula delay modular addition 71 to 84 times. https://arxiv.org/abs/2612.13412

## Q6. Same hidden structure in different disguises

- To do.
