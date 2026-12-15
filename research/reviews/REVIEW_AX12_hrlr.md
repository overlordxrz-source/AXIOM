# AX12 HRLR — independent adversarial review

**Established as stated for the numeric training contrast.** Removing bit supervision at fixed denominator lost 85 previously correct graphs and gained 72. The net −0.5381 percentage points misses P2; it is not evidence that individual predictions hardly changed. No causal localization or generalization follows. Chronology caveat below.

Prior art: H3E2_fit compared samplers; AX12 holds its balanced schedule fixed and changes CE. Reviewed through `4deaafc`. Prediction before replay: .95 identical masks and final digests, **hit**. One CPU job at a time, PyTorch 2.15.0, one thread, `-B`, scratch `~/.hermes/cache/scratch/ax12-hrlr.qqlA8Z`. No tuning, held-out scoring or evidence changes.

## Dependencies

1. **PASS — bytes and signatures; PARTIAL — historical ordering.** `shasum -a 256 -c research/stamps/AX12_manifest.sha256`: all 11 OK. All four packet files matched raw JSON, respectively:

```
206be01175d85453cb0a1d9528fac111bf301ddcaaff82c086c78e59c092fe8a
fb0fbd6e0a71f20d858bb88f17c78d124af4c4c843bee81fe5fb803cf04d0890
080f784ba275989cabbb7a58cf76a2f0b6aa79eb87935a35a9200875bf5afbfd
9d97c23124a06e1f612941fea328ff62c16abc098d11c2d56b8502e95835eab2
```

`openssl ts -verify` with `/etc/ssl/cert.pem`, separately against `-data` and corresponding `-queryfile request.tsq`: `Verification: OK` for both checks on each receipt. 2026-12-15 GMT, DigiCert / Sectigo: protocol 23:14:50 / 23:14:53; closing manifest 23:18:27 / 23:18:27. Wrong data with opening DigiCert: `message imprint mismatch`, `Verification: FAILED`. FreeTSA: `self-signed certificate in certificate chain`, `Verification: FAILED`; excluded. No unexpected verification failures.

`98626a3` freezes protocol and receipts, **not** the AX12 runner. Used unchanged inherited dependencies plus runner from `5ecc32d`, bound with raw results and opening receipts by the closing manifest. Local commit sequence is consistent with registration before training. Signed imprints attest existence by those times, not first execution, prior verification, absence of earlier outcomes or retries. The closing manifest does not independently freeze the entire environment.

2. **PASS — H3E2_fit.** `Ran 3 tests in 0.109s` / `OK`. Historical balanced schedule, initialization, joint counts, mask and final digest matched; final `4352dd34c823fafba80e3d15c096865b918dccbe7a822223793eb430d6617960`.
3. **PASS — packet module.** Exit 0, 56.6965 s, peak 362545152 bytes, zero warnings/errors. Exact stdout:

```
joint [47, 102]
graph_joint [0, 89]
graph_graph [4, 129]
```

4. **PASS — JSON.** Equal after deleting only elapsed, maxrss_mac_bytes and per-arm cpu. Independent fixed-width binary recount of all 308-byte masks split at 48 bits; both files printed `{'P1': True, 'P2': False, 'P3': True}`. Graph training exact over 2416: 4.2219%, 3.6838%, 5.3394%. Both graph-only arms below 70%.

## Attacks

1. **PASS — split and surfaces.** Rebuilt with seed 214, skipping bit weights 2/3 and graph sizes 4/6. Used real e1 encoding twice per skipped graph/op on the same state (RNG depends on size, preserved by the op), no bit draws. `skip, retained 1760 2464`; every tensor and domain matched. Only retained rows entered scoring.
2. **PASS — actual draws.** Seed 221 flat draws: discard 38400 pooled, draw 19200 bits, then 19200 graph offsets plus 48. `unique 2416`; ordered graph SHA-256 `8e33c4f60a7f1ca01788b4c6429b3e383b14ba6227b857c021f3784267091827`. Instrumented reverse replay checked st, ops, olen and ans at logits entry against independently indexed rows on every update and both five-batch scoring passes per arm.
3. **PASS — loss.** On the first actual label batch with double random logits, sliced valid-label negative log-softmax sums over 240/240/160 matched CE; maximum absolute gradient differences `0.0`, `0.0`, `0.0`. Both dividing arm 1 by 160 and adding a bit logit/240 failed gradient equality as required. Full replay checked decomposition and gradient presence each step; maximum joint discrepancy 5.960464477539062e-07.
4. **PASS — clocks and order.** Fresh AdamW per deep copy, same initial digest, decay .01, lr .001 × min(1, step/150), clip 1 before every step. TP fields unused by iterative logits and objective. Reverse order preserved CPU RNG state and every non-time arm field. Instrumented output (arm, forwards, clips, steps, counts), exit 0, zero warnings/errors:

```
reverse 2 1210 1200 1200 [4, 129]
reverse 1 1210 1200 1200 [0, 89]
reverse 0 1210 1200 1200 [47, 102]
```

5. **PASS — boundary and scope.** Oracle with padding replaced by 123, then cumulative flips at zero-based [47,4] and [48,0]: `[48, 2416]`, `[47, 2416]`, `[47, 2415]`. Corruption of every first token yielded `[0, 0]`. Independent mask contrasts (later minus earlier):

| Change | Graph losses / gains | Graph pp | Bit count change |
|---|---:|---:|---:|
| joint → graph/240 | 85 / 72 | −0.5381 | −47 |
| joint → graph/160 | 61 / 88 | +1.1175 | −43 |
| graph/240 → graph/160 | 55 / 95 | +1.6556 | +4 |

P1 hit, P2 miss, P3 hit. Only the first contrast isolates deleting bit CE at fixed normalization. It measures a whole training trajectory, including changes to clipping and AdamW moments, not a fixed-checkpoint gradient interaction. The second also rescales graph loss. All graph items appeared, but training dose was not varied; insufficient repetition remains possible, not established. Inherited OPS semantics and CPU implementation remain premises. No inference about other seeds, shared subspaces, absence of interference or held-out performance.
