# AX17 HRLR — independent adversarial review

**Established as stated, with interpretation caveats.** Both development seeds passed all three registered training gates. This is a comparison of two complete input renderings, not evidence of a learned general permutation rule. In particular, the change also collapses **2,346 distinct list states to 604 distinct aligned token sequences** across the same 2,416 rows. The model can reuse exactly the same encoded graph across four operations only systematically in the aligned arm.

## Packet replay at dc3c298

One fresh replay, Torch 2.15.0, one CPU thread, scratch `ax17-hrlr.y7syST`. Exact-match prediction (95%): hit. No outcome retries. macOS rejected an optional shell RSS limit before launch; the AX13 peak-RSS checks and runner alarm remained active. Replay took 57.115 s, peak 409,944,064 bytes. Zero replay/audit errors or warnings; verifier stderr contained only OpenSSL configuration notices.

| Dependency | Verdict | Evidence |
|---|---|---|
| Protocol | PASS | `Verification: OK` four times; both `Time stamp: Dec 15 23:32:16 2026 GMT`. Protocol and receipts unchanged from edc2bdb; AX13, H3E dependencies, axiom and configs unchanged from 4552a54. Receipts authenticate the protocol, not execution or absence of prior inspection. |
| Stored predictions | PASS | `audit.py` exit 0; stdout byte-identical to `audit.stdout`. |
| Replay | PASS | Exit 0. Exact counts below; `{'P1': True, 'P2': True, 'P3': True}`. |
| Replay recount | PASS | Audit exit 0. Parsed JSON equal after removing only arm `cpu`, `elapsed`, `maxrss_mac_bytes`, including both G/H and batch hashes, initial/final digests, predictions, masks, controls, counts and rates. |

Independent raw-byte recount, not using the supplied scorer or audit for these counts:

| Seed | Rendering | Exact / 2416 | Discordant / 1208 | Complementary / 1208 | Both correct / 1208 |
|---|---|---:|---:|---:|---:|
|8221|list|1248|652|338|298|
|8221|aligned|2312|104|1104|1104|
|8222|list|494|232|181|131|
|8222|aligned|2338|78|1130|1130|

## Attacks

1. **PASS — split and draws.** `h3e2_fit.training` uses Random(214); each excluded graph still consumes two shuffles and endpoint coin sets per op. Compared the entire list `st` tensor against actual AX6 `splits()` training rows: identical. Weights 4/6 omitted; graph rows 48–2463 only. Audit regenerated pooled then bit draws before G, independent H at seed+10000, and concatenated 16+16 schedules. All arms covered 2,416 rows; sampling with replacement, not unique draws.
2. **PASS — no post-op label feed; alignment is real.** All non-`st` fields shared by identity. Independently checked every aligned sequence against the pre-op bits, including padding, and every target by pulling source edges back through inverse vertex maps `10234,01432,40123,12340` for `s,t,r,R`. List lengths 3–33, aligned 12, width 48. `Matched(base,0)` is iterative: `logits_of` → `run_iter` uses state, pad mask and separate op/length; `loss_of(...,False,0.)` uses answers for CE only, not `full` or TP. Learned positional embeddings and separate workspace/output queries do not hard-wire input slot i to output i. But canonical adjacency already supplies all ten answer coordinates up to op-specific routing, including explicit zeros. Copying unchanged solves only 84,84,4,4 rows respectively. Even the best deterministic op-blind aligned lookup solves at most 664 rows (sum of largest target multiplicity per graph). This rules out ignoring the op, not memorizing conditional mappings. List shuffles are frozen per row, not resampled; their incidental operation fingerprints are absent in aligned inputs.
3. **PASS — pairing.** Enumerated binary tuples excluding weights 4/6; keyed by tuple and op, paired first-bit-zero states to bitwise inverses. Exact saved map, every index once, 504 weight-five pairs. Inverse edge lookup permutes coordinates, so answers complement. Replay rejected the partner swap and invalid 2/−1 pseudo-complements. All real prediction bytes were binary despite five-way argmax.
4. **PASS — discrimination.** Independent (exact, discordant, complementary, both) controls: oracle `(2416,0,1208,1208)`, zero `(4,4,0,0)`, flip one bit on one side `(1208,1208,0,0)`, invert every answer `(0,0,1208,0)`. The last defeats a complement-only success criterion; list complementary counts also exceed both-correct counts.
5. **PASS — gates and matching.** Minimum integer gains (exact, discordance reduction, both) = (242,61,121); observed (1064,548,806) and (1844,154,999). AX13 checks cloned start tensors/digests, 1,200 updates × 32 rows, 320 labels/update, mean CE, AdamW decay .01, lr .001 × min(1,step/150), clip 1, finite loss, gradient norm, final parameters and logits. Equal updates do not imply equal runtime. Exact = discordant + twice both, so the gates are not independent replications.

**Scope.** No held-out inference, exact equivariance, seed-population estimate or isolated length effect. Canonicalization, cross-op reuse, token vocabulary, explicit absences and positional alignment all change together. To isolate canonical order, compare a fixed scrambled ten-bit input order with the same labels, lengths and cross-op reuse; to isolate reuse, share one list shuffle per graph across ops. Neither control was required for this narrow fit claim.
