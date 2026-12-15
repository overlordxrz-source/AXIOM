# Independent review · AX15

**PASS — established as stated for descriptive analysis of the archived AX13 training-set masks.** P1 and P2 hit; P3 missed. No new evaluation or training. The masks are evidence of recorded predictions, not an independent reproduction of model fitting.

## Evidence and chronology — PASS

In a scratch export, `python3 -B -m experiments.ax15 > replay.json` and `cmp replay.json results/AX15/run.json` both exited 0, no warnings or errors (exact-match prediction .95 confirmed). `shasum -a 256 -c` passed both manifests. `sh scripts/verify_stamp.sh` verified each opening plan and closing manifest against both issuers and requests. On 2026-12-15 UTC (DigiCert / Sectigo): AX13 opened 23:18:48 / :49 and closed 23:25:31 / :31; AX15 opened 23:25:53 / :54 and closed 23:26:21 / :21. Git likewise orders AX13 close `a0ea34e`, AX15 plan `eebaddc`, receipts `729ae81`, results `8dde2c9`, manifest `5e24dac`, close `1983b41`.

Both manifests bind the same AX13 JSON (`5faa370e…`); the AX15 manifest binds its plan, opening receipts, analysis and output, not the report prose or all imports. The timeline supports the documented order, not proof that nobody inspected strata earlier. Aggregate outcomes were known.

## Independent reconstruction — PASS

I unpacked AX13 bytes MSB-first with NumPy, reshaped each mask to 604 × 4, and enumerated integers 0–1023 excluding popcounts 4 and 6. For every row after the 48 bit items I decoded the e1 input edge set, checked the operation ID and independently permuted vertices to compare all ten answer bits. This checks within-density order beyond AX15’s answer sums. AX13 `score` checks packed order against exact predictions; I did not regenerate logits.

For densities **0,1,2,3,5,7,8,9,10**, cell sizes per operation are **1,10,45,120,252,120,45,10,1**. All density and operation margins matched the replay. Regenerated schedule hashes and distinct row counts matched AX13; coverage is not mask length.

| Arm | Covered | Correct / 2416 | Hits by density | Hits s,t,r,R (each /604) | Extreme − middle (pp) |
|---|---:|---:|---|---|---:|
| 221 repeat | 2416 | 131 | 4,4,24,27,28,26,11,3,4 | 37,28,31,35 | 12.930 |
| 222 repeat | 2414 | 496 | 4,29,80,95,118,73,65,28,4 | 139,135,103,119 | 59.331 |
| 221 fresh | 2416 | 797 | 4,37,145,343,187,63,13,1,4 | 186,236,141,234 | 22.141 |
| 222 fresh | 2416 | 583 | 4,37,92,98,139,100,87,22,4 | 159,145,146,133 | 59.012 |

- **P1 PASS (hit).** Pooling 0,1,9,10 versus 3,5,7 gives 15,65,46,67 of 88 versus 81,286,593,337 of 1968 in table order. Densities 2 and 8 enter neither pool but remain in operation and overlap totals. This is not a tail-by-tail result: fresh 221 has only 1/40 at nine edges.
- **P2 PASS (hit).** In a cell of size n with a and b hits, each of the a positions has marginal chance b/n under the specified shuffle. Summing exact products over the 36 cells gave fresh observed 331, expected 19337/84, excess 8467/84 ≈ 100.80; repeat 93 versus 104033/2520. No independence across rows is needed for that expectation or warranted for inference.
- **P3 PASS (correctly scored miss).** Fresh best–worst gaps were 95/604 (15.73 pp) and 26/604 (4.30 pp); only the first cleared 10 pp. Fresh minus repeat counts were (149,208,110,199) and (20,10,43,14), not counts of individual corrections.
- **Controls PASS.** Replay exercised zero and identical perfect masks. My independent overlap check recovered 120 observed and expected for identical masks filling only the three-edge t cell, then 60 observed versus 30 expected for identical half-cell masks. Flipping one archived hit bit in memory without changing the total triggered AX15’s mask assertion. Totals alone would miss a count-preserving permutation; the signed input and ordering checks matter. AX15 itself does not verify signatures or schedule coverage.
- **Scope PASS.** The exploratory three- versus seven-edge contrast (343 vs 63; 98 vs 100, each /480) is seed-dependent. Relabeling permutes the ten possible edges, so it commutes with complement, but the rendered edge list and target density change. These margins cannot isolate a mechanism, establish generalization, or locate an architectural failure.
