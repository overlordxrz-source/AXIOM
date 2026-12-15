# H3-E2 · Fixed-scale workspace preflight

[Registration](../preregistrations/H3E2_smoke.md) 9d53cf9 · [Code](../../axiom/hrlr/scale.py)
1918262 · [Evidence](../../results/H3E2_smoke/run.jsonl) c8db2e5 · [Independent replay](../reviews/REVIEW_H3E2_smoke.md)

The slot and vector models each ran six conditions. The encoder and transition outputs were
either unmodified or projected to unit root mean square per item. Transformation prediction
was off, attached or detached. Every cell used the same fresh 48-example training batch,
45 eligible prediction items, seed 211 and four updates. No validation or test items.

All three mechanical forecasts (.95 each) hit. Maximum projected RMS error was below 2×10⁻⁷
on measured input and one-step states. Across active fixed-scale cells the largest recorded
target variance was about .557. For b projected targets in dimension d with squared norm ≤d,
centering subtracts a nonnegative term from the total squared norm. Average unbiased coordinate
variance is at most b/(b−1), here 45/44. There is no positive lower bound. Zero input stays zero.

TP-only gradients of base.enc were zero under detachment and nonzero when attached. This norm
excludes slots and projection layers. Transition gradients remained nonzero. Free-scale initial
logits matched the original. The 100-fold rescaling control passed. All updates were finite.
Replay matched all 12 rows byte for byte, without warnings or errors.

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -m experiments.h3e2_smoke > "$(mktemp scratch/h3e2.XXXXXX)"

This is an implementation check. It establishes no accuracy, stability over training or causal
mechanism. Next register a matched validation-only sizing run on the no-prediction arms first,
then a fresh-seed factorial comparison. Keep longer training off the machine while H2 uses both slots.
