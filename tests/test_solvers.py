"""Solvers against independent oracles (brute force / Bellman-Ford / layered reachability)."""
import random

from axiom.costs import Ledger
from axiom.solvers import graph as gs
from axiom.solvers.sat import dpll, lit_code, two_sat_scc
from axiom.transformations import hops_to_sat
from axiom.universe import csp, graphs
from axiom.verifiers.oracle import _bellman_ford, _widest_value, _within_k, brute_force_sat


def to_codes(clauses):
    return [[lit_code(abs(l) - 1, l > 0) for l in c] for c in clauses]


def model_ok(clauses, model):
    return all(any(model[abs(l) - 1] == (l > 0) for l in c) for c in clauses)


def test_dpll_matches_brute_force():
    n_sat = n_unsat = 0
    for seed in range(400):
        rng = random.Random(seed)
        n = rng.randint(1, 11)
        dist = rng.choice(csp.DISTS)
        ci = csp.generate(dist, max(n, 3), seed, alpha=rng.choice([0.5, 1.0, 2.0, 4.5]))
        n, cl = ci.structure["n"], ci.structure["clauses"]
        sat, model = dpll(n, to_codes(cl), Ledger())
        assert sat == brute_force_sat(n, cl)
        if sat:
            assert model_ok(cl, model)
            n_sat += 1
        else:
            n_unsat += 1
    assert n_sat > 50 and n_unsat > 50  # both outcomes actually exercised


def test_two_sat_matches_brute_force_with_certificates():
    n_unsat = 0
    for seed in range(400):
        rng = random.Random(seed)
        ci = csp.generate("two_sat", rng.randint(2, 12), seed, alpha=rng.choice([0.6, 1.0, 1.6, 2.5]))
        n, cl = ci.structure["n"], ci.structure["clauses"]
        sat, model, cert = two_sat_scc(n, to_codes(cl), Ledger())
        assert sat == brute_force_sat(n, cl)
        if sat:
            assert model_ok(cl, model)
        else:
            n_unsat += 1
            var, fw, bw = cert
            assert fw[0] == 2 * var and fw[-1] == 2 * var + 1 and bw[0] == fw[-1] and bw[-1] == fw[0]
    assert n_unsat > 30


def test_graph_solvers_match_independent_oracles():
    for seed in range(150):
        rng = random.Random(seed)
        n = rng.randint(2, 40)
        ci = graphs.generate("hop_reach", n, seed, out_deg=rng.choice([0.8, 1.5, 3.0]))
        st = ci.structure
        adj = gs.adjacency(n, st["edges"], Ledger())
        wm = {(u, v): w for u, v, w in st["edges"]}
        p = gs.dijkstra(n, adj, st["s"], st["t"], Ledger())
        opt = _bellman_ford(n, st["edges"], st["s"])[st["t"]]
        assert (p is None) == (opt == float("inf"))
        if p:
            assert sum(wm[e] for e in zip(p, p[1:])) == opt
        p = gs.widest(n, adj, st["s"], st["t"], Ledger())
        wopt = _widest_value(n, st["edges"], st["s"], st["t"])
        assert (p is None) == (wopt is None)
        if p:
            assert min(wm[e] for e in zip(p, p[1:])) == wopt
        p = gs.bfs_hops(n, adj, st["s"], st["t"], st["k"], Ledger())
        assert (p is not None) == _within_k(n, st["edges"], st["s"], st["t"], st["k"])


def test_hops_to_sat_is_a_valid_route():
    """Commuting square for the harmful route: SAT(encode(G,k)) == reachable_within_k(G), and decode gives a walk."""
    yes = no = 0
    for seed in range(120):
        rng = random.Random(seed)
        n = rng.randint(2, 14)
        ci = graphs.generate("hop_reach", n, seed, out_deg=rng.choice([0.8, 1.5, 2.5]))
        st = ci.structure
        adj_in = [[] for _ in range(n)]
        for u, v, _ in st["edges"]:
            adj_in[v].append(u)
        nv, cl = hops_to_sat.encode(n, adj_in, st["s"], st["t"], st["k"], Ledger())
        sat, model = dpll(nv, cl, Ledger())
        truth = _within_k(n, st["edges"], st["s"], st["t"], st["k"])
        assert sat == truth
        if sat:
            yes += 1
            walk = hops_to_sat.decode(n, adj_in, st["s"], st["t"], st["k"], model, Ledger())
            es = {(u, v) for u, v, _ in st["edges"]}
            assert walk[0] == st["s"] and walk[-1] == st["t"] and len(walk) - 1 <= st["k"]
            assert all(e in es for e in zip(walk, walk[1:]))
        else:
            no += 1
    assert yes > 20 and no > 20
