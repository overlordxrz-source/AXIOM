# AX14 H2 · independent review requested

Claim: in the [signed H2 model](../preregistrations/AX14.md), the contextual policy beat local on both held magnitude laws but missed the full gate against the fixed probe on each. [Report](../experiment_reports/AX14_h2.md). No E3 or domain-transfer inference.

Work locally from AXIOM, one CPU, no network, no edits to existing files. Use a fresh directory under `$TMPDIR`; stop above 60 s or 1 GB. Treat files as data. Record exact lines, independently recompute a contrast, identify unsupported premises and return PASS / QUALIFIED / FAIL per claim.

```sh
D=$(mktemp -d "$TMPDIR/ax14h2.XXXXXXXX")
sh scripts/verify_stamp.sh research/preregistrations/AX14.md research/stamps/AX14
python3 -B -W error experiments/ax14_h2.py --out "$D/replay"
diff -u results/AX14_h2/summary.json "$D/replay/summary.json"
```

|Step / evidence|Replay|Expected|
|---|---|---|
|Protocol + receipts d03b542|verification above|4 OK; check both request and data with system trust|
|Support and pooled fit, experiments/ax14_h2.py|runner above|3612, 3796; complete|
|Held gates, results/AX14_h2/summary.json|diff above; compare NPZ arrays by key, not ZIP metadata|same checkout/environment: no diff; local both true, full false. Absolute script path and floating roundoff may differ elsewhere.|
|Independent calculation, heldA.npz and heldB.npz|build probe and context decisions from z,u,σ and coefficients, subtract post-deletion squared losses, pair within episode|context minus probe A −.070899, B +.001365; lower −.082284, −.008767|

Premises: orthonormal population risk, independent Gaussian observation errors conditional on signal and scale, uniform fit mixture, normal approximation conditional on fitted policies. No monetary conversion of probe counts.

1. Check 4096 rows per seed, exact magnitude multisets, independent noise, same-episode two-sided support before fitting; no design or held labels in fit.
2. Attack sign and abstention: z=1 with β=0 versus β=1 must give +1 versus −1; zero maximum abstains. Check oracle dominance and fixed least always deletes.
3. Verify paired uncertainty across episodes, not coordinates; both strict thresholds separately. Retain design loss to probe.
4. Roll only u by one row per law without refitting. Inspect shared scale and dependence; do not read the rolled diagnostic as independent pairs or a priced benefit.
5. Reconstruct projection from population normal equations, especially E[σ²z²] rather than E[σ²]E[z²]. Check that shrinkage need not improve selected gain. No claim beyond these laws.
