"""Mapping validity: commuting squares for the CNF -> implication-graph map, semantic validity of routes against
ground truth, and negative controls (sham mappings must produce detectable errors)."""
import random

from axiom.baselines.routes import ROUTES, NotApplicable
from axiom.costs import Ledger
from axiom.representations import csp_text, graph_text
from axiom.solvers.sat import implication_graph, lit_code
from axiom.universe import csp, graphs
from axiom.universe.core import make_blind
from axiom.verifiers.oracle import verify


def codes(cl):
    return [[lit_code(abs(l) - 1, l > 0) for l in c] for c in cl]


def edge_multiset(adj):
    return sorted((u, v) for u in range(len(adj)) for v in adj[u])


def test_phi_commutes_with_adding_a_clause():
    """φ(F ∧ c) == g(φ(F), c) where g adds the two implication edges of c."""
    for seed in range(100):
        rng = random.Random(seed)
        n = rng.randint(2, 10)
        F = codes(csp.generate("two_sat", n, seed).structure["clauses"])
        c = codes([csp.random_clause(rng, n, 2)])[0]
        lhs = edge_multiset(implication_graph(n, F + [c], Ledger()))
        g = implication_graph(n, F, Ledger())
        g[c[0] ^ 1].append(c[1])
        g[c[1] ^ 1].append(c[0])
        assert lhs == edge_multiset(g)


def test_phi_commutes_with_renaming_and_polarity_flip():
    """φ(π·F) == π·φ(F) for a variable permutation with polarity flips π (acting on literal codes)."""
    for seed in range(100):
        rng = random.Random(seed)
        n = rng.randint(2, 10)
        F = codes(csp.generate("two_sat", n, seed).structure["clauses"])
        perm = list(range(n))
        rng.shuffle(perm)
        flip = [rng.random() < 0.5 for _ in range(n)]
        pi = lambda l: 2 * perm[l >> 1] + ((l & 1) ^ flip[l >> 1])  # noqa: E731
        lhs = edge_multiset(implication_graph(n, [[pi(l) for l in c] for c in F], Ledger()))
        rhs = sorted((pi(u), pi(v)) for u, v in edge_multiset(implication_graph(n, F, Ledger())))
        assert lhs == rhs


def _run(rn, r):
    return ROUTES[rn](make_blind(r).text, Ledger())


def test_valid_routes_are_always_correct_and_sham_routes_are_caught():
    valid_answers = sham_errors = sham_total = refusals = 0
    for seed in range(250):
        rng = random.Random(seed)
        ci = csp.generate(rng.choice(["two_sat", "mixed"]), rng.randint(4, 12), seed, alpha=rng.choice([1.0, 1.4]))
        r = csp_text.render(ci, rng.choice(csp_text.ENCODINGS), seed)
        for rn in ("csp.direct", "csp.2sat_scc"):
            try:
                a = _run(rn, r)
            except NotApplicable:
                assert ci.params["dist"] == "mixed"  # the validity check refuses exactly the non-2-SAT inputs
                refusals += 1
                continue
            assert verify(r, a).correct, (seed, rn)
            valid_answers += 1
        a = _run("csp.2sat_sham", r)
        sham_total += 1
        sham_errors += not verify(r, a).correct
    assert valid_answers > 300 and refusals > 50
    assert sham_errors > 0, "negative control failed: the sham mapping never produced a detectable error"


def test_sum_for_bottleneck_sham_is_caught_on_deceptive_twin():
    errors = 0
    for seed in range(100):
        ci = graphs.generate("widest_path", 15, seed)
        r = graph_text.render(ci, "roads", seed)
        assert verify(r, _run("graph.direct", r)).correct
        errors += not verify(r, _run("graph.sum_for_bottleneck", r)).correct
    assert errors > 0


def test_hops_sat_route_agrees_with_direct():
    for seed in range(60):
        ci = graphs.generate("hop_reach", random.Random(seed).randint(3, 16), seed, out_deg=1.5)
        r = graph_text.render(ci, "routing", seed)
        a1, a2 = _run("graph.direct", r), _run("graph.hops_sat", r)
        assert verify(r, a1).correct and verify(r, a2).correct
        assert a1["reachable"] == a2["reachable"]
