"""Stand-alone check of the 119,040-link derivation. Needs only numpy. python links_exact.py LIVES SEED
KEYS: a domain shows two names u=(u0,u1), each uniform on 0..30, never repeated within a life (each coordinate separately). The key is (A0*u0+B0, A1*u1+B1) mod 31. An object is 12 fair bits. A question (key, position) is answered yes only if the key is right and that bit is 1. A proposal of 12 bits costs one question. 12 domains.
Policy: always ask the key with most remaining weight at its next position; a no halves that key's weight.
cost(w, k): expected questions in one domain when k is the right key, averaged exactly over the object and over ties."""
import sys, numpy as np
P, B, D = 31, 12, 12; K = P * P
def cost(w, k):
    e = 0.; lw = np.log2(np.maximum(w, 1e-300)); lv = lw[:, None] - np.arange(B)
    for r in range(B):                                     # r = place of the first 1; the all-zero object (1 in 4096) is counted with r = 11
        pr = 2. ** -(r + 1) if r < B - 1 else 2. ** -(B - 1); x = lw[k] - r; above = (lv > x + 1e-9).sum(); tie = (abs(lv - x) <= 1e-9).sum() - 1
        e += pr * (1 + above + tie / 2 + (B - r - 1 + .5 if r < B - 1 else 1))
    return e
if __name__ == '__main__':
    n, s0 = int(sys.argv[1]), int(sys.argv[2]); C, S = (x.ravel() for x in np.meshgrid(np.arange(1, P), np.arange(P), indexing='ij')); uni = np.full(K, 1 / K)
    print('fresh domain, exact', round(cost(uni, 0), 2)); a0, b0 = C, S                                       # the 930 lines
    for s in (1, 8, 64, 465):
        T = []; V = []; eq = 0
        for z in range(s0, s0 + n):
            g = np.random.default_rng([z, s]); a, b = g.integers(1, P, (s, 2)), g.integers(0, P, (s, 2)); U = np.stack([g.permutation(P)[:D] for _ in (0, 1)], 1)
            r, o, j = (x.ravel() for x in np.meshgrid(np.arange(s), (0, 1), np.arange(930), indexing='ij'))        # link = old rule r, matching o, re-coding u -> C[j]*u+S[j] used for BOTH halves
            A = np.stack([a[r, i] * C[j] % P for i in (0, 1)]); BB = np.stack([(a[r, i] * S[j] + b[r, i]) % P for i in (0, 1)])   # every link is itself a pair of lines
            t = g.integers(len(r)); alive = np.ones(len(r), bool); free = .5; h = [np.ones(930, bool), np.ones(930, bool)]; bill = np.zeros((2, D)); sv = []
            for d in range(D):
                x = np.where(o == 0, U[d, 0], U[d, 1]), np.where(o == 0, U[d, 1], U[d, 0]); k = (A[0] * x[0] + BB[0]) % P * P + (A[1] * x[1] + BB[1]) % P; key = k[t]
                w = free * uni + np.bincount(k[alive], minlength=K) * .5 / len(r); bill[0, d] = cost(w / w.sum(), key); alive &= k == key; free /= K; sv.append(alive.sum())
                q = [np.bincount(((a0 * x[i][t] + b0) % P)[h[i]], minlength=P).astype(float) for i in (0, 1)]; w = np.outer(q[0], q[1]).ravel(); bill[1, d] = cost(w / w.sum(), key)      # told only: each half is some line
                for i in (0, 1): h[i] &= (a0 * x[i][t] + b0) % P == (key // P if i == 0 else key % P)
            T.append(bill); V.append(sv[:3])
        T = np.array(T); m = T.mean(0); e = 1.96 * T.sum(2).std(0, ddof=1) / n ** .5
        print(f'{s} old rules, {1860 * s} links: total {m[0].sum():.0f} +-{e[0]:.0f}; by domain', *(f'{v:.0f}' for v in m[0]), '| links left after domains 1, 2, 3:', *(f'{v:.2f}' for v in np.mean(V, 0)), f'| told only "it is a line": {m[1].sum():.0f}; by domain', *(f'{v:.0f}' for v in m[1][:4]), flush=True)
