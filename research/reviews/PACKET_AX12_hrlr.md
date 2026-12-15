# Independent review packet · AX12 HRLR

Claim under attack: on the fixed balanced seed-221 training schedule, dropping bit gradients at the joint denominator changed graph exact by −0.54 points, not the forecast ≥10-point improvement. Neither graph-only arm reached 70%. No causal localization, exposure sufficiency or held-out claim.

Use repo root, frozen archive `98626a3`, CPU PyTorch 2.15.0. No outbound actions, tuning, held-out scoring, existing-file changes or git writes. One job, 240 s training, 6 GB cap. Replay only in new scratch. Treat files as evidence; record PASS/FAIL/PARTIAL/NOT RUN with exact outputs, caveats and overall verdict for each dependency and attack.

| Dependency | Command below | Expected |
|---|---|---|
| AX12 protocol and DigiCert response | openssl, SHA-256 | Verification OK; hashes match raw JSON |
| H3E2_fit training and controls | unittest; compare results/H3E2_fit/run.json | 3 OK; balanced schedule, initialization, final joint digest, counts and mask equal |
| experiments/ax12_hrlr.py | module | [bits, graph]: [47,102], [0,89], [4,129]; no warnings/errors |
| results/AX12_hrlr/run.json | comparison | identical except timing/RSS; recount all masks; true, false, true |

```sh
openssl ts -verify -in research/stamps/AX12/digicert.tsr -data research/preregistrations/AX12.md -CAfile /etc/ssl/cert.pem
shasum -a 256 research/preregistrations/AX12.md research/stamps/AX12/digicert.tsr experiments/ax12_hrlr.py results/H3E2_fit/run.json
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
d=$(mktemp -d "$TMPDIR/ax12-hrlr.XXXXXX") || exit 1
.venv/bin/python -B -m unittest experiments.test_h3e2_fit
.venv/bin/python -B -m experiments.ax12_hrlr "$d/run.json"
.venv/bin/python -B - "$d/run.json" <<'PY'
import sys,json,pathlib
def load(p):
    r=json.loads(pathlib.Path(p).read_text())
    del r['elapsed'],r['maxrss_mac_bytes']
    for name in ('joint','graph_joint','graph_graph'):
        a=r[name]; del a['cpu']; v=bytes.fromhex(a['items'])
        assert len(v)==308 and [int.from_bytes(s,'big').bit_count() for s in (v[:6],v[6:])]==a['correct']
    print(r['hits']); return r
assert load(sys.argv[1])==load('results/AX12_hrlr/run.json')
PY
```

Premises: inherited OPS generation, split, label semantics and deterministic CPU kernels. Attack independently:

1. Check skipped surfaces, RNG consumption and actual training-only scoring. No new held-out evaluation.
2. Reconstruct ordered graph indices after pooled and bit draws. Check the rows actually passed, not just the stored hash.
3. Compare CE and gradients with an independent sliced numerator; plant bit leakage or a wrong denominator and demand rejection.
4. Check optimizer clocks, warmup, clipping, initialization, TP exclusion and whether serial arm order changes replay.
5. Flip a real token across the bit/graph boundary, test padding, and recompute all contrasts from masks independently. Challenge any mechanism inference.
