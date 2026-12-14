"""Routes: complete pipelines from blind text to a surface answer, with every stage charged to a Ledger.

A route raises ``NotApplicable`` when its precondition check fails (the check itself is charged to "recognise").
Every route ends with a *self-check* (stage "verify") that uses only the parsed surface problem, never canonical
data. Self-checks differ in strength and this is recorded:
  * SAT claims: assignment checked clause by clause (complete).
  * UNSAT claims from the SCC route: implication-cycle certificate checked edge by edge (complete).
  * UNSAT claims from DPLL: no certificate; self-check is empty (asymmetry noted in E001 report).
  * Path answers: path validity and endpoints (optimality is NOT self-checked; it would need a second solve).

Routes:
  csp.direct     parse → literal codes → DPLL
  csp.2sat_scc   parse → [recognise: all clauses width <= 2] → implication graph → SCC → assignment/certificate
  csp.2sat_sham  parse → truncate clauses to width 2 (INVALID mapping, control only) → SCC
  graph.direct   parse → adjacency → Dijkstra / max-min Dijkstra / BFS (by question kind)
  graph.hops_sat parse → [recognise: kind == hop_reach] → SAT encoding → DPLL → walk decode
  graph.sum_for_bottleneck  parse → Dijkstra regardless of kind (INVALID for widest_path, control only)
"""
from __future__ import annotations

from ..costs import Ledger
from ..representations import csp_text, graph_text
from ..solvers import graph as gs
from ..solvers.sat import dpll, lit_code, two_sat_scc
from ..transformations import hops_to_sat
from ..transformations.sham import truncate_to_2sat


class NotApplicable(Exception):
    pass


# ---------------------------------------------------------------------------------------------------------------
# CSP helpers

def _parse_csp(text: str, led: Ledger) -> csp_text.SurfaceCNF:
    with led.stage("parse"):
        return csp_text.detect_and_parse(text, led)[1]


def _codes(sc: csp_text.SurfaceCNF, led: Ledger) -> list[list[int]]:
    with led.stage("encode"):
        out = []
        for c in sc.clauses:
            out.append([lit_code(i, v) for i, v in c])
            led.tick(len(c))
        return out


def _sat_answer(sc, model, led) -> dict:
    with led.stage("decode"):
        led.tick(len(sc.names))
        return {"sat": True, "assignment": {sc.names[i]: csp_text.surface_value(sc, i, model[i])
                                            for i in range(len(sc.names))}}


def _selfcheck_model(sc, model, led) -> bool:
    with led.stage("verify"):
        for c in sc.clauses:
            led.tick(len(c))
            if not any(model[i] == v for i, v in c):
                return False
        return True


def _lit_to_surface(sc, l: int):
    return (sc.names[l >> 1], csp_text.surface_value(sc, l >> 1, not (l & 1)))


def _selfcheck_cert(clause_codes, cert, led) -> bool:
    with led.stage("verify"):
        cset = set()
        for c in clause_codes:
            led.tick(len(c))
            cset.add(frozenset(c))
        _, fw, bw = cert
        def ok(a, b):
            led.tick()
            return frozenset((a ^ 1, b)) in cset or (a == b ^ 1 and frozenset((b,)) in cset)
        return (fw[0] == fw[-1] ^ 1 and bw[0] == fw[-1] and bw[-1] == fw[0]
                and all(ok(a, b) for a, b in zip(fw, fw[1:])) and all(ok(a, b) for a, b in zip(bw, bw[1:])))


def csp_direct(text: str, led: Ledger) -> dict:
    sc = _parse_csp(text, led)
    codes = _codes(sc, led)
    with led.stage("solve"):
        sat, model = dpll(len(sc.names), codes, led)
    if not sat:
        return {"sat": False, "self_check": "none"}
    ans = _sat_answer(sc, model, led)
    ans["self_check"] = "pass" if _selfcheck_model(sc, model, led) else "FAIL"
    return ans


def _csp_scc(text: str, led: Ledger, sham: bool) -> dict:
    sc = _parse_csp(text, led)
    if not sham:
        with led.stage("recognise"):
            for c in sc.clauses:
                led.tick()
                if len(c) > 2:
                    raise NotApplicable("clause width > 2")
    codes = _codes(sc, led)
    if sham:
        with led.stage("encode"):
            led.tick(len(codes))
            codes = truncate_to_2sat(codes)
    sat, model, cert = two_sat_scc(len(sc.names), codes, led)
    if sat:
        ans = _sat_answer(sc, model, led)
        ans["self_check"] = "pass" if _selfcheck_model(sc, model, led) else "FAIL"
        return ans
    with led.stage("decode"):
        led.tick(len(cert[1]) + len(cert[2]))
        surface_cert = {"forward": [_lit_to_surface(sc, l) for l in cert[1]],
                        "backward": [_lit_to_surface(sc, l) for l in cert[2]]}
    # Self-check against the clauses the route actually solved (for the sham these are the truncated ones,
    # so the sham's self-check passes while being wrong about the original problem: that is the point).
    passed = _selfcheck_cert(codes, cert, led)
    return {"sat": False, "certificate": surface_cert, "self_check": "pass" if passed else "FAIL"}


def csp_2sat_scc(text: str, led: Ledger) -> dict:
    return _csp_scc(text, led, sham=False)


def csp_2sat_sham(text: str, led: Ledger) -> dict:
    return _csp_scc(text, led, sham=True)


# ---------------------------------------------------------------------------------------------------------------
# Graph routes

def _parse_graph(text: str, led: Ledger) -> graph_text.SurfaceGraph:
    with led.stage("parse"):
        return graph_text.detect_and_parse(text, led)[1]


def _selfcheck_path(sg, path, led) -> bool:
    with led.stage("verify"):
        eset = set()
        for u, v, _ in sg.edges:
            led.tick()
            eset.add((u, v))
        led.tick(len(path))
        return path[0] == sg.s and path[-1] == sg.t and all((a, b) in eset for a, b in zip(path, path[1:]))


def _path_answer(sg, path, led, kind) -> dict:
    with led.stage("decode"):
        led.tick(len(path) if path else 1)
        names = [sg.names[i] for i in path] if path is not None else None
    if kind == "hop_reach":
        ans = {"reachable": path is not None, "path": names}
    else:
        ans = {"path": names}
    if path is not None:
        ans["self_check"] = "pass" if _selfcheck_path(sg, path, led) else "FAIL"
    else:
        ans["self_check"] = "none"
    return ans


def graph_direct(text: str, led: Ledger, force_kind: str | None = None) -> dict:
    sg = _parse_graph(text, led)
    n = len(sg.names)
    with led.stage("encode"):
        adj = gs.adjacency(n, sg.edges, led)
    kind = force_kind or sg.kind
    with led.stage("solve"):
        if kind == "shortest_path":
            path = gs.dijkstra(n, adj, sg.s, sg.t, led)
        elif kind == "widest_path":
            path = gs.widest(n, adj, sg.s, sg.t, led)
        else:
            path = gs.bfs_hops(n, adj, sg.s, sg.t, sg.k, led)
    return _path_answer(sg, path, led, sg.kind)


def graph_sum_for_bottleneck(text: str, led: Ledger) -> dict:
    return graph_direct(text, led, force_kind="shortest_path")


def graph_hops_sat(text: str, led: Ledger) -> dict:
    sg = _parse_graph(text, led)
    with led.stage("recognise"):
        led.tick()
        if sg.kind != "hop_reach":
            raise NotApplicable(sg.kind)
    n = len(sg.names)
    with led.stage("encode"):
        adj_in: list[list[int]] = [[] for _ in range(n)]
        for u, v, _ in sg.edges:
            adj_in[v].append(u)
            led.tick()
        nv, clauses = hops_to_sat.encode(n, adj_in, sg.s, sg.t, sg.k, led)
    with led.stage("solve"):
        sat, model = dpll(nv, clauses, led)
    path = None
    if sat:
        with led.stage("decode"):
            path = hops_to_sat.decode(n, adj_in, sg.s, sg.t, sg.k, model, led)
    return _path_answer(sg, path, led, sg.kind)


ROUTES = {
    "csp.direct": csp_direct,
    "csp.2sat_scc": csp_2sat_scc,
    "csp.2sat_sham": csp_2sat_sham,
    "graph.direct": graph_direct,
    "graph.hops_sat": graph_hops_sat,
    "graph.sum_for_bottleneck": graph_sum_for_bottleneck,
}


# ---------------------------------------------------------------------------------------------------------------
# Parity route (E001b): CNF -> XOR system -> Gaussian elimination over GF(2)

def csp_xor_gauss(text: str, led: Ledger) -> dict:
    from ..solvers.gf2 import NotXor, gauss, recover_xors

    sc = _parse_csp(text, led)
    codes = _codes(sc, led)
    n = len(sc.names)
    with led.stage("recognise"):
        try:
            eqs = recover_xors(n, codes, led)
        except NotXor as e:
            raise NotApplicable(str(e))
    with led.stage("solve"):
        sat, res = gauss(n, eqs, led)
    if sat:
        ans = _sat_answer(sc, res, led)
        ans["self_check"] = "pass" if _selfcheck_model(sc, res, led) else "FAIL"
        return ans
    with led.stage("decode"):
        cert = [eqs[k] for k in res]
        led.tick(sum(len(vs) for vs, _ in cert))
        surface = [[[sc.names[v] for v in vs], r] for vs, r in cert]
    with led.stage("verify"):  # the certificate equations must sum to 0 = 1
        acc, rr = 0, 0
        for vs, r in cert:
            led.tick(len(vs))
            for v in vs:
                acc ^= 1 << v
            rr ^= r
        passed = acc == 0 and rr == 1
    return {"sat": False, "xor_certificate": surface, "self_check": "pass" if passed else "FAIL"}


ROUTES["csp.xor_gauss"] = csp_xor_gauss


# E003 partial routes (registered here so that run_route can find them)
from .partial_routes import PARTIAL_ROUTES  # noqa: E402

ROUTES.update(PARTIAL_ROUTES)
