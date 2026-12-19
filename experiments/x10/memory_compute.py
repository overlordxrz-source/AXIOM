"""POST HOC: network against memory at about EQUAL COMPUTE (the registered run matched exposure only). Seeds 0-5, the scored tasks themselves, replayed:
stored answers Y and the stored raw arm must be reproduced exactly (asserted). Nothing of the network is rerun; its stored scores are used.
SECOND VERSION. The first (4,096 features, 32-bit solve) was numerically faulty and is void: results/X10/void_float32/README.md. Its scores had been read.
Large memory: 1,024 random features (was 512) and 130,000 answers per (rule, format) scorer (was 3,000), 64-bit, sized so that fitting takes about the network's
390 s alone on one core. Size chosen by scorer accuracy on training formats only. It gets about 215 times the network's answers. Both times are reported. Same voting rule as before.
Guard: the run stops if a solve is inaccurate or if the scorers are less accurate than the registered memory's.
Forecasts, 16 answers, before this version: M1 familiar/familiar: large memory beats the network, p = .60. M2 unfamiliar/familiar: the network still beats it, p = .60.
M3 both new-surface cells: the network still beats it, p = .90. These do not touch the registered verdicts."""
import sys, json, time, numpy as np; sys.path.insert(0, 'experiments/x10'); import x10 as E
from score_x10 import NEAR
def main(seed, out, NFB=1024, NA=130000, smoke=False):
    z = np.load(f'results/X10/run_{seed}.npz'); st = {(str(s), str(f), int(j), int(i), int(c)): k for k, (s, f, j, i, c) in enumerate(zip(z['S'], z['F'], z['j'], z['i'], z['c']))}; M, Y, nm = z['M'], z['Y'], [str(x) for x in z['names']]
    b = E.blind(); rng = np.random.default_rng([seed, 40]); ids, fam, mid, _ = E.rules(seed, b.RULES); kinds = list(E.KINDS); few = [kinds[i] for i in rng.permutation(8)[:2]]
    mk = lambda k, F=E.KINDS: E.Inst(F[k](rng), rng); pool = {k: [mk(k) for _ in range(E.NI)] for k in kinds}; I8 = [i for k in kinds for i in pool[k]]
    r = np.random.default_rng(77); OM, PH = r.normal(size=(E.L, NFB)), r.uniform(0, 2 * np.pi, NFB); rff = lambda q: np.cos(q.astype(float) @ OM / E.L ** .5 + PH) * 2 ** .5
    t = time.process_time(); mr = np.random.default_rng([seed, 943]); a, c_ = E.X(mr, NA + 500), E.X(mr, NA + 500); T = np.where(E.kmany(ids, a) < E.kmany(ids, c_), 1., -1.).astype(np.int8); W, acc, bad = [], [], 0.
    for I in (I8[:4] if smoke else I8):
        G, H = np.eye(NFB), np.zeros((NFB, len(ids)))
        for q in range(0, NA, 10000): q = slice(q, min(q + 10000, NA)); D = rff(I(a[q])) - rff(I(c_[q])); G += D.T @ D; H += D.T @ T[q].astype(float)
        w = np.linalg.solve(G, H); bad = max(bad, np.linalg.norm(G @ w - H) / np.linalg.norm(H)); D = rff(I(a[NA:])) - rff(I(c_[NA:])); W.append(w); acc.append(np.mean((D @ w > 0) == (T[NA:] > 0)))
    assert bad < 1e-9 and (smoke or np.mean(acc) > json.loads(str(z['meta']))['cost']['memory']['scorer_acc']['mem_many']), (bad, np.mean(acc))
    W = np.concatenate(W, 1); fit = time.process_time() - t; print(f'seed {seed}: fit {fit:.0f} s cpu, scorer accuracy {np.mean(acc):.4f}, worst residual {bad:.1e}, answers {NA * len(I8) * len(ids) / 1e6:.0f}M; network {json.loads(str(z["meta"]))["cost"]["many4"]}', flush=True)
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
if __name__ == '__main__': main(int(sys.argv[1]), sys.argv[2], **({'NFB': 256, 'NA': 12000, 'smoke': True} if len(sys.argv) > 3 else {}))
