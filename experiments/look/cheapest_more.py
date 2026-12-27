"""LOOK2, looked at after the reading (decides nothing): 1 is the count of open settings better only because it makes more groups?  2 what could ANY property of the rule alone reach?  3 the build of the single case (which combining operations keep its own set of allowed settings) instead of the build of its rule.
python3 cheapest_more.py N NETWORKS SEED     (same networks as cheapest.py)"""
import sys, random, itertools as I, collections as K, numpy as np; from three import W, look, T, OPS; from cheapest import costs, networks, sort
n, k, seed = map(int, sys.argv[1:4]); r = random.Random(seed); rules = [R for R in W if 2 <= len(R) <= 7]; nets = networks(n, k, r); N, A, S, D = costs(n, nets, rules); L = sort(N, A, S, D); use = N >= 3; half = np.arange(k) < k//2; full = 2**n - 1
memo = {}
def own(s):
    """s: frozenset of settings as numbers; the operations that keep it"""
    if s not in memo:
        a = np.array(sorted(s)); m = np.zeros(2**n, bool); m[a] = True; x, y = a[:, None], a[None]; o = []
        if m[x & y].all(): o.append("smaller")
        if m[x | y].all(): o.append("larger")
        for name, f in (("majority", lambda x, y, z: (x & y) | (x & z) | (y & z)), ("sum of three", lambda x, y, z: x ^ y ^ z)):
            if all(m[f(x, y, z)].all() for z in a): o.append(name)
        memo[s] = tuple(o)
    return memo[s]
B = np.array(list(I.product((0, 1), repeat=n))); num = np.array([4, 2, 1]); ok = np.array([[t in set(R) for t in T] for R in rules]); C = {}
for a, net in enumerate(nets):
    X = np.ones((len(rules), len(B)), bool)
    for t in net: X &= ok[:, B[:, list(t)] @ num]
    for j in np.where(use[a])[0]: C[a, j] = own(frozenset(np.where(X[j])[0].tolist()))
b = [tuple(sorted(W[R])) for R in rules]; lo = [look(R) for R in rules]; tr = list(zip(*np.where(use & half[:, None]))); te = list(zip(*np.where(use & ~half[:, None]))); cut = np.quantile([N[i] for i in tr], np.linspace(0, 1, 11)[1:-1]); few = lambda i: int(np.searchsorted(cut, N[i], side="right"))
def score(key):
    g = K.defaultdict(K.Counter); allc = K.Counter(L[i] for i in tr); [g[key(i)].update([L[i]]) for i in tr]; return np.mean([(g[key(i)] or allc).most_common(1)[0][0] == L[i] for i in te]), len(g)
best = np.mean([K.Counter(L[i] for i in te if i[1] == j).most_common(1)[0][1] if any(i[1] == j for i in te) else 0 for j in ()]) if 0 else sum(K.Counter(int(L[i]) for i in v).most_common(1)[0][1] for v in (lambda d: [d[i[1]].append(i) for i in te] and d)(K.defaultdict(list)).values())/len(te)
print("things", n, "networks", k, "| cases learned from", len(tr), "tried on", len(te), "| the best that any property of the rule alone can reach on the tried half (told afterwards)", round(best, 3))
for q, key in {"build of the rule": lambda i: b[i[1]], "build of the case itself": lambda i: C[i], "number of settings, as it is": lambda i: int(N[i]), "number of settings, in 10 equal groups": few, "how many conditions the network has": lambda i: len(nets[i[0]]), "build of the case and settings in 10 groups": lambda i: (C[i], few(i)), "build of the rule and settings in 10 groups": lambda i: (b[i[1]], few(i)), "look and number of settings": lambda i: (lo[i[1]], int(N[i])), "the same and build of the case": lambda i: (lo[i[1]], int(N[i]), C[i])}.items(): s, g = score(key); print(f"   foretold by {q:46s} right {s:.3f} ({g} groups)")
G = K.defaultdict(K.Counter); [G[C[i]].update([int(L[i])]) for i in tr + te]
for w, c in sorted(G.items(), key=lambda x: -sum(x[1].values())): z = sum(c.values()); print(f"      own set kept by {str(w):56s} cases {z:6d} list {c[1]/z:.2f} order {c[2]/z:.2f} free {c[3]/z:.2f}")
