"""Reviewer's own exhaustive free-bit search (independent of detour.py).
Subcube dynamic programming, vectorised over every second question g at once (numpy).
Point p in {0..2^n-1}, bit i of p = value of variable i. A question = truth table, an int with 2^n bits.
Ordered pairs (f, g): f runs over one representative per NPN class (variable permutations, input negations,
output negation of f), g over ALL functions; this covers every ordered pair up to a symmetry that preserves
A, B, C, E_F, E_G."""
import itertools, sys, time
import numpy as np
INF = 99

def subcubes(n):
    cubes = list(itertools.product((0, 1, 2), repeat=n))       # 2 = free
    cubes.sort(key=lambda s: s.count(2))                        # children (one fewer free) come first
    idx = {s: k for k, s in enumerate(cubes)}
    masks = []; depth = []; kids = []
    for s in cubes:
        m = 0
        for p in range(1 << n):
            if all(s[i] == 2 or ((p >> i) & 1) == s[i] for i in range(n)): m |= 1 << p
        masks.append(m); depth.append(n - s.count(2))
        kids.append([(idx[s[:i] + (0,) + s[i+1:]], idx[s[:i] + (1,) + s[i+1:]]) for i in range(n) if s[i] == 2])
    return cubes, masks, depth, kids, idx[(2,) * n]

class Cube:
    def __init__(self, n, G):
        self.n = n; self.cubes, self.masks, self.depth, self.kids, self.root = subcubes(n)
        self.G = G                                        # numpy array of truth tables (uint64)
        K = len(self.cubes)
        self.cg = np.zeros((K, len(G)), dtype=bool)
        for k, m in enumerate(self.masks):
            gm = G & np.uint64(m); self.cg[k] = (gm == 0) | (gm == np.uint64(m))
        self.Dg = self.dp(self.cg)
    def dp(self, const):
        K, M = const.shape; D = np.zeros((K, M), dtype=np.int16)
        for k in range(K):
            if not self.kids[k]: continue                # a point: constant
            best = None
            for a, b in self.kids[k]:
                v = np.maximum(D[a], D[b]); best = v if best is None else np.minimum(best, v)
            D[k] = np.where(const[k], 0, 1 + best)
        return D
    def scalar(self, f):
        cf = np.array([((f & m) == 0) or ((f & m) == m) for m in self.masks], dtype=bool)
        Df = np.zeros(len(self.masks), dtype=np.int16)
        for k in range(len(self.masks)):
            if self.kids[k] and not cf[k]: Df[k] = 1 + min(max(Df[a], Df[b]) for a, b in self.kids[k])
        return cf, Df
    def pair_stats(self, f):
        cf, Df = self.scalar(f); A = int(Df[self.root])
        joint = self.dp(self.cg & cf[:, None]); C = joint[self.root]
        B = self.Dg[self.root]
        K, M = self.cg.shape
        EF = np.zeros((K, M), dtype=np.int16); EG = np.zeros((K, M), dtype=np.int16)
        for k in range(K):
            dk = self.depth[k]
            # E_F: f settled -> D_g; else if depth >= A: INF
            if cf[k]: EF[k] = self.Dg[k]
            elif dk >= A or not self.kids[k]: EF[k] = INF
            else:
                best = None
                for a, b in self.kids[k]:
                    v = np.maximum(EF[a], EF[b]); best = v if best is None else np.minimum(best, v)
                EF[k] = np.minimum(1 + best, INF)
            # E_G: g settled -> D_f; else if depth >= B: INF
            if self.kids[k]:
                best = None
                for a, b in self.kids[k]:
                    v = np.maximum(EG[a], EG[b]); best = v if best is None else np.minimum(best, v)
                rec = np.minimum(1 + best, INF)
            else: rec = np.full(M, INF, dtype=np.int16)
            EG[k] = np.where(self.cg[k], Df[k], np.where(dk >= B, INF, rec))
        # "untouched" tests: exists a tree for f (cut at first determination) with no leaf where D(g|leaf) = B
        ex = np.zeros((K, M), dtype=bool); exb = np.zeros((K, M), dtype=bool)   # exb: trees of depth <= A only
        for k in range(K):
            if cf[k]: ex[k] = self.Dg[k] < B; exb[k] = self.Dg[k] < B
            elif not self.kids[k]: ex[k] = False; exb[k] = False
            else:
                acc = np.zeros(M, dtype=bool); accb = np.zeros(M, dtype=bool)
                for a, b in self.kids[k]:
                    acc |= ex[a] & ex[b]; accb |= exb[a] & exb[b]
                ex[k] = acc; exb[k] = accb if self.depth[k] < A else False
        return A, B, C, EF[self.root], EG[self.root], ex[self.root], exb[self.root]

def npn_reps(n):
    P = 1 << n; maps = []
    for perm in itertools.permutations(range(n)):
        for neg in range(P):
            mp = []
            for p in range(P):
                q = 0
                for i in range(n):
                    if (p >> i) & 1: q |= 1 << perm[i]
                mp.append(q ^ neg)
            maps.append(mp)
    full = (1 << P) - 1; seen = bytearray(1 << P); reps = []
    for t in range(1 << P):
        if seen[t]: continue
        reps.append(t)
        for mp in maps:
            u = 0
            for p in range(P):
                if (t >> mp[p]) & 1: u |= 1 << p
            seen[u] = 1; seen[full ^ u] = 1
    return reps

def run(n, all_f):
    t0 = time.time(); P = 1 << n; NF = 1 << P
    G = np.arange(NF, dtype=np.uint64); cube = Cube(n, G)
    fs = list(range(NF)) if all_f else npn_reps(n)
    full = NF - 1
    stats = {}; viol_lin = viol_30a = 0; examples = []; pairs = 0; untouched_bad = 0; untouched_best_bad = 0; ub_ex = []; ubb_ex = []
    maxP = {}; cntP = {}
    for f in fs:
        if f == 0 or f == full: continue
        A, B, C, EF, EG, ex, exb = cube.pair_stats(f)
        nc = (G != 0) & (G != np.uint64(full))
        PF = (EF - C); PG = (EG - C)
        Bv = B
        for side, Pv, own, other in (("F", PF, np.full(NF, A), Bv), ("G", PG, Bv, np.full(NF, A))):
            lin = np.minimum(own, other) - 1
            b30 = np.where(own < other, own, other - 1)
            m = nc
            viol_lin += int(np.sum(m & (Pv > lin))); viol_30a += int(np.sum(m & (Pv > b30)))
            for val in np.unique(Pv[m]):
                key = (side, int(val)); stats[key] = stats.get(key, 0) + int(np.sum(m & (Pv == val)))
            bad = np.nonzero(m & (Pv > lin))[0]
            for gi in bad[:3]:
                examples.append((side, f, int(gi), A, int(Bv[gi]), int(C[gi]), int(EF[gi]), int(EG[gi])))
            # largest penalty per (own, other)
            pos = m & (Pv > 0)
            if pos.any():
                for o in np.unique(own[pos]):
                    for t in np.unique(other[pos & (own == o)]):
                        sel = pos & (own == o) & (other == t); key = (side, int(o), int(t))
                        maxP[key] = max(maxP.get(key, 0), int(Pv[sel].max())); cntP[key] = cntP.get(key, 0) + int(sel.sum())
        pairs += int(np.sum(nc))
        # literal 'every tree for f has an untouched leaf => no saving' (cut trees, any depth)
        saving = (A + B - C) > 0
        bad1 = nc & (~ex) & saving; untouched_bad += int(np.sum(bad1))
        if len(ub_ex) < 2:
            for gi in np.nonzero(bad1)[0][:2]: ub_ex.append((f, int(gi), A, int(B[gi]), int(C[gi])))
        bad2 = nc & (~exb) & saving; untouched_best_bad += int(np.sum(bad2))
        if len(ubb_ex) < 2:
            for gi in np.nonzero(bad2)[0][:2]: ubb_ex.append((f, int(gi), A, int(B[gi]), int(C[gi])))
    return dict(n=n, f_reps=len(fs), pairs_nonconst=pairs, stats=stats, viol_linear_bound=viol_lin, viol_30a=viol_30a,
                examples_above_linear=examples[:6], maxP=dict(sorted(maxP.items())), cntP=dict(sorted(cntP.items())),
                untouched_everytree_but_saving=untouched_bad, ex=ub_ex, untouched_everybesttree_but_saving=untouched_best_bad, exb=ubb_ex,
                secs=round(time.time() - t0, 1))

def gadget(m):
    """f = a (variable 0), g = a AND phi(x_1..x_m), all phi; returns mismatches to the lemma and sharing claim."""
    n = m + 1; P = 1 << n; NF = 1 << (1 << m)
    phis = np.arange(NF, dtype=np.uint64)
    # build g tables: point p, a = bit0, x = p >> 1
    g = np.zeros(NF, dtype=np.uint64); ph = np.zeros(NF, dtype=np.uint64)
    for p in range(P):
        a = p & 1; x = p >> 1; bit = (phis >> np.uint64(x)) & np.uint64(1)
        if a: g |= bit << np.uint64(p)
        ph |= bit << np.uint64(p)                    # phi as a function of all n variables (ignores a)
    cube = Cube(n, g); cubeph = Cube(n, ph)
    fa = sum(1 << p for p in range(P) if p & 1)
    A, B, C, EF, EG, ex, exb = cube.pair_stats(fa)
    Dphi = cubeph.Dg[cubeph.root]
    nz = phis != 0
    lemma_bad = int(np.sum(nz & (B != 1 + Dphi))) + int(np.sum(~nz & (B != 0)))
    share = A + B - C
    share_bad = int(np.sum(nz & (share != 1))) + int(np.sum(~nz & (share != 0)))
    return dict(m=m, phis=NF, lemma_mismatch=lemma_bad, sharing_mismatch=share_bad, PF_max=int(np.max(EF - C)), PG_max=int(np.max(EG - C)))

if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'n3': print(run(3, True))
    if what == 'n4': print(run(4, False))
    if what == 'gadget':
        for m in (2, 3, 4): print(gadget(m), flush=True)
