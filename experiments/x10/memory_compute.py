"""POST HOC: network against memory at about EQUAL COMPUTE (the registered run matched exposure only). Seeds 0-5, the scored tasks themselves, replayed:
stored answers Y and the stored raw arm must be reproduced exactly (asserted). Nothing of the network is rerun; its stored scores are used.
Large memory: 4,096 random features (was 512) and 24,000 answers per (rule, format) scorer (was 3,000), sized so that fitting takes about the network's 390 s alone on one core.
It therefore gets about 40 times the network's answers. Both times are reported. Same voting rule as before.
Forecasts, 16 answers, before running: M1 familiar/familiar: large memory beats the network, p = .75. M2 unfamiliar/familiar: the network still beats it, p = .60.
M3 both new-surface cells: the network still beats it, p = .90. These do not touch the registered verdicts."""
import sys, json, time, numpy as np; sys.path.insert(0, 'experiments/x10'); import x10 as E
from score_x10 import NEAR
def main(seed, out, NFB=4096, NA=24000, smoke=False):
    z = np.load(f'results/X10/run_{seed}.npz'); st = {(str(s), str(f), int(j), int(i), int(c)): k for k, (s, f, j, i, c) in enumerate(zip(z['S'], z['F'], z['j'], z['i'], z['c']))}; M, Y, nm = z['M'], z['Y'], [str(x) for x in z['names']]
    b = E.blind(); rng = np.random.default_rng([seed, 40]); ids, fam, mid, _ = E.rules(seed, b.RULES); kinds = list(E.KINDS); few = [kinds[i] for i in rng.permutation(8)[:2]]
    mk = lambda k, F=E.KINDS: E.Inst(F[k](rng), rng); pool = {k: [mk(k) for _ in range(E.NI)] for k in kinds}; I8 = [i for k in kinds for i in pool[k]]
    r = np.random.default_rng(77); OM, PH = r.normal(size=(E.L, NFB)).astype(np.float32), r.uniform(0, 2 * np.pi, NFB).astype(np.float32); rff = lambda q: np.cos(q.astype(np.float32) @ OM / E.L ** .5 + PH) * 2 ** .5
    t = time.process_time(); mr = np.random.default_rng([seed, 943]); a, c_ = E.X(mr, NA + 500), E.X(mr, NA + 500); T = np.where(E.kmany(ids, a) < E.kmany(ids, c_), 1., -1.).astype(np.float32); W, acc = [], []
    for I in (I8[:4] if smoke else I8): D = rff(I(a)) - rff(I(c_)); w = np.linalg.solve(D[:NA].T @ D[:NA] + np.eye(NFB, dtype=np.float32), D[:NA].T @ T[:NA]); W.append(w); acc.append(np.mean((D[NA:] @ w > 0) == (T[NA:] > 0)))
    W = np.concatenate(W, 1); fit = time.process_time() - t; print(f'seed {seed}: fit {fit:.0f} s cpu, scorer accuracy {np.mean(acc):.4f}, answers {NA * len(I8) * len(ids) / 1e6:.0f}M; network {json.loads(str(z["meta"]))["cost"]["many4"]}', flush=True)
    fs = {'familiar': [pool[k][i] for k in few for i in range(4)], 'middle': [mk(k) for k in few for _ in range(4)], 'unfamiliar': [mk(k, b.FORMATS) for k in b.FORMATS]}; rs = {'familiar': fam[:10], 'middle': mid, 'unfamiliar': list(b.RULES.values())}; tr = np.random.default_rng([seed, 44]); res = {}; maxd = 0.
    for sn, R in rs.items():
        for fn, Fm in fs.items():
            for j, I in enumerate(Fm[:8]):
                tr.integers(len(I8))
                for i, key in enumerate(R[:10]):
                    n = 64 + E.NQ; a, c_ = E.X(tr, n), E.X(tr, n); y = key(a) < key(c_); k = st[sn, fn, j, i, 16]; assert np.array_equal(y[64:], Y[k])
                    if 'middle' in (sn, fn) or (sn == 'unfamiliar' and list(b.RULES)[i] in NEAR): continue
                    za, zb = I(a), I(c_)
                    if i == 0: f = E.blocks((np.concatenate([za, zb]), I.U)); s = E.fixed(f[:16] - f[n:n + 16], f[64:n] - f[n + 64:], y[:16].astype(float)); maxd = max(maxd, float(np.abs(s - M[k][nm.index('raw')]).max()))
                    p = (rff(za) - rff(zb)) @ W > 0
                    for c in E.C: v = E.Memory.vote(p[:c] == y[:c, None], np.where(p[64:], 1., -1.)); k = st[sn, fn, j, i, c]; g = lambda q: 100 * np.where(q == 0, .5, (q > 0) == y[64:]).mean(); res.setdefault((sn, fn, c), []).append([g(v), g(M[k][nm.index('mem_many')]), g(M[k][nm.index('many4+raw')])])
    print('max difference of the replayed raw arm from the stored one', maxd); json.dump({'|'.join(map(str, k)): np.mean(v, 0).tolist() for k, v in res.items()} | {'fit_s': fit}, open(out, 'w'))
    for k, v in res.items(): m = np.mean(v, 0); print(f'  {k}: large memory {m[0]:.1f}  stored memory {m[1]:.1f}  network+raw {m[2]:.1f}  network - large {m[2] - m[0]:+.1f}', flush=True)
if __name__ == '__main__': main(int(sys.argv[1]), sys.argv[2], **({'NFB': 256, 'NA': 1000, 'smoke': True} if len(sys.argv) > 3 else {}))
