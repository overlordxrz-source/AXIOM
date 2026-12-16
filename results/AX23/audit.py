"""Independent recount of AX23 saved held predictions and endpoint digests. No training."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys
import numpy as np, torch
if not __debug__:
    raise RuntimeError('need assertions')
x = json.loads(Path(sys.argv[1]).read_text())
assert sha256(Path('experiments/ax23.py').read_bytes()).hexdigest() == x['source']
assert sha256(Path('research/stamps/AX23/digicert.tsr').read_bytes()).hexdigest() == x['digicert_tsr_sha256']
assert sha256(Path('results/AX23/endpoints.pt').read_bytes()).hexdigest() == x['endpoints']
edges = list(combinations(range(8), 2))
def twins(v):
    nb = [set() for _ in range(8)]
    for (i, j), b in zip(edges, v):
        if b: nb[i].add(j); nb[j].add(i)
    return any(nb[i]-{j} == nb[j]-{i} for i, j in edges)
rng = np.random.default_rng(2300); want = {(t, p): 256 if t else 2048 for t in (0, 1) for p in (0, 1)}
got = {k: [] for k in want}; seen = set(); tried = held_rate = 0
while any(len(got[k]) < want[k] for k in want):
    for v in rng.integers(0, 2, (4096, 28), dtype=np.int8).tolist():
        v = tuple(v); k = (int(twins(v)), sum(v) % 2); tried += 1; held_rate += k[0]
        if v in seen or len(got[k]) == want[k]: continue
        seen.add(v); seen.add(tuple(1-b for b in v)); got[k].append(v)
held = [w for p in (0, 1) for v in got[1, p] for w in (v, tuple(1-b for b in v))]
train = [w for p in (0, 1) for v in got[0, p] for w in (v, tuple(1-b for b in v))]
for name, rows in (('held', held), ('train', train)):
    assert sha256(np.array(rows, dtype=np.int8).tobytes()).hexdigest() == x['data'][name]
assert not set(held) & set(train)
def act(v, p):
    on = {frozenset((p[i], p[j])) for (i, j), b in zip(edges, v) if b}
    return tuple(int(frozenset(e) in on) for e in edges)
truth = [act(v, p) for p in ([1,2,3,4,5,6,7,0], [1,0,2,3,4,5,6,7]) for v in held]
states = torch.load('results/AX23/endpoints.pt', weights_only=True)
assert set(states) == set(x['runs']) and len(states) == 12
E = {}
for key, r in x['runs'].items():
    raw = bytes.fromhex(r['predictions']); assert sha256(raw).hexdigest() == r['predictions_sha256'] and len(raw) == 8192
    pred = [tuple(map(int, ''.join(f'{b:08b}' for b in raw[i:i+4])[:28])) for i in range(0, 8192, 4)]
    good = [a == b for a, b in zip(pred, truth)]
    bits = sum(a == b for p, t in zip(pred, truth) for a, b in zip(p, t))/(2048*28)
    both = sum(good[i] and good[i+1] for i in range(0, 2048, 2))/1024
    comp = sum(all(a != b for a, b in zip(pred[i], pred[i+1])) for i in range(0, 2048, 2))
    assert sum(good)/2048 == r['held']['exact'] and abs(bits-r['held']['bits']) < 1e-12 and both == r['held']['both_correct_pairs']
    E[key] = sum(good)/2048
    print(f"{key:15s} held exact {sum(good)}/2048 bits {bits:.4f} both-correct {both:.4f} complementary pairs (post-hoc) {comp}/1024 "
          f"probe {r['probe']['trained']:.3f} untrained {r['probe']['untrained']:.3f} shuffled {r['probe']['shuffled']:.3f} "
          f"train exact {r['unregistered_training_fit']['exact']:.4f} last loss {r['loss_every_100'][-1]}")
S = ('2302', '2303')
P = {k: x['runs'][k]['probe'] for k in E}
h = dict(P1=any(all(E[f'{s}/native/{a}'] >= .7 for s in S) for a in 'HT'),
         P2=all(E[f'{s}/wiring/H'] >= .7 and P[f'{s}/wiring/H']['trained'] >= .95 for s in S),
         P3=all(E[f'{s}/dense/H'] >= .7 for s in S),
         P4=all(E[f'{s}/dense/H']-E[f'{s}/dense/T'] >= .05 for s in S),
         P5=all(E[f'{s}/native/{a}']-E[f'{s}/dense/{a}'] >= .2 for s in S for a in 'HT'))
assert h == x['hits']
print(h, 'twin rate in uniform draws', held_rate/tried)
for v in ('native', 'wiring', 'dense'):
    print(v, 'H-T exact pp', [round(100*(E[f'{s}/{v}/H']-E[f'{s}/{v}/T']), 2) for s in S])
print('CPU H/T', *[round(sum(r['cpu'] for k, r in x['runs'].items() if k[-1] == a), 1) for a in 'HT'])
