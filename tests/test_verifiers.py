"""Verifier controls: correct answers (including ties) pass, deliberately broken answers fail."""
from axiom.representations import csp_text, graph_text
from axiom.universe.core import CanonicalInstance
from axiom.verifiers.oracle import verify

# 0->1 (1), 1->3 (1), 0->2 (1), 2->3 (5), 0->3 (2): shortest ties 0-1-3 and 0-3 (cost 2); widest opt 2 via 0-3
EDGES = [[0, 1, 1], [1, 3, 1], [0, 2, 1], [2, 3, 5], [0, 3, 2]]


def rend(kind, enc="roads", k=None):
    st = {"n": 4, "edges": EDGES, "s": 0, "t": 3}
    if k is not None:
        st["k"] = k
    r = graph_text.render(CanonicalInstance("graph", kind, st, 0), enc, 11)
    return r, r.surface_map["nodes"]


def test_shortest_ties_accepted_and_errors_rejected():
    r, N = rend("shortest_path")
    assert verify(r, {"path": [N[0], N[1], N[3]]}).correct
    assert verify(r, {"path": [N[0], N[3]]}).correct            # equally optimal alternative
    assert not verify(r, {"path": [N[0], N[2], N[3]]}).correct  # valid but suboptimal
    assert not verify(r, {"path": [N[0], N[2], N[1], N[3]]}).correct  # uses a non-edge
    assert not verify(r, {"path": None}).correct                # false "unreachable"
    assert not verify(r, {"path": [N[1], N[3]]}).correct        # wrong start


def test_widest_rejects_shortest_answer_when_different():
    r, N = rend("widest_path")
    assert verify(r, {"path": [N[0], N[3]]}).correct
    assert not verify(r, {"path": [N[0], N[1], N[3]]}).correct  # optimal for sum, not for bottleneck


def test_hop_reach():
    r, N = rend("hop_reach", k=1)
    assert verify(r, {"reachable": True, "path": [N[0], N[3]]}).correct
    assert not verify(r, {"reachable": False, "path": None}).correct
    assert not verify(r, {"reachable": True, "path": [N[0], N[1], N[3]]}).correct  # witness too long
    r2, N2 = rend("hop_reach", k=0)
    assert verify(r2, {"reachable": False, "path": None}).correct


def _csp(clauses, n, enc="scheduling"):
    r = csp_text.render(CanonicalInstance("csp", "sat", {"n": n, "clauses": clauses}, 0), enc, 3)
    return r


def _surface(r, v, truth):
    sm = r.surface_map
    if sm["options"] is None:
        return truth
    oi = (0 if truth else 1) ^ (1 if sm["flip"][v] else 0)
    return sm["options"][v][oi]


def test_sat_assignment_checks():
    cl = [[1, 2], [-1, 2], [-2, 3]]  # forces x2, x3
    for enc in csp_text.ENCODINGS:
        r = _csp(cl, 3, enc)
        names = r.surface_map["names"]
        good = {names[0]: _surface(r, 0, True), names[1]: _surface(r, 1, True), names[2]: _surface(r, 2, True)}
        assert verify(r, {"sat": True, "assignment": good}).correct
        bad = dict(good)
        bad[names[2]] = _surface(r, 2, False)
        assert not verify(r, {"sat": True, "assignment": bad}).correct
        assert not verify(r, {"sat": False}).correct  # false UNSAT claim, caught exhaustively


def test_unsat_certificate_checked_against_canonical_clauses():
    # (x1∨x2)(x1∨¬x2)(¬x1∨x2)(¬x1∨¬x2): unsat
    cl = [[1, 2], [1, -2], [-1, 2], [-1, -2]]
    r = _csp(cl, 2)
    names = r.surface_map["names"]
    L = lambda v, t: (names[v], _surface(r, v, t))  # noqa: E731
    # x1 -> x2 (from ¬x1∨x2) -> ¬x1 (from ¬x1∨¬x2);  ¬x1 -> x2 (x1∨x2) -> x1 (x1∨¬x2)
    cert = {"forward": [L(0, True), L(1, True), L(0, False)], "backward": [L(0, False), L(1, True), L(0, True)]}
    v = verify(r, {"sat": False, "certificate": cert})
    assert v.correct and "certificate" in v.reason
    # a forged certificate on a satisfiable formula must be rejected
    r2 = _csp([[1, 2], [-1, 2]], 2)
    n2 = r2.surface_map["names"]
    forged = {"forward": [(n2[0], _surface(r2, 0, True)), (n2[0], _surface(r2, 0, False))],
              "backward": [(n2[0], _surface(r2, 0, False)), (n2[0], _surface(r2, 0, True))]}
    assert not verify(r2, {"sat": False, "certificate": forged}).correct


def test_networkx_two_sat_oracle_matches_brute_force():
    import random

    from axiom.universe import csp
    from axiom.verifiers.oracle import _two_sat_nx, brute_force_sat
    unsat = 0
    for seed in range(300):
        ci = csp.generate("two_sat", random.Random(seed).randint(2, 12), seed, alpha=1.5)
        n, cl = ci.structure["n"], ci.structure["clauses"]
        assert _two_sat_nx(n, cl) == brute_force_sat(n, cl)
        unsat += not brute_force_sat(n, cl)
    assert unsat > 30
