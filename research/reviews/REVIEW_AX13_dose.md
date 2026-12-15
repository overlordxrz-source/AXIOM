# AX13 dose — independent adversarial review

**PASS for the packet’s numeric training claim.** The fresh arm gained 666 and 87 whole graphs, respectively. P1 and P2 missed; P3 hit. No registered rescue. The original CPU disparity did **not** reproduce. “New seed 222” means different from 221, not previously unused in AXIOM.

Prior art: AX12 retained bit inputs; this review replays the separate graph-only AX13 comparison. Prediction before replay: 90% exact non-timing match; any mismatch would block PASS. Hit.

## Packet rows

**Freeze — PASS.** Protocol unchanged from `58aff8d`; opening receipts and request unchanged from `47703ae`. OpenSSL 4.1.1 with `/etc/ssl/cert.pem`, each response against its request then its data, 2026-12-15 UTC:

| Signed data | DigiCert | Sectigo | Output per signer (request / data) |
|---|---|---|---|
| `research/preregistrations/AX13_dose.md` | 23:18:48 | 23:18:49 | `Verification: OK` / `Verification: OK` |
| `research/stamps/AX13_manifest.sha256` | 23:25:31 | 23:25:31 | `Verification: OK` / `Verification: OK` |

All eight succeeded. Wrong-data control (opening DigiCert against closing manifest): `message imprint mismatch`, `Verification: FAILED`, exit 1 as required. Manifest SHA-256 `8646632e6f1b86fae2a9bd31eb1fc391b8c91928af393df1c75d023066d856bf`; `shasum -a 256 -c research/stamps/AX13_manifest.sha256`:

```text
research/stamps/AX13/digicert.tsr: OK
research/stamps/AX13/sectigo.tsr: OK
research/preregistrations/AX13_dose.md: OK
experiments/ax13_dose.py: OK
results/AX13_dose/run.json: OK
results/AX13_dose/run.log: OK
```

All four JSON input/source hashes also match local bytes. The close binds results to opening receipts, not the report or all dependencies. Assuming local roots and hash integrity, the timestamps attest to byte commitments, not when training started, when verification ran, or absence of prior looks, retries or tuning. The runner checks hashes, not signatures.

**Replay — PASS.** [Packet](PACKET_AX13_dose.md) thread exports and `.venv/bin/python -B -u -m experiments.ax13_dose "$scratch/run.json" >"$scratch/run.log" 2>&1`, fresh scratch `/Users/overlord/.hermes/cache/scratch/ax12-hrlr.qqlA8Z/ax13.jA3Kim`. Torch 2.15.0, one thread, exit 0, 40.49626454201643 s, peak RSS 403914752 bytes; both training logs 0 errors and 0 warnings. Exact replay log:

```text
preflight passed 99c9d0118c05787fc8ab9b7740a4b7ee75ae4eb7ace089713c30bd237477465d 61d1aa8af5f4393485a9369af0c82262094c3ec64794096351699782b332434f
221 repeat 131 9.5396
221 fresh 797 9.466061
222 repeat 496 9.467477000000002
222 fresh 583 9.597385000000003
```

Entire parsed JSON identical after removing only `elapsed`, `maxrss_mac_bytes` and each arm’s `cpu`, including CE, schedule and parameter hashes, masks and gates. Original elapsed 97.0383996249875 s, peak 430686208 bytes. Original repeat/fresh update CPU seconds: 221 **26.079616 / 22.584658000000005**, 222 **23.207278000000002 / 13.075467000000003**. Fresh versus repeat: −13.40% and −43.66% originally, −0.77% and +1.37% here. `time.process_time()` surrounds updates, not scoring (`ax13_dose.py:81–96`); fixed repeat-first order, no time matching or counterbalancing. Cause unresolved. Identical final states and 1,200 updates each support equal update budgets, not equal CPU or a speed advantage.

**Independent recount — PASS.** Separate Torch draws, Python sets of row IDs and `int(items,16).bit_count()` on each 604-digit mask; gates recomputed without runner totals:

| Seed | Exact R/F of 2416 | Coverage R/F | Gain (pp) | P1/P2/P3 |
|---|---|---|---:|---|
| 221 | 131 / 797 | 2416 / 2416 | 27.566225 | yes/no/yes |
| 222 | 496 / 583 | 2414 / 2416 | 3.600993 | no/no/yes |

## Attack points

1. **PASS — draws.** Per seed consumed pooled 1200×32 then bits 1200×16 before G; separate seed + 10000 for H, both in [48,2464). G, H, `[G,G]`, `[G,H]` hashes and actual schedule tensors matched. Same-position collisions 7 and 9 accepted. Forced H=G rejected `fresh=repeat`; `[H,G]` rejected `first half` on both. The audit alone cannot establish RNG origin; regeneration matters.
2. **PASS — pairing and scope.** Equal state dicts, distinct parameter storage. Seed 221 initial and balanced hashes matched H3E2_fit and AX12 HRLR. Seed 222 initial `953bdb21dc4f6f1112ae1450b0826e99048d7549d01e69aaecded13006689aad` already appears at `results/H3E2_orbit/run.jsonl:27` (`f15d7f3`). Do not call this a never-used initialization. `h3e2_fit.py:31–49` skips held sizes and orders bits first; only graph indices enter updates and scoring. `Matched(...,0)` is free-scale; `loss_of(...,False,0.)` returns before TP. No held-out scoring in this path. Universe, operation semantics, encoder and split correctness remain inherited premises.
3. **PASS — objective.** First repeat and fresh losses on both seeds agreed within 1e−5 with negative summed double-precision target log-softmax / 320, not / 160. Initial single vs duplicate absolute gaps `1.1920928955078125e-07`, `0.0`. `h3e1_hrlr.py:73–79` and `ax13_dose.py:78–96`: mean CE, 320 valid labels each step, AdamW decay .01, LR .001 × min(1, step/150) starting at step 1, finite loss, norm clip 1 with nonfinite rejection, finite final parameters and logits. Initial CE agreement does not imply bitwise-equivalent training to AX12.
4. **PASS — exactness.** Replay compared every ten-label list with its target in ascending rows 48…2463 against MSB-first packed bits (`ax13_dose.py:64–75`). Injected full-size oracle, wrong tenth label throughout, and only first row intact through `score`: 2416, 0, 1 with exact expected masks. Seed 222 repeat omitted global indices 200 and 1192 from draws but their score bits were 1 and 0; both count in the denominator.
5. **PASS — interpretation.** Require gain ≥484, repeat <1692 ≤ fresh, and both coverages ≥2392 respectively, each on both seeds. Synthetic `(R,F,RC,FC)` = `(1208,1692,2392,2392)` passed all, `(1208,1691,2391,2392)` failed all, `(1692,2200,2416,2416)` failed P2 alone. Full coverage rules out never-drawn rows for 221, not unequal exposure frequencies. For 222 omitted examples could affect other predictions via updates. Neither coverage nor two paired runs identify gradient variance, effective batch size, diversity, interference, transfer or a population effect.
