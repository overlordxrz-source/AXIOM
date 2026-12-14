"""Structural equivalence: every rendering of one canonical instance parses back to the same structure, checked
two ways (through the private surface map, and by isomorphism without it). Perturbed structures must not match."""
import random

import networkx as nx

from axiom.costs import Ledger
from axiom.representations import csp_text, graph_text
from axiom.universe import csp, graphs
from axiom.verifiers.oracle import brute_force_sat


def graph_nx(n, edges, s, t):
    g = nx.DiGraph()
    used = {s, t} | {u for u, _, _ in edges} | {v for _, v, _ in edges}
    for x in used:
        g.add_node(x, role="s" if x == s else "t" if x == t else "-")
    for u, v, w in edges:
        g.add_edge(u, v, w=w)
    return g


def iso_graph(a, b):
    return nx.is_isomorphic(a, b, node_match=lambda x, y: x["role"] == y["role"],
                            edge_match=lambda x, y: x["w"] == y["w"])


def test_graph_renderings_parse_to_same_structure():
    for seed in range(40):
        rng = random.Random(seed)
        kind = rng.choice(graphs.KINDS)
        ci = graphs.generate(kind, rng.randint(3, 18), seed)
        st = ci.structure
        g0 = graph_nx(st["n"], st["edges"], st["s"], st["t"])
        for enc in graph_text.ENCODINGS:
            r = graph_text.render(ci, enc, seed * 7 + 1)
            sg = graph_text.parse(r.text, enc, Ledger())
            assert sg.kind == kind and sg.k == st.get("k")
            # (1) exact, through the private map
            name_of = r.surface_map["nodes"]
            back = {name: i for i, name in enumerate(name_of)}
            assert sorted((back[sg.names[u]], back[sg.names[v]], w) for u, v, w in sg.edges) == sorted(map(tuple, st["edges"]))
            # (2) isomorphism, no map
            assert iso_graph(g0, graph_nx(len(sg.names), sg.edges, sg.s, sg.t))


def test_graph_perturbation_is_detected():
    hits = 0
    for seed in range(40):
        ci = graphs.generate("shortest_path", 12, seed)
        st = ci.structure
        e2 = [list(e) for e in st["edges"]]
        e2[0][2] = e2[0][2] % 9 + 1  # change one weight
        assert not iso_graph(graph_nx(12, st["edges"], st["s"], st["t"]), graph_nx(12, e2, st["s"], st["t"]))
        hits += 1
    assert hits == 40


def cnf_nx(n, clauses):
    g = nx.Graph()
    for v in range(1, n + 1):
        g.add_node(("L", v), t="lit")
        g.add_node(("L", -v), t="lit")
        g.add_edge(("L", v), ("L", -v), t="comp")
    for j, c in enumerate(clauses):
        g.add_node(("C", j), t="clause")
        for l in c:
            g.add_edge(("C", j), ("L", l), t="in")
    return g


def iso_cnf(a, b):
    return nx.is_isomorphic(a, b, node_match=lambda x, y: x["t"] == y["t"], edge_match=lambda x, y: x["t"] == y["t"])


def parsed_clauses(sc):
    return [[(i + 1) if v else -(i + 1) for i, v in c] for c in sc.clauses]


def test_cnf_renderings_are_equivalent_up_to_renaming_and_polarity():
    for seed in range(40):
        rng = random.Random(seed)
        ci = csp.generate(rng.choice(csp.DISTS), rng.randint(3, 9), seed, alpha=rng.choice([0.8, 1.5]))
        n, cl = ci.structure["n"], ci.structure["clauses"]
        g0 = cnf_nx(n, cl)
        for enc in csp_text.ENCODINGS:
            r = csp_text.render(ci, enc, seed + 100)
            sc = csp_text.parse(r.text, enc, Ledger())
            assert len(sc.names) == n
            assert iso_cnf(g0, cnf_nx(n, parsed_clauses(sc)))


def count_models(n, cl):
    from itertools import product
    return sum(all(any(b[abs(l) - 1] == (l > 0) for l in c) for c in cl) for b in product((0, 1), repeat=n))


def test_cnf_perturbation_changing_model_count_is_not_equivalent():
    checked = 0
    for seed in range(80):
        ci = csp.generate("two_sat", 7, seed, alpha=1.2)
        n, cl = ci.structure["n"], ci.structure["clauses"]
        c2 = [list(c) for c in cl]
        c2[0][0] = -c2[0][0]
        if count_models(n, cl) != count_models(n, c2):
            assert not iso_cnf(cnf_nx(n, cl), cnf_nx(n, c2))
            checked += 1
    assert checked >= 20  # the invariant was actually exercised


def test_surface_vocabulary_is_randomised():
    ci = graphs.generate("shortest_path", 10, 5)
    a = graph_text.render(ci, "roads", 1).surface_map["nodes"]
    b = graph_text.render(ci, "roads", 2).surface_map["nodes"]
    assert set(a) != set(b)
    ci2 = csp.generate("two_sat", 10, 5)
    fa = csp_text.render(ci2, "scheduling", 1).surface_map["flip"]
    fb = csp_text.render(ci2, "scheduling", 2).surface_map["flip"]
    assert fa != fb  # polarity relabelling differs between renderings


def test_deceptive_twins_look_alike_but_parse_differently():
    ci_s = graphs.generate("shortest_path", 10, 9)
    ci_w = graphs.generate("widest_path", 10, 9)
    assert ci_s.structure["edges"] == ci_w.structure["edges"]
    ts = graph_text.render(ci_s, "roads", 4).text
    tw = graph_text.render(ci_w, "roads", 4).text
    shared = set(ts.split()) & set(tw.split())
    assert len(shared) / len(set(ts.split()) | set(tw.split())) > 0.5  # mostly the same tokens
    assert graph_text.parse(ts, "roads", Ledger()).kind != graph_text.parse(tw, "roads", Ledger()).kind
    # and the CSP twin: same look, but not 2-SAT
    m = csp.generate("mixed", 30, 3)
    assert any(len(c) == 3 for c in m.structure["clauses"]) and sum(len(c) == 2 for c in m.structure["clauses"]) > 15
