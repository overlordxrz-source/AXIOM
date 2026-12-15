# AX18 independent review — established with caveats

**PASS for the frozen-score comparison; PARTIAL for chronology.** P1 hit, P2 and P3 missed. The receipts establish commitments, not analyst blindness. Reviewed against `PACKET_AX18.md`, the AX18 protocol and report, and F014. No training or model inference.

## Replay and independent checks

- **PASS — replay.** From repo root, `python3 -B -m experiments.ax18_predict` and `python3 -B -m experiments.ax18_score`, stdout redirected to separate files in a fresh temporary directory under `$TMPDIR`, both exited 0 with empty stderr (zero errors/warnings). Both byte comparisons to `results/AX18/{forecasts,score}.json` passed, as predicted. The scorer reads the archived forecast, identical to the replay. The predictor uses AX13 fresh masks only, not AX17. The scorer pins the forecast digest; signature validation is separate.
- **PASS — order and masks.** Following `experiments/h3e2_fit.py:31–48`, `ax13_dose.py:65–75` and `ax17_hrlr.py:129–140`, independently enumerated ten-bit integers in ascending order, skipping weights 4 and 6, then s,t,r,R. For each output edge in lexicographic order I read its inverse image under the operation. Every ten-byte AX17 answer was binary; whole-answer equality matched every MSB-first mask bit and count in all four arms. All 1,208 stored pairs matched lookup by XOR 1023 at unchanged operation. AX13 fresh masks had 797/583 hits, 331 shared; AX13 has no raw answer vectors to independently regrade. Both run source hashes matched. Perfect/opposite controls returned 0/1; flipping one archived mask bit in memory was rejected in each arm.
- **PASS — cells and probabilities.** Independent stdlib reconstruction used generator closure, not permutation minimization. Full S5 orbits give size of Aut via 120/orbit length. For a swap, generate its centralizer by the swap and two transpositions generating S3 on the other vertices; for a rotation use its powers. Merge complements only at weight five for joint, not shape. Joint need not refine shape. Within edge count × operation the four partitions yielded 36/76/88/348 cells, each covering all 2,416 rows. For cell size m and pooled hits a, every stored probability equaled the float of the rational (a+1)/(2m+2). No missing cells.
- **PASS — AX13 cross scores.** Fitting only the other seed with denominator m+2, testing 221 then 222: base .22372161/.24055381, size .22913030/.18748031, shape .23132180/.18879621, joint .21169949/.18763493. Size loses to base on 221.

## PASS — AX17 Brier scores and decisions

Exact rational mean squared errors and contrasts agreed with the archived floats within 1e-12; rounded below. B = base, A = symmetry size, S = shape, J = joint. Order is best first.

| Arm | Hits | B | A | S | J | B−A | J−A | Order |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| list 8221 |1248|.28001689|.27219991|.27043538|.26394187|+.00781697|−.00825804|J S A B|
| list 8222 |494|.16465975|.11289149|.11901009|.11799082|+.05176826|+.00509934|A J S B|
| aligned 8221 |2312|.52255860|.56936088|.56827421|.53610432|−.04680228|−.03325655|B J S A|
| aligned 8222 |2338|.52878825|.56700493|.56632030|.53341319|−.03821668|−.03359174|B J S A|

P1 (.7): both list gains clear .005. P2 (.4): both aligned gains are negative. P3 (.6): joint is worse than size only on list 8222. **PASS — interpretation** limited to these seeds and identical training rows. Near-ceiling aligned success can undermine calibration; these scores do not isolate ranking, establish why transport failed, rule out learned symmetry, or test unseen graphs.

## Receipts and timing

**PASS — integrity.** `sh scripts/verify_stamp.sh <payload> research/stamps/<directory>` returned `Verification: OK` for both query and payload at each authority (DigiCert and Sectigo). Both agreed on each time below, 2026-12-15 UTC. `shasum -a 256 -c` passed all entries of all three closing manifests, including all 11 AX18 entries. Substituting score bytes for the forecast against its DigiCert reply produced `message imprint mismatch` / `Verification: FAILED` as expected.

| Directory | Payload | UTC |
|---|---|---|
| AX13_close | research/stamps/AX13_manifest.sha256 | 23:25:31 |
| AX18 | research/preregistrations/AX18.md | 23:33:04 |
| AX18_predictions | results/AX18/forecasts.json | 23:34:07 |
| AX17_close | research/stamps/AX17_manifest.sha256 | 23:36:20 |
| AX18_close | research/stamps/AX18_manifest.sha256 | 23:36:56 |

**PARTIAL — access timing.** The forecast embeds the opening DigiCert receipt digest. Local metadata places forecast modification at 23:33:56, AX17 HRLR stdout creation at 23:34:00 and run.json creation/modification at 23:34:01/23:34:48 (reported elapsed 47.11 s). The output file opens before `run()` evaluates; creation does not mean results were present. The forecast signature thus falls during the apparent run, before local completion. Local times are mutable; the AX17 close is not a lower bound on when outcomes became available. Neither dispatch time nor first inspection is independently certified. The scorer commit `4c9eba4` follows AX17 close; the metric and thresholds, not the scorer implementation, were committed by the opening protocol. Treat “before seeing scores” as analyst testimony, not proof of blinding or pre-launch registration.
