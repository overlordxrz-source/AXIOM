import random, sys, statistics, json
sys.path.insert(0, ".")
from axiom.universe.csp import xor_clauses, _connected
from axiom.baselines.external import run_cms

def ladder(V):  # circular ladder (prism) graph, cubic, treewidth <= 4
    L = V // 2
    E = [(i, (i + 1) % L) for i in range(L)] + [(L + i, L + (i + 1) % L) for i in range(L)] + [(i, L + i) for i in range(L)]
    return [tuple(sorted(e)) for e in E]

def rewire(edges, V, rho, rng):  # degree-preserving double-edge swaps, rho * |E| successful swaps
    E = list(edges); S = set(E); target = int(round(rho * len(E))); done = 0; tries = 0
    while done < target and tries < 100000:
        tries += 1
        i, j = rng.sample(range(len(E)), 2); (a, b), (c, d) = E[i], E[j]
        if rng.random() < 0.5: c, d = d, c
        n1, n2 = tuple(sorted((a, c))), tuple(sorted((b, d)))
        if a == c or b == d or n1 in S or n2 in S: continue
        E2 = E[:]; E2[i], E2[j] = n1, n2
        if not _connected(V, E2): continue
        S -= {E[i], E[j]}; S |= {n1, n2}; E = E2; done += 1
    return E

def tseitin(V, edges, rng, split_g=0, mode='split'):
    charge = [rng.randint(0, 1) for _ in range(V)]
    if sum(charge) % 2 == 0: charge[0] ^= 1
    inc = {v: [] for v in range(V)}
    for j, (a, b) in enumerate(edges): inc[a].append(j + 1); inc[b].append(j + 1)
    n = len(edges); clauses = []
    split = set(rng.sample(range(V), split_g))
    for v in range(V):
        grp = xor_clauses(inc[v], charge[v])
        if v in split:
            k = rng.randrange(len(grp)); c = grp[k]
            if mode == 'split':
                n += 1; a = n
                grp = grp[:k] + grp[k+1:] + [[c[0], c[1], a], [-a, c[2]]]
            else:
                grp = grp[:k] + grp[k+1:] + [c[:2]]
        clauses += grp
    rng.shuffle(clauses)
    return n, clauses

for V in (60,):
    for rho in (0.15, 1.0):
        for g in (0, 4, 8, 15):
            cf = {"X2": [], "X1": []}
            for s in range(5):
                rng = random.Random(1000 * s + 7)
                E = rewire(ladder(V), V, rho, rng)
                n, cl = tseitin(V, E, rng, g, 'shorten')
                for c in cf:
                    r = run_cms(n, [[2*(abs(l)-1) + (l < 0) for l in cc] for cc in cl], c, maxtime=60)
                    assert r["status"] == "UNSAT", r
                    cf[c].append(r["conflicts"])
            print('shorten', V, rho, g, {c: (statistics.median(x), max(x)) for c, x in cf.items()}, flush=True)
