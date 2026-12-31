"""PROPOSE2: what the leak-free learner does differently from the simple rule S (practice worlds 0-23)."""
from noleak import *
def shows(s):
    w = Mended(s); net = load2(); out = []
    for f in (RM['queue, success x deepest parts'], policy3(net, 1., None, 5000.)):
        log = []; bill_m(w, f, note=lambda t, g, c: log.append((t, g, c))); A = np.array(log, float); t = A[:, 0].astype(int); tot = A[:, 2].sum(); hit = A[:, 1] > 0
        row = [len(t), hit.mean(), A[hit, 2].sum(), A[~hit, 2].sum(), len(set(BARE[t])) ]
        for n in (1, 2, 3):
            for z in (0, 1): m = (SIZE[t] == n) & (HASZ[t] == z); row += [m.sum(), A[m, 2].sum()]
        first3 = np.flatnonzero(SIZE[t] == 3); row += [first3[0] if len(first3) else len(t), (np.diff(SIZE[t]) < 0).sum()]; out.append(row)
    return out, [show(int(x[0])) + ('*' if x[1] > 0 else '') for x in log[:45]]
if __name__ == '__main__':
    with Pool(3) as P: Z = P.map(shows, range(24), 1)
    M = np.array([z[0] for z in Z], float).mean(0); n = ['terms sorted', 'share that hit', 'bill hits', 'bill misses', 'operation patterns touched'] + [f'{k} size {a} {"with" if z else "no"} z' for a in (1, 2, 3) for z in (0, 1) for k in ('count', 'bill')] + ['terms before the first of size 3', 'steps back to a shorter term']
    for i, k in enumerate(n): print(f'{k:<36} S {M[0, i]:10.2f}   learner {M[1, i]:10.2f}')
    for z in Z[:4]: print('learner order:', ' '.join(z[1]))
