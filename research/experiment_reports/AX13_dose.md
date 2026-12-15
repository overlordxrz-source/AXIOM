# AX13 · Fresh graph draws improved training fit but did not rescue it

Exploratory numeric result, [independently replayed](../reviews/REVIEW_AX13_dose.md). The original CPU disparity did not reproduce; no speed claim. Correction to the registration: seed 222 was new to this dose comparison, but its initialization had already been used in H3E2_orbit. [Frozen protocol](../preregistrations/AX13_dose.md) · [runner](../../experiments/ax13_dose.py) · [raw data](../../results/AX13_dose/run.json) · [log](../../results/AX13_dose/run.log) · [review packet](../reviews/PACKET_AX13_dose.md).

| Seed | Second half | Whole graphs correct / 2,416 | Unique training rows / 2,416 | Update CPU s |
|---|---|---:|---:|---:|
| 221 | repeat | 131 (5.42%) | 2416 (100.000%) | 26.08 |
| 221 | fresh | 797 (32.99%) | 2416 (100.000%) | 22.58 |
| 222 | repeat | 496 (20.53%) | 2414 (99.917%) | 23.21 |
| 222 | fresh | 583 (24.13%) | 2416 (100.000%) | 13.08 |

- **P1 (.75) miss.** Fresh gained 27.57 percentage points on development seed 221 but only 3.60 on previously used seed 222. Both needed ≥20.
- **P2 (.55) miss.** Repeat stayed below 70% on both seeds, but neither fresh run reached 70%.
- **P3 (.75) hit.** Each arm covered ≥99% on both seeds. Only seed 222 repeat missed any rows.

The registered rescue criterion required P1 and P2. Coverage alone does not establish a gradient-sampling mechanism. On seed 221 both arms saw every row, so never seeing some rows cannot explain that gap. Effective batch size, gradient variance and draw diversity are not separated. No inference about interference or transfer.

## Pairing and controls

Prior art: [AX12](AX12_hrlr.md) removed bit gradients while keeping bit inputs. Here both halves contain only graphs. `h3e2_fit.training()` supplied the training rows; G is the balanced graph half from `schedules(seed)`. Compare [G,G] with [G,H], H drawn with replacement from [48,2464) with seed + 10000. Individual collisions are allowed. Seed 221 replayed the historical initialization and balanced schedule, not necessarily AX12 numerical accumulation. Seed 222 changed both initialization and draws.

Each pair started from identical free-scale HRLR copies (d=32, ff=64), TP off. Every arm ran 1,200 updates of 32 rows, mean CE over 320 labels, AdamW with weight decay .01, LR .001 × min(1, step/150), gradient norm clip 1. Whole-item exact requires all ten graph labels correct. No held-out scoring, tuning or retries.

- Before training, both DigiCert and Sectigo verified against the request and protocol bytes at `47703ae` (four OpenSSL successes). The runner pinned both receipts and the protocol; raw JSON includes the pre-run DigiCert SHA-256.
- Shapes, graph range, first halves, exact repeats and differing fresh halves passed. Replacing fresh with repeat was rejected on both seeds. Initial absolute duplicate–single mean CE gaps: 1.19e−7 and zero, within 1e−5. Every update passed label, finite loss and gradient norm checks.
- Oracle and corrupted predictions scored 2,416 and zero graphs. Independent per-row list comparisons matched every packed mask bit. Post-run bit counts, separately regenerated schedule hashes, set coverage and gate recomputation agreed for all arms. Synthetic schedule corruption and threshold boundary checks passed.
- Torch 2.15.0, one CPU thread. Elapsed 97.04 s (240 s limit), peak RSS 430,686,208 bytes. Training exit 0; run log: zero errors, zero warnings.
