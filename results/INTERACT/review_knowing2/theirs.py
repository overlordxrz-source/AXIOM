import sys, io, contextlib, random, itertools
sys.path.insert(0, "/Users/overlord/Projects/AXIOM/experiments/interact"); sys.dont_write_bytecode = True
import onemap as o
for seed in map(int, sys.argv[1:]):
    r = random.Random(seed); g = {}
    for _ in range(400):
        N, rows = o.world(4, r); f, R = o.tables(rows, 4, N); k = tuple(f.get((A, 0)) for A in range(1, 16) if o.n1(A) <= 2); g.setdefault(k, set()).add((tuple(sorted(x for x in f.items() if x[0][1])), tuple(sorted(x for x in f.items() if not x[0][1]))))
    print("seed", seed, "groups", len(g), "differ at all", sum(len(s) > 1 for s in g.values()), "differ once something is known", sum(len({a for a, b in s}) > 1 for s in g.values()))
with contextlib.redirect_stdout(io.StringIO()) as z: import bundles as b
yes = [F for F in b.patterns(4) if b.port_by_axioms(F, 4)]; want = lambda F: [1 if any(s & K == s for s in F) else None for K in range(16)]
print("log replay:", z.getvalue().strip()); print("control's weights on the patterns WITH a map (4 facts), right table:", sum(b.table(F, 4, True) == want(F) for F in yes), "of", len(yes))
