"""Synthesis from two failures (exploratory count for the owner's I-2; forecasts #37, #38 made before the run). Two descriptions of the same machine each fail; is their plain product (a class = a pair of classes) a proof? Controls: blind partner of equal size, blind pair, the parts at more room. Only machines where BOTH parts fail count. synth.py part of"""
import sys, time, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, rungs as X
p, R = X.p, X.R; EX, L3, L4, SH = (8, 1), (3, 3), (3, 4), (24, 2)
def make(t, rule, k, c): d = np.zeros(2000, np.int32); na = R.ruled(p(t), len(t) // 2, rule, k, 50, 1000, p(d), p(c)); return d[:2 * na].copy()
def blind(K, g):
    while 1:
        d = g.integers(0, K, 2 * K).astype(np.int32); d[0] = 0; s, st = {0}, [0]
        while st:
            a = st.pop()
            for b in d[2 * a:2 * a + 2].tolist():
                if b not in s: s.add(b); st.append(b)
        if len(s) == K: return d
def prod(a, b):
    num, rep, d = {(0, 0): 0}, [(0, 0)], []
    for x, y in rep:
        for s in (0, 1): z = (int(a[2 * x + s]), int(b[2 * y + s])); (num.setdefault(z, len(rep)) == len(rep)) and rep.append(z); d.append(num[z])
    return np.array(d, np.int32)
ok = lambda t, d: len(d) > 0 and R.check32(p(t), len(t) // 2, p(d), len(d) // 2, 3 * 10 ** 7) == 1
if __name__ == '__main__':
    part, of = int(sys.argv[1]), int(sys.argv[2]); L = np.load('scratch/never/left7.npz'); m, k, _ = N.sample(5, 3000, 7, 600000); late = m[k > 25][:120]; sets = [('hard', L['m'][L['need'] == 99]), ('stops', late)]
    for nm, M in sets:
        for i in range(part, len(M), of):
            g = np.random.default_rng(1000 + i); o = np.zeros(12, int); sz = np.zeros(4, int); T = (np.ascontiguousarray(M[i], np.int8), np.ascontiguousarray(N.mirror(M[i]), np.int8)); c = np.zeros(1, np.int64)
            for t in T:
                e, l3, l4, sh = (make(t, *r, c) for r in (EX, L3, L4, SH)); o[0] |= ok(t, e); o[1] |= ok(t, l3); o[2] |= ok(t, l4); o[3] |= ok(t, sh); q = prod(e, l3) if len(e) else e; o[4] |= ok(t, q); sz += [len(e) // 2, len(q) // 2, 0, 0]; q4 = prod(e, l4) if len(e) else e; o[5] |= ok(t, q4); B = [blind(8, g) for _ in range(3)]
                for j in range(3): o[6 + j] |= ok(t, prod(e, B[j])) if len(e) else 0; o[9 + j] |= ok(t, prod(l3, B[j]))
            print('S', nm, i, *o, *sz[:2])
