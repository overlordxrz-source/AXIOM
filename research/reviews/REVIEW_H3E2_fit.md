# Independent agent replay · H3E2_fit

**PASS — established as stated for this training pair only.** No numerical corrections. Balancing gained 81.25 percentage points on bits and lost 75.95 on graphs. Neither arm met the joint gate. This is a deterministic replay, not another seed or evidence of transfer.

Reviewed `04bd454` (relevant inherited OPS, HRLR, config and orbit code unchanged from `f15d7f3`). Prior art: AX6 pooled orbit run; this review checks the paired sampling comparison. Prediction: 90% exact non-timing match, stop certification on mismatch; hit. Used packet thread limits and `.venv/bin/python -B`, CPU PyTorch 2.15.0, fresh scratch `hrlr-fit.DbrL4l`. One module replay via `runpy` with in-memory observation hooks instead of bare `-m`, to check actual execution. No tuning. Zero warning/error lines in tests, replay, comparison and adversarial probes.

## Packet dependencies

| Row | Verdict | Evidence |
|---|---|---|
| Rule and provenance | PASS | SHA-256 of preregistration and fit source matched both JSON records (`100bd03c…`, `c5b7dd08…`). Hashes bind contents, not chronology; registration and result appear together in Git. |
| Samplers, controls, gate | PASS | `-m unittest experiments.test_h3e2_fit`: `Ran 3 tests in 0.079s`, `OK`. Independent challenges below. |
| Fit | PASS | Exit 0, 38.17 s within 110 s; 1,200 × 32 each. Observed arm, step calls, AdamW clock set, bit draws and scores: `pooled 1200 {1200} 760 8 1937`; `balanced 1200 {1200} 19200 47 102`. |
| Counts | PASS | Original and replay each printed `pooled [8, 1937]` and `balanced [47, 102]` after mask recount. JSON equal after dropping only `elapsed` and arm `cpu`, including both final parameter digests, batch hashes, masks and all three true hits. |

## Attacks

1. **PASS — split and RNG.** `ops.py` permutes positions or edge endpoints, preserving weight or edge count. Source states are enumerated, including skipped sizes, but an `instance` guard saw no bit weights 2/3 or graph sizes 4/6. No held-out targets, labels or evaluation. Bit e1 consumes no randomness. Each graph op encodes source and first-step target, each with one shuffle then one coin per edge. Independently enumerated binary tuples at seed 214, advancing skipped shuffles with descending `randrange` calls and coins, using inherited `instance` only for retained states: `surface matches 2464` (complete row equality). Orbit audit decodes and checks retained states and answers; its empty validation argument alone would not prove exclusion. Tensor order: 48 bits then 2,416 graphs.
2. **PASS — pairing and exposure.** AX6 H d32, ff64, K10, two encoder layers, `fixed=0`. Both models matched the logged initial parameter hash before their first loss. Checked each training `take` index vector against independently reshaped flat seed-221 draws (pooled, then bits, then offset graphs), alternating arm order, model/optimizer parameter identity, AdamW weight decay .01 and LR `.001*min(1,step/150)` at every step. Source clips gradients at 1. `loss_of(False, 0.)` returned after supervised CE before TP. Bit draws 760 vs 19,200; graph draws 37,640 vs 19,200.
3. **PASS — scoring.** Oracle with padding replaced by class 4: `pad [48, 2416]`. Flipping the last real token on zero-based rows 47 and 48: `boundary [47, 2415]`; on every row: `all [0, 0]`. Independently compared argmax lists over the first 5 or 10 positions by domain on both evaluation passes. Every decision matched the MSB-first 2,464-bit mask; 308 bytes split at byte 6, no trailing padding.
4. **PASS — contrasts and gate.** Balanced minus pooled fractions: `13/16` and `−1835/2416`, meeting P1 and P2. The better within-arm minimum is `8/48`, below 70% (P3), not a macro average. Synthetic `[33,2416]` vs `[48,1691]` still failed the joint gate; `[34,1692]` passed it. Removing the last balanced update yielded `rejected budget`; changing its first bit draw to graph index 48 (15/17) yielded `rejected allocation`. These validate schedules; actual steps were checked separately.
5. **PASS — scope.** One seed (221), equal row draws but 380,200 vs 288,000 nonpadding label occurrences. CE averages over real labels per batch. Exposure, interference and optimization effects are not isolated. No mechanism, generalization or new factorial follows.

**Reporting clarification:** “prediction off” means the auxiliary TP loss branch was skipped, not that training TP surfaces were never constructed. “No held-out generation” means no held-out instances, not absence of raw state enumeration. Neither distinction changes the claim.
