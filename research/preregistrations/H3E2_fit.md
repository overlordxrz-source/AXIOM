# H3E2_fit — prospective training diagnostic, 2026-12-15

Prior art: differs from H3E2_orbit (f15d7f3, known pooled failure) by
pairing pooled with domain-stratified sampling. No held-out scoring,
tuning or generation of held-out examples. Preserve AX6 e1 training
surfaces (214) by advancing graph RNG for skipped sizes without labels.

One paired seed 221 (resource-limited pilot), free scale H d32 ff64 as AX6,
supervised CE only (omit zero-weight TP branch), AdamW .001 wd .01,
150 linear warmup, clip 1. Identical initial weights; alternate arm order.
1200 updates × 32 each, with replacement: uniform rows vs 16 uniform
bits + 16 uniform graphs per batch. Match examples and updates, not CPU
or nonpadding labels. Score final whole-answer exact on all 48 bits and
2416 graph training rows separately; report balanced minus pooled.

P1 (.8) bits gain ≥20 pp. P2 (.6) graphs lose ≥5 pp. P3 (.85) neither
arm reaches ≥70% in EACH domain. Stop after one pair, no retries on fit.
No factorial proposal unless both domains clear 70% within an arm;
even then seek replication and fresh structural groups, not transfer claims.
Abort on bad split, pairing, budget, nonfinite values, failed controls,
or 110 s wall limit. Require oracle perfect and one corrupted real label
per row zero exact, reject a changed balanced allocation and short run.
