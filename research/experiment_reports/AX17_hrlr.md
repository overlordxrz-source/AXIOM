# AX17 HRLR · Aligned graph inputs improved training fit on both seeds

Development only, numeric, [independently replayed](../reviews/REVIEW_AX17_hrlr.md). Distinct state inputs drop from 2,346 to 604; reuse across operations is confounded. An operation-blind aligned predictor can solve at most 664 rows. The three endpoints share counts, not independent replication. [Signed protocol](../preregistrations/AX17.md) at `edc2bdb` · [runner](../../experiments/ax17_hrlr.py) · [raw results](../../results/AX17_hrlr/run.json) · [recount](../../results/AX17_hrlr/audit.stdout) · [review packet and replay](../reviews/PACKET_AX17_hrlr.md).

Whole-graph exact requires all ten labels correct on a graph–operation row (2,416 rows). The other three columns count unordered same-operation complement pairs (1,208): exactly one correct, predictions binary and opposite in every slot, and both correct, respectively.

| Seed | Input | Exact | Discordant | Complementary | Both correct | Update CPU s |
|---|---|---:|---:|---:|---:|---:|
|8221|list|1248 (51.66%)|652 (53.97%)|338 (27.98%)|298 (24.67%)|10.11|
|8221|aligned|2312 (95.70%)|104 (8.61%)|1104 (91.39%)|1104 (91.39%)|10.01|
|8222|list|494 (20.45%)|232 (19.21%)|181 (14.98%)|131 (10.84%)|10.37|
|8222|aligned|2338 (96.77%)|78 (6.46%)|1130 (93.54%)|1130 (93.54%)|11.97|

All registered forecasts hit. Aligned minus list, percentage points from counts (8221, 8222):

- P1 (.60), exact ≥+10: +44.04, +76.32.
- P2 (.55), discordance ≤−5: −45.36, −12.75.
- P3 (.65), both correct ≥+10: +66.72, +82.70.

Lower discordance here accompanies more pairs solved on both sides. Neither aligned arm solved every row. The intervention simultaneously changes length, order and token identities; it does not isolate length, establish complement equivariance or generalization, or compare speed.

## What changed and what stayed fixed

Prior art: [AX13](AX13_dose.md) varied draws; [AX15](AX15.md) analyzed old masks. Here both arms use AX13 fresh `(G,H)` via `ax13_dose.prepare` and `train`, unchanged from `4552a54`. Same initial state per pair, same 1,200 × 32 graph-only draws, full coverage in every arm. Free-scale Matched HRLR (d=32, K=10, two encoder layers, ff=64), TP off, 320 labels/update, mean CE, AdamW decay .01, lr .001 × min(1, step/150), norm clip 1. No tuning, held-out scoring or retries.

`experiments/h3e1_hrlr.py:logits_of` calls `axiom/hrlr/models.py:run_iter` on `st` with its padding mask, then operates via `ops, olen`. Neither `full` nor TP targets feed this loss. Only graph `st` changed: shuffled e1 edges versus `graph`, ten `b0/b1` tokens in lexicographic PAIRS order **before** relabeling, `end`, padding. Nonpad lengths: list 3,6,9,12,18,24,27,30,33; aligned 12; width 48. Both decode to the same graph without truncation. Targets are the ten binary adjacency classes **after** moving endpoints by the specified permutation, not vocabulary IDs. All five output classes competed; zero invalid predictions in each arm.

## Checks and evidence

- Both timestamp authorities verified before training (four OKs, `verify.stdout`); registration and both receipt hashes pinned. Cross-checks covered the entire pair partition, input flips and output complements. A swapped partner map failed as required.
- Oracle solved all pairs; constant zero solved four rows, no pairs. Flipping one label on one side of every pair yielded 1,208 discordances. Invalid 2/−1 labels never counted as complements. Gate boundaries passed; `red.stderr` preserves the intentional missing-module test before implementation, not a training failure.
- [Audit](../../results/AX17_hrlr/audit.py) separately regenerated schedules and labels, paired by reversed state rank within operation, and recounted saved predictions, masks and gates. Exit 0. This is an author check, not independent review.
- Torch 2.15.0, one CPU thread, 47.11 s elapsed (300 s deadline), peak RSS 331,792,384 bytes. Training exit 0; zero errors or warnings in `run.stdout` and `run.stderr`. Raw JSON includes length histograms, `seeds[seed].{G,H,initial}`, each arm’s `batches`, `final`, CPU, MSB-first hex `items` and row-major uint8 hex `predictions`. Graph indices are zero-based after removing the 48 bit rows.
