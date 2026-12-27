"""LOOK2, exact: many things are yes or no, a rule R links certain triples of them (the network).  Somebody picked one of the allowed settings by lot; we may ask for single things until the setting is known.
Cheapest way of asking, on average: with a fixed list (D), a fixed order with stopping (S), free choice after every answer (A).  What foretells which sort of asking is the cheapest: the build of R (which ways of combining settings give an allowed setting again) or its look?
python3 cheapest.py N NETWORKS SEED"""
import sys, itertools as I, collections as K, random; import numpy as np; from three import W, look, T
def costs(n, nets, rules):
    """arrays [net, rule]: number of allowed settings, A, S, D as totals over all settings"""
    B = np.array(list(I.product((0, 1), repeat=n))); tern = np.array(list(I.product((0, 1, 2), repeat=n))); p3 = 3 ** np.arange(n)[::-1]; ok = np.array([[t in set(R) for t in T] for R in rules]); num = np.array([4, 2, 1]); out = np.zeros((4, len(nets), len(rules)))
    fits = np.array([((tern[:, None, :] == 2) | (tern[:, None, :] == B[None])).all(2)])[0].astype(float); free = [np.where(tern[:, i] == 2)[0] for i in range(n)]; lev = (tern == 2).sum(1); sub = np.array(list(I.product((0, 1), repeat=n))); asked = [np.where(((tern < 2) == (s == 1)).all(1))[0] for s in sub]; p2 = 2 ** np.arange(n)[::-1]
    for a, net in enumerate(nets):
        X = np.ones((len(rules), len(B)), bool)
        for t in net: X &= ok[:, B[:, list(t)] @ num]
        c = X @ fits.T; E = np.zeros_like(c)                                    # c: settings left in a state of knowledge
        for l in range(1, n + 1):
            s = np.where(lev == l)[0]; best = np.full((len(rules), len(s)), np.inf)
            for i in range(n):
                m = tern[s, i] == 2; q = s[m]; best[:, m] = np.minimum(best[:, m], E[:, q - 2*p3[i]] + E[:, q - p3[i]])
            E[:, s] = np.where(c[:, s] > 1, c[:, s] + best, 0)
        un = np.stack([np.where(c[:, q] > 1, c[:, q], 0).sum(1) for q in asked], 1); F = np.zeros_like(un)       # settings not yet known after a fixed set
        for j in sorted(range(len(sub)), key=lambda j: -sub[j].sum()):
            g = [F[:, j + p2[i]] for i in range(n) if not sub[j][i]]; F[:, j] = un[:, j] + (np.min(g, 0) if g else 0)
        size = sub.sum(1); D = np.min(np.where(un == 0, size, 99), 1); N = X.sum(1); out[:, a] = N, E[:, -1], F[:, 0], D*N
    return out
def networks(n, k, r):
    o = []
    for _ in range(k): m = r.randint(2, n); o.append([tuple(r.sample(range(n), 3)) for _ in range(m)])
    return o
def sort(N, A, S, D): return np.where(N < 2, 0, np.where(D <= A + 1e-9, 1, np.where(S <= A + 1e-9, 2, 3)))       # nothing to ask; a fixed list is as good as anything; an order with stopping is; only free choice
if __name__ == "__main__":
    n, k, seed = map(int, sys.argv[1:4]); r = random.Random(seed); rules = [R for R in W if 2 <= len(R) <= 7]; nets = networks(n, k, r); N, A, S, D = costs(n, nets, rules); L = sort(N, A, S, D); use = N >= 3
    print("things", n, "networks", k, "rules", len(rules), "cases with 3 or more settings", int(use.sum()), "| sorts: list", (L[use] == 1).mean().round(3), "order", (L[use] == 2).mean().round(3), "free choice", (L[use] == 3).mean().round(3), "| free choice saves on average", (1 - (A/S)[use & (L == 3)]).mean().round(3))
    b = [tuple(sorted(W[R])) for R in rules]; lo = [look(R) for R in rules]
    for w in sorted(set(b)): m = np.array([x == w for x in b]); u = use[:, m]; q = L[:, m][u]; print(f"   build {str(w):58s} rules {m.sum():3d} cases {u.sum():6d} list {np.mean(q == 1):.2f} order {np.mean(q == 2):.2f} free {np.mean(q == 3):.2f}")
    half = np.arange(k) < k//2
    def score(key):                                       # the most frequent sort of a group, learned on half of the networks, tried on the others
        g = K.defaultdict(K.Counter); allc = K.Counter()
        for i, j in zip(*np.where(use & half[:, None])): g[key(i, j)][L[i, j]] += 1; allc[L[i, j]] += 1
        t = list(zip(*np.where(use & ~half[:, None]))); return np.mean([(g[key(i, j)].most_common(1)[0][0] if g[key(i, j)] else allc.most_common(1)[0][0]) == L[i, j] for i, j in t]), len(g)
    for name, key in dict(nothing=lambda i, j: 0, build=lambda i, j: b[j], look=lambda i, j: lo[j], settings=lambda i, j: int(N[i, j]), look_and_settings=lambda i, j: (lo[j], int(N[i, j])), build_and_settings=lambda i, j: (b[j], int(N[i, j])), build_and_look=lambda i, j: (b[j], lo[j]), all_three=lambda i, j: (b[j], lo[j], int(N[i, j])), rule_itself=lambda i, j: j).items(): s, g = score(key); print(f"   foretold by {name:20s} right {s:.3f} ({g} groups)")
