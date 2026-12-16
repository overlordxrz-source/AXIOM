"""Independent recount of AX22 saved bytes (stdlib only for scoring). No training. Post-hoc rows are labelled."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys
import numpy as np, torch
if not __debug__:
    raise RuntimeError('need assertions')
x = json.loads(Path(sys.argv[1]).read_text())
assert sha256(Path('experiments/ax22.py').read_bytes()).hexdigest() == x['source']
assert sha256(Path('research/stamps/AX22/digicert.tsr').read_bytes()).hexdigest() == x['digicert_tsr_sha256']
edges = list(combinations(range(5), 2)); ops = ['10234', '01432', '12340', '40123']
graphs = [tuple(map(int, format(n, '010b'))) for n in range(1024) if n.bit_count() not in (4, 6)]
rows = [(g, op) for g in graphs for op in ops]
def act(g, op):
    out = [0]*10
    for (u, v), b in zip(edges, g):
        out[edges.index(tuple(sorted((int(op[u]), int(op[v])))))] = b
    return tuple(out)
truth = [act(*r) for r in rows]
idx = {r: i for i, r in enumerate(rows)}
mate = [idx[tuple(1-b for b in g), op] for g, op in rows]
wt = [sum(g) for g, _ in rows]
old21 = json.loads(Path('results/AX21/run.json').read_text())
hits = {}
for s, info in x['seeds'].items():
    sched = np.frombuffer(bytes.fromhex(info['schedule']), dtype=np.int16).reshape(1200, 32)-48
    g = torch.Generator().manual_seed(int(s)+22000)
    ev = [i for i, w in enumerate(wt) if w % 2 == 0]; od = [i for i, w in enumerate(wt) if w % 2]
    want = np.concatenate([np.array(p)[torch.randint(len(p), (1200, 16), generator=g).numpy()] for p in (ev, od)], 1)
    assert (want == sched).all()
    res = {}
    for arm in 'ABC':
        raw = bytes.fromhex(info[arm]['predictions'])
        pred = [tuple(raw[i:i+10]) for i in range(0, 24160, 10)]
        if arm == 'C':
            pred = [tuple(1-b for b in p) if max(p) <= 1 and sum(p) % 2 else p for p in pred]
        err = [tuple(int(a != b) for a, b in zip(p, t)) for p, t in zip(pred, truth)]
        good = [not any(e) for e in err]
        even, odd = sum(good[i] for i in ev), sum(good[i] for i in od)
        assert (even, odd) == (info[arm]['strata']['even']['correct'], info[arm]['strata']['odd']['correct'])
        cells = defaultdict(list)
        for i, j in enumerate(mate):
            if (wt[i], i) < (wt[j], j) and not good[i] and not good[j] and max(pred[i]+pred[j]) <= 1:
                cells[rows[i][1], wt[i]].append((err[i], err[j]))
        n = sum(map(len, cells.values())); obs = sum(a == b for c in cells.values() for a, b in c)
        exp = sum(Fraction(sum(a == b for a, _ in c for _, b in c), len(c)) for c in cells.values())
        d = info[arm]['pairs']['double_errors']
        assert (n, obs) == (d['eligible'], d['observed']) and abs(float(exp)-d['expected']) < 1e-9
        res[arm] = dict(even=even/368, odd=odd/2048, bal=(even/368+odd/2048)/2, n=n, ex=100*float(obs-exp)/n if n else None)
        full = [sum(err[i] == (1,)*10 for i in p) for p in (ev, od)]
        bits = [sum(sum(err[i]) for i in p)/(10*len(p)) for p in (ev, od)]
        print(s, arm, f'even {even}/368 odd {odd}/2048 balanced {100*res[arm]["bal"]:.2f}% overall {100*sum(good)/2416:.2f}%',
              '| post-hoc: fully inverted answers even/odd', full, 'bit error even/odd', [round(b, 3) for b in bits],
              'excess', res[arm]['ex'])
    r = old21[s]['B']
    h = dict(P1=res['B']['even']-r['0']['exact'] >= .2, P2=res['B']['bal']-r['balanced'] >= .1,
             P3=res['C']['bal']-res['B']['bal'] >= .1, P4=res['B']['n'] >= 50 and res['B']['ex'] >= 10)
    assert h == info['hits']; hits[s] = h
    print(s, 'B vs AX21 pp: even', round(100*(res['B']['even']-r['0']['exact']), 2), 'balanced', round(100*(res['B']['bal']-r['balanced']), 2), h)
assert {k: all(h[k] for h in hits.values()) for k in h} == x['hits']
# Post-hoc reference, same code on AX20 (natural frequency) B predictions.
for s, info in json.loads(Path('results/AX20/attempt2/run.json').read_text())['seeds'].items():
    raw = bytes.fromhex(info['B']['predictions']); pred = [tuple(raw[i:i+10]) for i in range(0, 24160, 10)]
    err = [tuple(int(a != b) for a, b in zip(p, t)) for p, t in zip(pred, truth)]
    print('AX20', s, 'B post-hoc bit error even/odd', [round(sum(sum(err[i]) for i in p)/(10*len(p)), 3) for p in (ev, od)],
          'fully inverted', [sum(err[i] == (1,)*10 for i in p) for p in (ev, od)])
