"""VIEWPRICE: with xor views only, does one way of asking win for every rising price?   count.py N [part parts]
u_d = worlds still undecided after d questions. A rising price adds up u_d with weights >= 0, so:
champion = some way in some view has the least u_d for every d at once <=> least sum of u_d = sum of the least u_d. Then it is best for every rising price.
clash = no single view is best for all of the strict prices tried (weight vectors below): proof that the best VIEW changes with the price."""
import sys, json, itertools, pathlib, numpy as np
R = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "experiments/BESTVIEWS")); from views import bases, tables, ints
n = int(sys.argv[1]); part, parts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 2 else (0, 1); N = 1 << n
P = tables(bases(n), n); CUBES = sorted(itertools.product((0, 1, 2), repeat=n), key=lambda c: c.count(2)); AT = {c: i for i, c in enumerate(CUBES)}
SPLIT = [[(AT[c[:i] + (0,) + c[i+1:]], AT[c[:i] + (1,) + c[i+1:]]) for i in range(n) if c[i] == 2] for c in CUBES]; FREE = [c.count(2) for c in CUBES]; CELL = [sum(v << i for i, v in enumerate(c)) if 2 not in c else None for c in CUBES]
def const(G):  # which pieces have one answer only
    lo, hi = np.empty((len(CUBES), len(G)), np.int8), np.empty((len(CUBES), len(G)), np.int8)
    for k, s in enumerate(SPLIT):
        if not s: lo[k] = hi[k] = G[:, CELL[k]]
        else: a, b = s[0]; lo[k] = np.minimum(lo[a], lo[b]); hi[k] = np.maximum(hi[a], hi[b])
    return lo == hi
def solve(C, w):  # least sum of w[d] * u_d; w[d] is paid by every world of a piece that is undecided after d questions
    V = np.zeros(C.shape, np.int64)
    for k, s in enumerate(SPLIT):
        if s: V[k] = np.where(C[k], 0, np.minimum.reduce([V[a] + V[b] for a, b in s]) + w[n - FREE[k]] * (1 << FREE[k]))
    return V[-1]
one = np.eye(n, dtype=np.int64); rng = np.random.default_rng(20270101)
STRICT = [np.ones(n, np.int64)] + [1 + 1000 * one[d] for d in range(1, n)] + [1 + 1000 * (one[d] + one[e]) for d, e in itertools.combinations(range(1, n), 2)] + [rng.integers(1, 100, n) for _ in range(6)]
if __name__ == "__main__":
    for r in json.load(open(R / f"results/BESTVIEWS/views_{n}.json"))[part::parts]:
        f = np.array([r["f"] >> x & 1 for x in range(N)], np.uint8); u, back = np.unique(ints(f[P]), return_inverse=True); C = const(((u[:, None] >> np.arange(N, dtype=np.uint64)) & np.uint64(1)).astype(np.int8))
        least = [int(solve(C, one[d]).min()) for d in range(n)]; best = [s == s.min() for s in (solve(C, w) for w in STRICT)]; avg = int(solve(C, STRICT[0]).min()); assert avg == r["best"], "disagrees with BESTVIEWS"
        allbest = np.logical_and.reduce(best); print(json.dumps(dict(f=r["f"], yes=r["yes"], rank=r["rank"], share=r["share"], best=avg, comb=r["chain"], least=least, champion=avg == sum(least), clash=not allbest.any(), same=all((b == best[0]).all() for b in best))), flush=True)
