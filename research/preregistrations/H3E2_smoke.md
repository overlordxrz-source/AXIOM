# H3-E2 engineering preflight · training only, no hypothesis test

Prior art: H3-E1b recovered stability with detachment but conflated two mechanisms. Cross
fixed latent RMS (off/on) with prediction (off/attached/detached) on both H and V. Keep
H3-E1b source untouched. No test or validation items. One thread, config h3e1b sizes,
seed 211 for initialization and data, first 48 OPS-1 training items (16 per domain),
four AdamW steps at .001 on the same batch. Reseed per cell. This tiny repeated-batch probe
tests mechanics only. No learning rate conclusions. No comparison of final accuracy.

P1 (.95) at fixed scale, per-item RMS of encoder and one-step state is within 1e-5 of 1,
and target variance ≤ b/(b−1) + 1e-5 on the b eligible items. P2 (.95) nonzero TP-only
encoder gradient with TP attached and zero with TP detached. Both have transition gradients.
P3 (.95) original and wrapped free-scale logits match exactly at initialization. All twelve
updates sequences finite. Negative controls: multiply vector by 100, require unnormalized RMS
to increase and normalized RMS to remain stable. Force detach and require no encoder gradient.
Stop on failed control, 60 s timeout or 1 GiB RSS. Do not promote to evidence of trainability.
