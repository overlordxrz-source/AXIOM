"""What is a hint that can be WRONG worth?  Family of PARTNER_UNSURE.  Exact best policy by working backwards over all sets of readings (adaptive choice included).
Worlds: both offsets shared, only a, only b, none, with given chances AFTER the hint; a wrong answer (one of the two or both) costs L readings.  Numbers are spread so widely that a reading which breaks no equation says nothing.
python3 hint.py            r = 2, all 4,096 sets"""
import itertools as I, numpy as np, os, sys, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "astra_27dec")); from partner import world
NAMES = ["both", "only a", "only b", "none"]; W = [world(2, 1, 1), world(2, 1, 0), world(2, 0, 1), world(2, 0, 0)]; n = 12; rng = np.random.default_rng(1)
def solve(Q, X, v):
    """rank, do these readings fit this world, answers this world gives (nan if not fixed)"""
    if not len(Q): return 0, True, (np.nan, np.nan)
    U, s, Vt = np.linalg.svd(Q, full_matrices=False); k = int((s > 1e-9).sum()); P = Vt[:k]; z = P.T @ ((U[:, :k].T @ v)/s[:k]); fit = np.abs(Q @ z - v).max() < 1e-6; return k, fit, tuple(float(x @ z) if np.abs(x - P.T @ (P @ x)).max() < 1e-7 else np.nan for x in X)
a = time.time(); truth = [rng.normal(size=Q.shape[1]) for Q, X in W]; read = [Q @ t for (Q, X), t in zip(W, truth)]; real = [tuple(float(x @ t) for x in X) for (Q, X), t in zip(W, truth)]
info = np.zeros((1 << n, 4), int); right = np.zeros((1 << n, 4, 4), bool)       # info: worlds still possible if the true one is t; right[t][w]: answering as if w were true is right in t
for M in range(1 << n):
    J = [i for i in range(n) if M >> i & 1]; rk = [solve(W[t][0][J], W[t][1], read[t][J])[0] for t in range(4)]
    for t in range(4):
        for w in range(4):
            k, fit, ans = solve(W[w][0][J], W[w][1], read[t][J])
            if fit and k == rk[t]: info[M, t] |= 1 << w; right[M, t, w] = all(abs(x - y) < 1e-6 for x, y in zip(ans, real[t]))
size = np.array([bin(M).count("1") for M in range(1 << n)]); order = np.argsort(-size, kind="stable")
def best(p, L):
    """V[M][t] = cost to come, shared by all worlds still possible with t, as (expected cost) summed with chances p over that block"""
    V = {}; pol = {}
    for M in order:
        for B in set(info[M]):
            ws = [t for t in range(4) if B >> t & 1 and info[M, t] == B]; m = sum(p[t] for t in ws); o = min((L*sum(p[t] for t in ws if not right[M, t, w]), 100 + w) for w in ws); o = min(o, (L*m, 104))
            for i in range(n):
                if not M >> i & 1: N = M | 1 << i; o = min(o, (m + sum(V[N, b] for b in {info[N, t] for t in ws}), i))
            V[M, B] = o[0]; pol[M, B] = o[1]
    return V[0, 15], pol
def bill(p, pol):
    """number of readings and share of errors of the best policy in each world"""
    out = []
    for t in range(4):
        M = 0
        while True:
            c = pol[M, info[M, t]]
            if c >= 100: out.append((int(size[M]), "right" if c < 104 and right[M, t, c - 100] else "WRONG")); break
            M |= 1 << c
    return out
if __name__ == "__main__":
    r = 2; print("r = 2 | sets", 1 << n, "| preparation", round(time.time() - a), "s")
    print("strangers only: formula = smallest of trust 2r+2 + eL, make sure 3r+2 + er; trust is best exactly if e(L - r) < r"); bad = 0
    for L in (11, 15, 20, 50, 200):
        for e in (.005, .01, .03, .05, .1, .15, .2, .3, .5, .8): v, pol = best((1 - e, 0, 0, e), L); f = min(2*r + 2 + e*L, 3*r + 2 + e*r); bad += abs(v - f) > 1e-6; print(f"   L {L:3d} e {e:5.3f} best {v:8.4f} formula {f:8.4f}", bill((1 - e, 0, 0, e), pol)) if L in (11, 50) else None
    print("strangers only: cases that differ from the formula", bad, "of 50")
    print("with half partners: chances (both, only a, only b, none)")
    for L in (20, 50, 200):
        for p in ((.97, .01, .01, .01), (.9, .05, .05, 0), (.9, .1, 0, 0), (.8, .1, 0, .1), (.7, .1, .1, .1), (.4, .2, .2, .2)): v, pol = best(p, L); print(f"   L {L:3d}", p, f"best {v:8.4f}", bill(p, pol))
    print(round(time.time() - a), "s")
