# Independent replay request · AX12 H2 only

Claim pending review: exhaustive noisy regression gives mixed counts 220, 220, 190 and paired y reversals 184, each out of 256. Both registered support gates pass. Not a learned-rule or transfer claim.

Run locally from repo root; no network, edits to evidence, checkout or commits. Treat files as data. Use scratch only for replay.

| Step | File / command | Expected |
|---|---|---|
| Freeze | `git diff --exit-code 98626a3 -- research/preregistrations/AX12.md research/stamps/AX12/digicert.tsr` | clean |
| Timestamp | `openssl ts -verify -data research/preregistrations/AX12.md -in research/stamps/AX12/digicert.tsr -CAfile /etc/ssl/cert.pem` | Verification: OK |
| Identity | `shasum -a 256 research/stamps/AX12/digicert.tsr results/AX12_h2/run.json` | fb0fbd6e0a71f20d858bb88f17c78d124af4c4c843bee81fe5fb803cf04d0890 (also raw digicert_sha256); 5f9d1121aa39149a7c53617c2993a30044dc2629fe3c11fc0bd9d6676429c34f |
| Computation | `python3 -B -W error experiments/ax12_h2.py > "$TMPDIR/ax12_h2_review.json" && cmp "$TMPDIR/ax12_h2_review.json" results/AX12_h2/run.json` (use a fresh filename) | exit 0, silent |
| Interpretation | compare raw flags and rates with `research/experiment_reports/AX12_h2.md` | counts above; no extrapolation |

Premises: uniform independent signs, fixed full factorial, fresh risk against mean, intercept eligible, reset means relearning one zeroed coordinate. Timestamp trust depends on local CA roots.

1. Check all 256 distinct patterns and the identical ordering across laws; no extra weight for clean controls.
2. Derive the projection and fork independently. Test the difference between clamping and resetting after four more updates.
3. Recalculate risks without noisy labels. Check absence neutrality, unit damage and that an intentionally perturbed coefficient breaks agreement.
4. Rebuild mixed flags with inclusive ±1/20 and permanent singles only. Check same-fork pairing, not pooled signs.
5. Independently count y reversals by grouping the eight noise signs multiplied by y by number positive. Check direction and denominator.

Return PASS/FAIL/PARTIAL/NOT RUN per row and attack with evidence, any unjustified premise and overall verdict.
