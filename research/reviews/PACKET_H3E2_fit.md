# Review packet · H3E2_fit

Claim under attack: in this one training pair only, balancing improved bits
and hurt graphs; neither cleared 70% on both domains. No transfer claim.
Base f15d7f3 plus the new files. Use the repository root, same CPU/PyTorch
2.15.0, no writes to existing evidence. Replay only in fresh scratch:

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
d=$(mktemp -d "$TMPDIR/hrlr-fit.XXXXXX") || exit 1
.venv/bin/python -B -m unittest experiments.test_h3e2_fit
.venv/bin/python -B -m experiments.h3e2_fit "$d/run.json"
.venv/bin/python -B - "$d/run.json" <<'PY'
import json,sys
from pathlib import Path
from hashlib import sha256
a,b=[json.loads(Path(p).read_text()) for p in ['results/H3E2_fit/run.json',sys.argv[1]]]
for r in [a,b]:
    r.pop('elapsed')
    for k in ['pooled','balanced']:
        q=r[k]; q.pop('cpu'); v=bytes.fromhex(q['items'])
        assert len(v)==308
        assert [sum(n.bit_count() for n in s) for s in (v[:6],v[6:])]==q['correct']
        print(k,q['correct'])
assert a==b
for k,p in [('registration','research/preregistrations/H3E2_fit.md'),('source','experiments/h3e2_fit.py')]:
    assert a[k]==sha256(Path(p).read_bytes()).hexdigest()
PY
```

| Dependency | File | Replay above | Expected |
|---|---|---|---|
| Rule and provenance | research/preregistrations/H3E2_fit.md | hash check | agrees with log; not a trusted timestamp |
| Samplers, controls, gate | experiments/test_h3e2_fit.py | unittest | 3 OK |
| Fit | experiments/h3e2_fit.py | module | exit 0, 1200×32 each |
| Counts | results/H3E2_fit/run.json | compare | [8,1937], [47,102] twice; hits all true |

Premises: inherited OPS semantics, e1 RNG consumption, CPU determinism and
AX6 configuration. Inspect independently; do not just accept script flags.

1. Trace training filter, shuffle/coin advancement and audit against ops.py;
   no held-out labels, targets or evaluation. Check bits-first ordering.
2. Verify common initialization, TP disabled, optimizer clocks and actual
   batch indices, not just totals. Confirm 760 vs 19200 bit draws.
3. Attack exact scoring with padding and a wrong nonpadding token; check
   oracle controls and packed mask boundaries independently.
4. Recompute both point contrasts and joint gate from fractions; try a
   missing update and a 15/17 batch. Do not substitute macro fit.
5. Check ceilings on interpretation: one seed, unequal label/exposure
   budgets, no causal mechanism or generalization inferred.

Return PASS/FAIL/PARTIAL/NOT RUN per row and attack with evidence and an
overall verdict. Report divergences; never replace evidence or tune.
