"""Proven lower limit of the unchanged bill, whatever the chooser knows. Give away ALL true laws between terms of at most two operations, and their cost.
What is still missing to 95% must come from three-operation terms worked out to the end. A law about such a term reaches only its letter-replacements (27 maps), so the number of merges
is at most the number of still mergeable classes those images touch. Price: only the outermost operation (m*m, with z m**3). Cheapest mix = fractional knapsack."""
from common import *
MAPS = np.stack([merged(v) for v in product(range(3), repeat=3)])
M3 = MAIN[SIZE[MAIN] == 3]
def one(s):
    w = Mended(s); S = bill_m(w, S3); w.reset(); two = np.flatnonzero(SIZE <= 2); first = {}; E = []
    for t in two:
        u = first.setdefault(int(w.true[t]), int(t))
        if u != t: E.append((u, int(t)))
    c = w.cls
    while True:                                            # add only laws not yet following
        add = [p for p in E if c[p[0]] != c[p[1]]]
        if not add: break
        c = close(c, np.concatenate([instances(*p) for p in add[:40]], 1))
    w.cls = c; k2 = w.known(); need = .95*w.goal - (T - len(np.unique(c)))
    if need <= 0: return S, 0, k2, 3*w.M
    small = np.zeros(T, bool); small[c[two]] = True        # classes that hold a short term
    roots = np.unique(c); cnt = np.bincount(w.true[roots]); able = np.zeros(T, bool); able[roots] = cnt[w.true[roots]] > 1; able &= ~small
    im = np.sort(c[MAPS[:, M3]], 0); u = (able[im] & np.r_[np.ones((1, len(M3)), bool), im[1:] != im[:-1]]).sum(0)
    cost = np.where(HASZ[M3], w.N, w.M)*1.; o = np.argsort(-u/cost); cu = np.cumsum(u[o]); cc = np.cumsum(cost[o]); i = int(np.searchsorted(cu, need)); assert i < len(o), (s, cu[-1], need)
    before = cu[i-1] if i else 0; low = (cc[i-1] if i else 0) + (need-before)/u[o[i]]*cost[o[i]]
    return S, low, k2, 3*w.M
if __name__ == '__main__':
    with Pool(3) as P: B = np.array(P.map(one, range(120), 2), float)
    s = B.sum(0); print(f'120 practice worlds: lower limit {s[1]/s[0]:.4f} of S; reading {s[3]/s[0]:.4f}; worlds where short laws alone could reach 95%: {(B[:,1]==0).sum()}; short laws alone know on average {B[:,2].mean():.3f}, least {B[:,2].min():.3f}'); np.save('low.npy', B)
