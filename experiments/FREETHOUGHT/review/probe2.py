"""Cheap telling that is neither free thought nor a trait: WHICH assignments a term is tried on. Same rule S, same price per step, same drawers; nothing true is looked at.
A: assignments in the order of the test (control, must equal bill_m). B: pairs with z are compared first where all three letters differ (whole families).
C: as B, and where the laws already found say that both terms agree whenever two letters are equal (S's own 'sign'), only assignments with three different letters are checked: the rest follows by putting terms in.
E (added after B and C turned out dearer): order of the test for all pairs, except pairs with z that the laws already found make equal whenever two letters are equal:
those are checked only where all three letters differ.
probe2.py first last"""
from common import *
def run(w, mode, q=.95):
    w.reset(); w.rep = set(); N, M = w.N, w.M; X = w.V[:3]; paid = np.zeros((T, N), bool); paid[:3] = True; w.nbill = 0
    fam = np.sort(X, 0); k = (fam[0]*10+fam[1])*10+fam[2]; nd = (fam[1:] != fam[:-1]).sum(0)
    if mode == 'A': B = np.arange(N); up = w.up
    else:
        first = {}; [first.setdefault(int(x), i) for i, x in enumerate(k)]; B = np.lexsort((np.array([first[int(x)] for x in k]), -nd)); kb = k[B]; ends = np.r_[np.flatnonzero(kb[1:] != kb[:-1])+1, N]; up = np.r_[0, ends[np.searchsorted(ends, np.arange(1, N+1))]]
    D = int((nd == 2).sum()); upA = w.up
    def compute(t, mask):
        new = mask & ~paid[t]
        if t < 3 or not new.any(): return
        compute(L[t], new); compute(R[t], new); w.bill += int(new.sum()); paid[t] |= new; w.depth[t] = paid[t].sum()
    def mask(a, b): z = np.zeros(N, bool); z[:upA[a]] = True; z[B[:up[b]]] = True; return z
    VB = w.V[:, B]; reps = []; w.seen = set(); log = []; z5 = np.random.default_rng([5, w.seed])
    for t in S3(w, z5):
        if w.known() >= q: break
        w.bill += 1; b0 = w.bill
        if w.cls[t] in w.seen: continue
        two = not HASZ[t]; forms = list(dict.fromkeys(int(NAMES[j, t]) for j in ([0, 2] if two else range(6)))); laws = []; na = nb = 0; rp = np.array(reps, int); da = np.zeros(len(rp), int); db = da.copy()
        for f in forms:
            pool = np.r_[rp, t] if f != t else rp
            if not len(pool): continue
            nz0 = ~HASZ[pool] & (not HASZ[f]); agree = (w.cls[FORMS[:, pool]] == w.cls[FORMS[:, f]][:, None]).all(0) & ~nz0; nz = ~agree; top = np.where(nz0, M, N); x = w.V[pool] != w.V[f]; xb = VB[pool] != VB[f]
            bad = (x & (np.arange(N)[None] < top[:, None])).any(1); a = np.where(nz, np.where(bad, x.argmax(1)+1, top), 0)
            lim = np.full(len(pool), D)
            hit = xb.argmax(1)+1; any_ = xb.any(1) & (hit <= lim); b = np.where(nz, 0, np.where(any_, hit, lim)); same = np.where(nz, ~bad, ~any_)
            na, nb = max(na, a.max()), max(nb, b.max()); laws += [(int(p), f) for p in pool[same]]
            np.maximum(da, a[:len(rp)], out=da); np.maximum(db, b[:len(rp)], out=db)
        compute(t, mask(na, nb))
        for i in range(len(rp)): 
            if da[i] or db[i]: compute(rp[i], mask(da[i], db[i]))
        met = any(a in w.rep for a, _ in laws); hit = False
        for a, b in laws:
            assert w.true[a] == w.true[b]
            if w.cls[a] != w.cls[b]: w.learn(a, b); hit = True
        if not met: reps.append(t); w.rep.add(int(t))
        w.seen = set(w.cls[reps].tolist()) if hit else w.seen | {int(w.cls[t])}
        log.append((t, w.bill-b0))
    assert w.known() >= q-1e-9; g = {x for l in w.laws for x in l}; g |= {int(NAMES[j, t]) for t in g for j in range(6)}
    return w.bill, sum(c for t, c in log if t not in g)
def one(s): w = Mended(s); S = bill_m(w, S3); return [S] + [x for m in 'E' for x in run(w, m)]
if __name__ == '__main__':
    a, b = map(int, sys.argv[1:]); assert 0 <= a < b <= 120
    with Pool(3) as P: B = np.array(P.map(one, range(a, b), 1), float)
    np.save(f'probe2_{a}_{b}.npy', B); s = B.sum(0); print(f'worlds {a}-{b-1}: of S: E {s[1]/s[0]:.3f} (useless part {s[2]/s[0]:.3f})')
