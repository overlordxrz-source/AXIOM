"""Own recomputation of the reading cost, through the bill's own compute(); plus size of the useless part and timing."""
from common import *; import time
def one(s):
    w = Mended(s); m = round(w.N**(1/3)); t0 = time.time(); log = []; S = bill_m(w, S3, note=lambda t,g,c: log.append((t,g,c))); dt = time.time()-t0
    rep0 = w.M == m*m
    good = {x for l in w.laws for x in l}; good |= {int(NAMES[j,t]) for t in good for j in range(6)}
    useless = sum(c for t,g,c in log if t not in good); tried = len(log); nl = len(w.laws); nu = sum(t not in good for t,g,c in log); three = sum(c for t,g,c in log if t not in good and HASZ[t])
    w.reset(); tabs = [t for t in range(3, 12+20) if SIZE[t]==1 and L[t]==0 and R[t]==1]; assert len(tabs)==3
    for t in tabs: w.bill += 1; w.compute(t, int(w.up[w.M]))
    read = w.bill
    # all of world from read tables alone; head work in steps: one evaluation per MAIN term and assignment; and one per distinct class only
    A = []; X = w.V[:3]
    for t in tabs:
        a = np.full((m,m), -1, int); a[X[0,:w.M], X[1,:w.M]] = w.V[t,:w.M]; assert (a >= 0).all(); A.append(a)
    V = np.zeros_like(w.V); V[:3] = X
    for t in range(3, T): V[t] = A[OP[t]][V[L[t]], V[R[t]]]
    head = sum(m**3 if HASZ[t] else m*m for t in MAIN if t > 2)
    return S, read, read-3, (V == w.V).all(), rep0, tried, nu, useless, three, nl, head, dt
if __name__ == '__main__':
    with Pool(3) as P: B = np.array(P.map(one, range(120), 2), float)
    s = B.sum(0); S = s[0]
    print('S', S, 'read with looks', s[1], s[1]/S, 'without', s[2], s[2]/S, 'rebuilt', s[3], 'pairs once', s[4]); print('read/S per world: median, max', np.median(B[:,1]/B[:,0]), (B[:,1]/B[:,0]).max())
    print('terms tried', s[5], 'useless', s[6], 'useless share of bill', s[7]/S, 'of it with z', s[8]/S, 'laws', s[9]); print('head work, every MAIN term once on all assignments, of S', s[10]/S, 'MAIN', len(MAIN)); print('seconds per S run', B[:,11].mean(), B[:,11].max())
