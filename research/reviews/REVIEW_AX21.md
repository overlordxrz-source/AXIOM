# AX21 independent review · 19b91fa

**Established as stated for the archived training predictions.** P1 hit; P2 and P3 missed. No training, new holdout or inference of a learned algorithm. Prior art: AX20 supplies predictions and known aggregate results; AX21 is a secondary recount.

## Evidence and replay

- **PASS — provenance.** `shasum -a 256 -c` passed for both AX20 and AX21 manifests, including the same AX17 aligned archive and AX20 attempt2 predictions. `sh scripts/verify_stamp.sh` on each plan and closing manifest verified both authorities against both query and data (`Verification: OK` throughout). On 2026-12-15 GMT, AX20 closed at 23:46:20/21; AX21 opened at 23:46:49 and closed at 23:47:27 (both authorities). The JSON stamp matches opening DigiCert SHA-256 `4eb97442ff1fa4dc2348d67453049d14d7d6cf4618da9c7201c474de33025e39`. Receipts bind bytes, not analyst blindness or execution time. The report itself is not in the closing manifest.
- **PASS — replay.** In a fresh temporary directory with linked inputs and environment, `.venv/bin/python -BWerror -m experiments.ax21` exited 0, empty stderr, stdout byte-identical to `results/AX21/run.json` (4079 bytes, SHA-256 `892f8a093f23de7c3c1872839cc901974a94cc89f13b89266bc408dffbaea0cf`). Independent recount also exited 0; no errors or warnings in either check.

## Independent reconstruction

**PASS — rows and decoding.** Without importing experiment code, enumerated integers 0–1023 as ten lexicographic edge bits, excluding weights 4 and 6. For each operation s,t,r,R, pulled each output edge back by the inverse vertex permutation. Complement pairs map graph rank j to 603−j at fixed operation; all 1208 pairs match both archives. Pair order alone would not identify labels. Checked every exact-match mask and aggregate against reconstructed targets. Started from raw `predictions` for all arms, checked binary labels and length, left A/B unchanged and XORed C with 1023 iff its **predicted** weight was odd. This is self-inverse because ten-bit complement preserves parity. Both B/C decoded streams matched byte for byte.

**PASS — scores.** Each cell under even/odd gives exact rows and total wrong bits. Divide wrong bits by 3680 or 20480 respectively for label error. All Hamming histograms, shortcut and reverse counts, rates and balanced scores matched the archived JSON (balanced tolerance 1e−15).

| Seed | Arm | Even /368 | Odd /2048 | Exact /2416 | Balanced |
|---|---|---:|---:|---:|---:|
|8221|A|355; 14|1957; 92|2312|96.01%|
|8221|B|23; 1442|1598; 509|1621|42.14%|
|8221|C|360; 65|2006; 364|2366|97.89%|
|8222|A|362; 6|1976; 73|2338|97.43%|
|8222|B|14; 834|1896; 194|1910|48.19%|
|8222|C|364; 36|2022; 234|2386|98.82%|

## Attacks and gates

- **PASS — imbalance and controls.** Even weights 0,2,8,10 contribute 1,45,45,1 graphs; all 512 odd graphs remain. Four operations per graph give 368 even and 2048 odd rows. Oracle, complement(gT(x)), reverse and one-row cyclic shift returned exact counts `[368, 2048]`, `[0, 2048]`, `[368, 0]`, `[16, 38]` respectively. The shift fails perfect recovery as required. The symbolic rule knows g and scores above both B totals solely by solving the majority stratum; balanced exact is 50%, not chance performance.
- **PASS — gate implementation.** Exact rational comparisons in seed order 8221, 8222 reproduced `[True, False, True]` and `[True, False, False]`. P1 (B odd minus even ≥30 pp): 71.78, 88.77 pp. P2 (whole wrong shortcut ≥50% of evens): 8/368 = 2.17% each. On evens the shortcut is the ten-bit inverse of truth, so only Hamming distance ten qualifies, not any wrong row. P3 (odd A minus B ≥5 pp): 17.53, 3.91 pp. Both seeds were required for each forecast.
- **PASS — scope.** The parity split describes fit on this support. Weight, frequency and encoding vary with parity. Reweighting does not test balanced training. Rare exact inversions contradict the literal forecast but neither identify nor exclude partial reliance on a shortcut.
