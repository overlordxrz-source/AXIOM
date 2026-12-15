# AX19 · independent adversarial review at b232b78

**Established with caveats — saved training outcomes only.** P1 missed separately on both seeds; P2, P3 and P4 passed separately and jointly. No numerical discrepancies or held-out/answer leakage found in the reviewed path. This is a recount, not a reproduction of fitting. Prior art: AX17 HRLR review identified reuse imbalance; AX19 reuses known outcomes and seeds. My 90% replay prediction held; neither stop condition (bad receipt or held-out training row) fired.

## Attacks

1. **PASS — bytes and receipt order; execution chronology only corroborated.** Offline `scripts/verify_stamp.sh` checked DigiCert and Sectigo against both request and data for each opening and closing, trusting local CA roots. Both authorities agree for each event (2026-12-15 UTC): AX17 open 23:32:16, close 23:36:20, AX19 open 23:39:02, close 23:42:08. AX19 DigiCert against AX17 text failed as required (`message imprint mismatch`). Independently hashed Git blobs: AX17 14/14 at 8b3b69d, AX19 25/25 at b232b78; checked receipt directories against commits including 39789eb. AX19 closure covers opening responses, protocol, runner, archived logs and AX17 HRLR JSON. The raw JSON binds both opening responses and AX17 manifest. AX17 pins its runner, not AX13, H3E helpers, universe/model code or config. Those and the verifier were unchanged across 8b3b69d, 39789eb and the reviewed tree; Git comparison is not TSA coverage. Neither closure certifies the environment, report prose or actual execution. Local mtimes (UTC) show verification ending 23:39:42, run stderr 23:40:32, JSON 23:41:12, audit exit 23:41:18, consistent with 39.469 s elapsed after opening. Mutable times and hashes cannot prove pre-fit verification, blindness, lack of retries or that predictions came from these weights.
2. **PASS — rendering.** Parsed original edge triples into ten-bit graph keys, indexed `s` by operation ID 0, not stride. All 2,416 unique graph/op keys matched inverse-vertex lookup targets for s/t/r/R, length-one operations and −1 fillers. Shared rows equal their keyed `s` including trailing pads, unchanged nonpad lengths; 1,771 rows changed, 2,346 distinct lists became 604. Built expected binary tokens directly from edge presence at [3,8,1,6,9,0,7,4,2,5], including delimiters and padding. Identity and inverse instead of forward gather each disagree on 2,400 rows. Both rendered tensor hashes match JSON. Non-state fields unchanged.
3. **PASS — pairing and leakage checks.** Rebuilt H directly with Torch seed, d=32/ff=64, hashed concatenated parameter bytes; checked both prepared copies equal and storage-disjoint. Replayed RNG after pooled and bit draws, independently drew H at seed+10000. Initial, G, H and concatenated batch SHA256 matched both records and all arm schedules (initial/batch prefixes 8221 `9d0a33da/c8a17048`, 8222 `8e4bab42/de102d5b`). Each 1200×32 schedule covers precisely indices 48–2463. No 4/6-edge graph in inputs or targets: vertex relabeling preserves size. `h3e2_fit.training` advances RNG for excluded sizes without using their labels. AX13 preparation checks original list CE under no-grad; each fit starts afresh with AdamW .001, decay .01, 150-step warmup, CE only, norm clip 1. No AX17 predictions feed the optimizer. At initialization all four full graph logits tensors were bit-identical after deleting every batch field except `st`, `ops`, `olen`; `logits_of` uses this non-sequence path, not stale `full`, `tp` or `ans`. Evaluation deliberately scores the training rows themselves.
4. **PASS — independent raw recount.** Without calling either scorer for counts, paired `(x,op)` with `(1023 XOR x,op)` by dictionary. Both saved pair tables matched exactly, every index once. Split each arm’s 24,160 bytes into ten-byte vectors; required binary alphabet, compared with independently relabeled targets, counted pairs by number correct and separately tested bitwise inversion. All eight tuples match below. Oracle gave 2,416 exact and 1,208 both; inverted oracle gave 1,208 complementary but zero exact/both. Injected byte 2 rejected. Real complementary-but-wrong counts (8221/8222): list 40/50, shared 55/58, both binary arms 0/0. AX17 input validation rejects swapped partners; audit alone permits classes 2–4 but counts them invalid, not complementary.
5. **PASS — exact decisions, limited interpretation.** Minimum P1 gain 242 rows, maximum absolute P2 gap 120 rows, minimum P3 gain 484 rows (denominator 2,416); P4 minimum 1,027 both-correct pairs of 1,208. Signed P1/P2/P3 numerators and P4 counts: 8221 `(−446,+77,+1587,1181)`; 8222 `(+98,−1,+1745,1129)`. No pooling or rounded tests. Equal reuse does not equalize length, tokenization, position or representation; copying `s` changes surface selection and diversity. The fixed permutation preserves stable slots. This does not isolate reuse, establish equivalence across permutations, test generalization or identify a neural mechanism.

## Packet replay · offline, one thread, no training

All four rows **PASS**, exit 0, zero unexpected errors/warnings (OpenSSL configuration notices). With packet exports and `d=results/AX19`: `sh "$d/verify.sh"` (8 verifications, 14 entries); `cmp experiments/ax19.py "$d/ax19.py"` (silent); `.venv/bin/python "$d/test.py"`; `.venv/bin/python "$d/audit.py" "$d/run.json"`. Fresh scratch stdout matched all three archives byte-for-byte. Exact lines in order:

```text
Verification: OK
Verification: OK
Time stamp: Dec 15 23:39:02 2026 GMT
Verification: OK
Verification: OK
Time stamp: Dec 15 23:39:02 2026 GMT
Verification: OK
Verification: OK
Time stamp: Dec 15 23:36:20 2026 GMT
Verification: OK
Verification: OK
Time stamp: Dec 15 23:36:20 2026 GMT
research/stamps/AX17/digicert.tsr: OK
research/stamps/AX17/sectigo.tsr: OK
research/preregistrations/AX17.md: OK
experiments/f014.py: OK
experiments/ax17_hrlr.py: OK
experiments/ax17_h2.py: OK
results/F014/run.json: OK
results/AX17_hrlr/run.json: OK
results/AX17_h2/run/A.npz: OK
results/AX17_h2/run/B.npz: OK
results/AX17_h2/run/ax17_h2.py: OK
results/AX17_h2/run/fit1.npz: OK
results/AX17_h2/run/fit2.npz: OK
results/AX17_h2/run/summary.json: OK
{'shared-list': {'identities': 2416, 'distinct': 604, 'states_sha256': '76403fbe4d03a5420184962e70f0067502575755f44bd8914e8f420682ab1132'}, 'scrambled': {'identities': 2416, 'distinct': 604, 'states_sha256': '0e66c7596782829c2ea7a6207ebce5119edc7e59569389ab0f85309b77006d32'}, 'one_bit_rejected_at': 4, 'wrong_order_rejected_at': 4}
render and threshold tests passed
8221 list {'correct': 1248, 'discordant': 652, 'both': 298, 'complementary': 338, 'invalid_labels': 0, 'invalid_rows': 0} 51.66 53.97 27.98 24.67 10.107809999999999 2416
8221 aligned {'correct': 2312, 'discordant': 104, 'both': 1104, 'complementary': 1104, 'invalid_labels': 0, 'invalid_rows': 0} 95.70 8.61 91.39 91.39 10.012694 2416
8221 shared-list {'correct': 802, 'discordant': 376, 'both': 213, 'complementary': 268, 'invalid_labels': 0, 'invalid_rows': 0} 33.20 31.13 22.19 17.63 9.127395 2416
8221 scrambled {'correct': 2389, 'discordant': 27, 'both': 1181, 'complementary': 1181, 'invalid_labels': 0, 'invalid_rows': 0} 98.88 2.24 97.76 97.76 9.117325 2416
8221 [-18.460264900662253, 3.187086092715232, 65.68708609271523] 97.76490066225166 {'P1': False, 'P2': True, 'P3': True, 'P4': True}
8222 list {'correct': 494, 'discordant': 232, 'both': 131, 'complementary': 181, 'invalid_labels': 0, 'invalid_rows': 0} 20.45 19.21 14.98 10.84 10.365441 2416
8222 aligned {'correct': 2338, 'discordant': 78, 'both': 1130, 'complementary': 1130, 'invalid_labels': 0, 'invalid_rows': 0} 96.77 6.46 93.54 93.54 11.969881 2416
8222 shared-list {'correct': 592, 'discordant': 188, 'both': 202, 'complementary': 260, 'invalid_labels': 0, 'invalid_rows': 0} 24.50 15.56 21.52 16.72 9.101549000000002 2416
8222 scrambled {'correct': 2337, 'discordant': 79, 'both': 1129, 'complementary': 1129, 'invalid_labels': 0, 'invalid_rows': 0} 96.73 6.54 93.46 93.46 9.289055999999995 2416
8222 [4.056291390728477, -0.041390728476821195, 72.22682119205298] 93.46026490066225 {'P1': False, 'P2': True, 'P3': True, 'P4': True}
{'P1': False, 'P2': True, 'P3': True, 'P4': True} {'d': 32, 'K': 10, 'enc_layers': 2, 'ff': 64} 2.15.0 39.46928024999215 408076288
new training CPU 36.635324999999995
```
