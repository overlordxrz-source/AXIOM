# AX12 H2 · independent adversarial review

**PASS — established as stated for the registered finite support calculation.** Both forecasts hit. The intercept matters: excluding it would fail the mixed gate on the third law. This is not a rescue of the earlier `H2E2_forks.md` results. Reviewed at `4deaafc` against `PACKET_AX12_h2.md`.

## Packet replay

| Row | Verdict | Evidence |
|---|---|---|
| Freeze | PASS | Packet diff against `98626a3`: exit 0, silent. Protocol also unchanged from `26a2b7a`; H2 code and raw outputs unchanged from `5ecc32d`. |
| Timestamp | PASS | `openssl ts -verify` with `/etc/ssl/cert.pem`: `Verification: OK`. Additional checks below. |
| Identity | PASS | Both packet SHA-256 lines below match. Independently hashed protocol and receipt agree with raw `protocol_sha256` and `digicert_sha256`. |
| Computation | PASS | `python3 -B -W error experiments/ax12_h2.py` to fresh scratch, then `cmp` against `results/AX12_h2/run.json`: exit 0, silent. Archived and replay stderr both 0 bytes. Predicted byte match (.90): hit. |
| Interpretation | PASS | Rebuilt every flag, count, rate, witness and gate in `research/experiment_reports/AX12_h2.md`. Independent integer/rational check without importing the experiment: exit 0, zero errors or warnings. |

```text
fb0fbd6e0a71f20d858bb88f17c78d124af4c4c843bee81fe5fb803cf04d0890  research/stamps/AX12/digicert.tsr
5f9d1121aa39149a7c53617c2993a30044dc2629fe3c11fc0bd9d6676429c34f  results/AX12_h2/run.json
```

**Chronology.** For each receipt I checked both `-data` and `-queryfile` (matching directory's `request.tsq`); all returned `Verification: OK`. Signed times on 2026-12-15 GMT from `openssl ts -reply -text`:

| Data | DigiCert | Sectigo | Request nonce |
|---|---|---|---|
| `research/preregistrations/AX12.md` | 23:14:50 | 23:14:53 | `0x7433C1B5304B98F6` |
| `research/stamps/AX12_manifest.sha256` | 23:18:27 | 23:18:27 | `0xB10BDF1391F2FC5E` |

`shasum -a 256 -c research/stamps/AX12_manifest.sha256` returned `OK` for every entry, including the protocol, both opening receipts, H2 script, raw JSON and stderr. Trust depends on the local roots and authorities; FreeTSA not counted. The raw JSON binds the DigiCert receipt, and the signed closing manifest binds that JSON. This supports existence of the archived package by closing time, **not** when the calculation first ran. The report's “verified ... before computation” is consistent with commit order but not independently provable from these signatures; earlier trials or repackaging cannot be excluded.

## Attacks

1. **PASS — coverage and pairing.** Regenerated input triples and noise vectors as ascending binary indices with 0 mapped to −1. All eight rows and all 256 distinct vectors matched in order. Each vector reproduced all three laws in order `(1,0), (0,1), (1/2,1/2)`. Three zero-noise controls stayed separate.
2. **PASS — projection and branches.** For feature row `f=(x,y,xy,1)` and truth `t=(1,b,c,0)`, products of distinct columns average to zero by sign symmetry; squares average to one. Thus `u=8t+Σ f ε` is eight times the fitted projection. Each step halves the remaining gap. In units of `1/2048`, the fork is `240u`, untouched endpoint `255u`; change only the selected endpoint coordinate to zero for a clamp or `240u_j` for reset. All projections and forks matched. Clamp and reset risks differed in 2,668 comparisons including controls, so substituting one for the other is detectable.
3. **PASS — clean risk and corruption.** For each scaled endpoint `w`, set `d=w−2048t`. Checked `Σ(f·d)² = 8 Σ d_j²` and matched `Σ d_j² / 2048²` to all 6,939 recorded risks, without noisy test labels. Clean deletion gains: absent 0, unit −65535/65536, half −65535/262144; no clean mixed flags. Adding one to the actual untouched intercept on clean law one changed risk from `1/32768` to `32769/32768`, breaking raw agreement as required.
4. **PASS — same-fork signs.** For each law and vector, used only `g_j = none − delete_j`, requiring some `20g_j ≥ 1` and some `20g_j ≤ −1` on that fork. No exact threshold ties. Counts **220, 220, 190** out of 256 give **55/64, 55/64, 95/128**, all above 1/4. Excluding the intercept instead gives **186, 186, 36**. The protocol lists the intercept as a feature with no exemption; the result relies on treating it as deletable.
5. **PASS — directed y reversal.** Multiplying each noise bit by its row's y is a bijection. With `k` positive products, projected y noise is `a=(k−4)/4`. Put `s=255/256`. First-law gain is `(s(1+a)−1)²−1`; second-law gain is `(sa)²`. Harm then benefit at the registered cutoffs selects `k=1,2,3,5,6,7`: binomial contributions in order 0 through 8 are `0,8,28,56,0,56,28,8,0`. At the extremes first-law gains are 0 and −255/16384 (insufficient harm); at 4 second-law gain is zero. Total **184/256 = 23/32 > 1/8**, matching the paired flags. Only the last row positive gives `−985575/1048576` then `+65025/1048576` as reported.

**Boundary.** Uniform independent signs, fixed full factorial, the same noisy projection after the fork, and fresh uniform risk against the mean are design assumptions. An absent coordinate can carry projected noise, so deleting it can help without any distribution shift. This establishes availability of opposite effects, not a way to predict them, structural holdout, transfer, or grounds to advance to E3.
