# AX20 · Independent adversarial review

**Established with caveats — numeric training fit only.** Both B/C fits on both seeds reproduced, including final parameter digests and prediction bytes. P1 and P3 missed; P2 and P4 passed. No discrepancy in the report's counts. P4 is not independent evidence of learning complement symmetry. A was recounted from AX17, not refitted.

## Packet replay and provenance

Offline, one CPU thread, Python 3.12.11 / Torch 2.15.0, packet environment, fresh scratch `ax20.ofNvMx42` under the Hermes scratch root. Reviewed evidence through `ecdab7c`. Prediction (90%): pre-fit failure then exact corrected replay; stop for provenance failure or original training. **Hit.**

|Check|Verdict and evidence|
|---|---|
|AX20 / AX17 verification|PASS. `sh results/AX20/verify.sh`: 8 `Verification: OK`, 14/14 AX17 entries OK. Also ran `sh scripts/verify_stamp.sh research/stamps/AX20_manifest.sha256 research/stamps/AX20_close` and `shasum -a 256 -c research/stamps/AX20_manifest.sha256`: 4 verification OK, 30/30 entries OK. Request and data verified separately against system CA roots.|
|Failed preflight|PASS. Before retraining, ran `.venv/bin/python results/AX20/ax20.py "$TMPDIR/fail.json"`: exit 1, JSON and stdout byte-identical to root run, `seeds={}`, line 127 `TypeError: 'str' object is not callable`. Manifest loop bound local `digest` to text. Preparation and AX17 reference reads preceded failure; AX20 training starts only at line 137. Separate archived `red` exit 1 is an import error.|
|Completed source|PASS. Root vs attempt2 diff exit 1: only `digest` → `expected` at lines 99–100. `cmp` against `experiments/ax20.py` exit 0.|
|Transform / boundaries|PASS. Packet `test.py` stdout byte-identical, including `distinct: 604`, `identities: 2416`, `corrupted_target_rejected: True`, `moved: 2048`. Wrong partner and duplicated fresh half rejected by inherited checks.|
|Saved bytes|PASS. Packet `audit.py` stdout byte-identical; `{'P1': False, 'P2': True, 'P3': False, 'P4': True}`. Independent reconstruction below.|
|Additional requested training replay|PASS. `.venv/bin/python -m experiments.ax20 "$TMPDIR/replay.json"` exit 0, 42.494 s, peak 405766144 bytes. Entire parsed JSON equal after removing only elapsed, RSS and four CPU times. Original training CPU sum 38.074264 s. Zero unexpected runner errors/warnings; stderr only OpenSSL configuration notices. One reviewer comparison attempted before JSON flush failed to parse; reran comparison after exit, not training.|

**Chronology — PASS for recorded sequence, PARTIAL for exclusivity.** On 2026-12-15 UTC, both AX17 closing stamps read 23:36:20 and both AX20 protocol stamps 23:42:39. Local JSON birth/modification times: failed 23:44:18–19, completed 23:44:44–45:25; corrected archive source mtime 23:44:39. Evidence commit `793dd36` at 23:46:16; AX20 close DigiCert 23:46:20, Sectigo 23:46:21. No B/C outcome in the failed path. Both attempts were committed together. Timestamps attest existence by signing, not start times, blindness, or absence of other unlogged runs. Local times are corroboration, not signed execution logs.

## Independent attacks

**Graph semantics and cohort — PASS.** Enumerated ten-bit tuples excluding weights 4 and 6, crossed with s,t,r,R. For each output edge pulled its endpoints back through the inverse vertex permutation; computed each recoded bit as the other nine bits' sum modulo two. Compared all padded state tokens, operation IDs/lengths, domains and ten targets against rendered tensors. A uses `(x,gx)`, B `(T(x),gx)`, C `(T(x),T(gx))`. The 604-state support is closed because odd weights exchange with their complements, even weights stay fixed. All 2,416 keys unique. Lookup by `(1−x,g)` reproduced the 1,208 disjoint pairs in order, using graph-local indices, not the global offset 48.

**Consumed fields — PASS.** `ax13_dose.train` indexes fresh rows, checks 320 labels/update, calls `loss_of(...,False,0.)`. Iterative HRLR consumes `st`, its padding mask, `ops`, `olen`; CE consumes `ans`. The stale list `full` and TP tensors are sliced but unused. On seed 8221's first C batch, initialized HRLR CE was 1.49549949 both with all fields and with only those four; complementing labels gave 1.49152064, substituting A states 1.53302264. No bits or held-out graph rows trained or scored. Preparation's list CE is no-gradient, not an update.

**Initialization / schedule — PASS.** Built HRLR directly at d32/K10/2 encoder layers/ff64, seeded Torch, hashed ordered parameter bytes. Advanced the seeded generator past pooled and bits draws, generated graph G and independent seed+10000 H, hashed concatenated int64 batches. Both matched AX17 aligned and AX20; 1,200 × 32 draws with replacement, indices 48–2463, every graph row covered. SHA-256 prefixes:

|Seed|Initial|Fresh|Positions differing under mapping / 38,400|
|---|---|---|---:|
|8221|`9d0a33da33d4e8bc`|`c8a17048e32fb936`|32,593|
|8222|`8e4bab4284aef4f0`|`de102d5b383cee1e`|32,484|

The mapped schedule digest also matched. C at `(T(x),g)` renders A at `(x,g)` by involution and commutation. **Actual C used fresh, not mapped.** C and A share the rendered dataset as a multiset, not the ordered batches; their fit difference cannot isolate a supervision benefit over A.

**Scoring — PASS.** Independently unpacked AX17 A and AX20 B/C bytes, checked binary values, decoded C by nine-bit parity, rebuilt big-endian item masks and counted physical exact / exactly one / complementary / both. Raw and physical correctness coincide by bijection, not two independent tests.

|Seed|A|B|C|
|---|---|---|---|
|8221|2312 / 104 / 1104 / 1104|1621 / 295 / 696 / 663|2366 / 48 / 1159 / 1159|
|8222|2338 / 78 / 1130 / 1130|1910 / 86 / 951 / 912|2386 / 30 / 1178 / 1178|

Poisoning one coordinate per row with paired 2/−1 left all 2,416 rows invalid, zero exact and zero complementary. Complementing the encoded oracle produced zero correct but 1,208 complementary; the oracle gave 2,416 correct and 1,208 both. Real B had 33/39 complementary pairs with neither answer right.

**Gates — PASS.** `(A,B,C,comp)=(2054,1329,2054,604)` passes all; `(2053,1329,2053,603)` fails all. Minimum differences 725 rows, C minimum 2,054, complements minimum 604. A−B = 28.601/17.715 pp; C−B = 30.836/19.702 pp. Seed vectors F/T/T/T and F/T/F/T require conjunction, not averaging. P4 caveat: both-correct pairs necessarily count as complementary. On 8222 even the worst pairing gives at least 1910−1208 = 702 both, already above threshold. On 8221 the observed 663 both also suffice. This is not a test of equivariance beyond accuracy.

**Dependency boundary — PARTIAL.** AX20 binds the AX17 HRLR JSON and opening receipts; the separately verified AX17 manifest binds `ax17_hrlr.py`. Neither manifest independently freezes the whole runtime: `ax13_dose.py`, H3E helpers, `axiom` model/universe code and configs rely on Git comparison to `8b3b69d`; `scripts/verify_stamp.sh`, installed libraries, OpenSSL and trust roots remain external assumptions. The report itself is not a manifest entry. No inference to transfer, exact learned symmetry, necessity, or a unique causal mechanism.
