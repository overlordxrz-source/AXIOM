# Independent review · AX16 at 0b837da

**Established with caveats for the two archived samples.** P1 and P3 hit; P2 missed. Lower error across all coordinates coexists with lower realized decision value on A. This is secondary analysis of known AX14 outcomes, not another held-out test.

## Independent reconstruction — PASS

Before reading the AX16 runner or report, I used `research/preregistrations/{AX14,AX16}.md`, `results/AX14_h2/{heldA.npz,heldB.npz,summary.json}`. These inputs are unchanged since AX14 close `95a7096`. No fitting. Deleting a coordinate changes squared loss by a saving of `(z−β)²−β²` (maximum discrepancy from stored truth 1.78e−15). I substituted u for β for the fixed probe and used the frozen context coefficients on `(1,z²,σ²,zu)`. I prepended a zero-valued abstention column before argmax so zero ties abstain. Both policies replayed every stored action and, indexing stored truth, every stored gain exactly. Independent numerical totals, groups, shifts and MSEs agreed with `results/AX16/run.json` within 1e−13 absolute; counts exact.

| Check | A | B |
|---|---:|---:|
| P1 coordinate MSE, context / probe | 0.618474 / 1.355722 | 0.275570 / 0.990093 |
| Mean gain, context / probe | 0.440248 / 0.511147 | 0.521645 / 0.520280 |
| Same action: count / contribution | 2125 / 0 | 2238 / 0 |
| Context alone skips | 1768 / −0.04468572 | 1689 / −0.01214180 |
| Probe alone skips | 3 / +0.00022190 | 3 / +0.00094504 |
| Different deletions | 200 / −0.02643562 | 166 / +0.01256172 |
| Context minus probe | −0.07089943 | +0.00136496 |
| P3 aligned minus shifted | +1.23675576 | +0.43263610 |

- **P2 forecast FAIL; accounting PASS.** After equality, classify by which action abstained, otherwise different deletions. Each signed group sum uses all 4096 episodes as denominator; unrounded contributions recover each paired mean. A's rank share is 0.37286077, not over half. Net contributions can cancel (notably B); they are not absolute regret shares or effects of changing the threshold.
- **Controls PASS.** Identical scores gave 4096 agreements and zero in every contribution in each law. A zero maximum abstained and a positive tie took the first coordinate. Changing one archived probe action in memory triggered the runner assertion. Within each σ level I indexed the previous row cyclically, verifying bijection, unchanged σ and no fixed index (A 2048/2048; B 2099/1997). A global roll instead mismatched σ on 2088/2028 rows. Reversing the within-level direction still gave +1.228024/+0.425873. This tests alignment, not superiority to another policy using the same observation. The probe wins on A, not B; read “stronger competitor” accordingly. No inference to expected population gains, neural transfer, or E3.

## Provenance and replay

- **PASS — both windows.** `sh scripts/verify_stamp.sh research/preregistrations/AX16.md research/stamps/AX16` and the same command with `research/stamps/AX16_manifest.sha256 research/stamps/AX16_close` returned eight `Verification: OK` checks against requests and data using `/etc/ssl/cert.pem`. DigiCert and Sectigo both report 2026-12-15 23:27:11 GMT opening and 23:27:48 GMT closing. `shasum -a 256 -c research/stamps/AX16_manifest.sha256` passed all eight entries including both opening replies; JSON stamp matches DigiCert. Protocol unchanged from `6cf0ef9`. These establish signed byte commitments, not when analysis began or that outcomes were unseen. The report itself is not in the manifest.
- **PASS — corrected runner.** `.venv/bin/python -BWerror experiments/ax16.py | cmp - results/AX16/run.json` matched byte for byte. An initial byte check under system Python failed only at B probe MSE (…0211 instead of …0212); four reviewer file-handle warnings were removed by closing reads. Final independent checks and project replay: zero unexpected errors or warnings.
- **PARTIAL — first invocation.** `parse_failure.stdout` is empty. Neither original failing source nor diagnostic is in the closing manifest; history shows only the corrected runner. The reported line and syntax-only nature of the repair cannot be independently verified from empty stdout. This does not change the reconstructed endpoints.
