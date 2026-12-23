"""Count 0 (exploratory, 23 December 2026): what is left of the four-state machines after loops, and which small automata prove it. No learner."""
import sys, os, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); t0 = time.time(); say = lambda *a: print(*a, flush=True)
m, b, st = N.list_machines(4, 400, 5); say('listed', st)
r, c = N.loops(m, 1000); say('loops within 1,000 steps:', dict(collections.Counter(r.tolist())), 'cost', int(c.sum()), f'{time.time() - t0:.0f}s')
h = r == 0; H, hb = m[h], b[h]; say('left over', len(H), 'in', len(set(hb.tolist())), 'branches of', st['branches'])
D = [N.automata(k) for k in (1, 2, 3, 4)]; ok, mv = [], []
for side in (0, 1):
    for d in D: o, v = N.check(H, d, side); ok.append(o); mv.append(v)
    say('side', side, f'{time.time() - t0:.0f}s')
nk = [len(d) for d in D]; O = np.concatenate(ok, 1).astype(bool); V = np.concatenate(mv, 1); size = np.concatenate([np.full(x, k) for _ in (0, 1) for k, x in zip((1, 2, 3, 4), nk)]); side = np.repeat([0, 1], sum(nk))
np.savez_compressed(f'{OUT}/count0.npz', m=H, branch=hb, ok=np.packbits(O, 1), nd=O.shape[1], moves=V.astype(np.int32), size=size, side=side)
for k in (1, 2, 3, 4): say(f'proved by some automaton with at most {k} classes: {int(O[:, size <= k].any(1).sum())}')
for k in (1, 2, 3, 4, 5, 6):
    s = np.zeros(len(H), bool)
    for sd in (0, 1): s |= N.check(H, N.suffix(k)[None], sd)[0][:, 0].astype(bool)
    say(f'proved by the last-{k}-symbols automaton on either side: {int(s.sum())}')
A = O[O.any(1)]; cov, left = [], np.ones(len(A), bool)
for _ in range(25): j = A[left].sum(0).argmax(); left &= ~A[:, j]; cov.append((int(size[j]), int(side[j]), int((~left).sum())))
say('greedy cover (classes, side, machines covered so far):', cov); w = A.sum(0); top = np.argsort(-w)[:10]; say('ten most widely valid cover', int(A[:, top].any(1).sum()), 'of', len(A)); say(f'{time.time() - t0:.0f}s')
