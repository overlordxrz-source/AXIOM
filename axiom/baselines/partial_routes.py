"""E003 routes: partial structural translation. Same conventions as routes.py (blind text in, surface answer out,
every stage charged, NotApplicable on refusal, self-checks that use only the parsed surface problem).

  csp.xor_first   R2   decompose -> Gauss on the recovered XOR part alone; UNSAT (with certificate) if inconsistent,
                       otherwise refuse (the harness then charges the fallback to direct DPLL).
  csp.partial_enum R3c decompose -> project the XOR system onto the residual's variables (communicate) -> enumerate
                       residual assignments against residual clauses + projected equations (solve) -> extend to all
                       variables (reconcile). Refuses ("branch_cap") if the interface has more than CAP_VARS variables.
  csp.partial_dpllx R3b decompose -> DPLL on the residual clauses with the XOR system attached (Gauss propagation).
Every SAT answer is self-checked against ALL original clauses. Stats (|interface|, residual clauses, equations) are
returned in the answer so the harness can compose the adaptive rule R4 offline.
"""
from __future__ import annotations

from ..costs import Ledger
from ..solvers.gf2 import gauss
from ..solvers.hybrid import dpll_xor, enum_residual, rref
from ..solvers.xor_partial import recover_partial
from .routes import NotApplicable, _codes, _parse_csp, _sat_answer, _selfcheck_model

CAP_VARS = 20  # 2^20 branch cap (preregistered stop condition)


def _decompose(text: str, led: Ledger):
    sc = _parse_csp(text, led)
    codes = _codes(sc, led)
    with led.stage("decompose"):
        eqs, residual, stats = recover_partial(len(sc.names), codes, led)
        iface = sorted({l >> 1 for c in residual for l in c})
        led.tick(sum(len(c) for c in residual) + len(iface))
    stats["interface_vars"] = len(iface)
    stats["clauses"] = len(codes)
    return sc, codes, eqs, residual, iface, stats


def _rows(eqs, led):
    out = []
    for vs, r in eqs:
        m = 0
        for v in vs:
            m |= 1 << v
        led.tick(len(vs) + 1)
        out.append((m, r))
    return out


def _cert_answer(sc, eqs, comb_mask, led, stats):
    with led.stage("decode"):
        cert = [eqs[k] for k in range(len(eqs)) if (comb_mask >> k) & 1]
        led.tick(sum(len(vs) for vs, _ in cert))
        surface = [[[sc.names[v] for v in vs], r] for vs, r in cert]
    with led.stage("verify"):
        acc, rr = 0, 0
        for vs, r in cert:
            led.tick(len(vs))
            for v in vs:
                acc ^= 1 << v
            rr ^= r
    return {"sat": False, "xor_certificate": surface, "self_check": "pass" if (acc == 0 and rr == 1) else "FAIL",
            "stats": stats}


def csp_xor_first(text: str, led: Ledger) -> dict:
    sc, codes, eqs, residual, iface, stats = _decompose(text, led)
    if not eqs:
        raise NotApplicable("no complete XOR group")
    with led.stage("solve"):
        sat, res = gauss(len(sc.names), eqs, led)
    if sat:
        raise NotApplicable("XOR part consistent")
    comb = 0
    for k in res:
        comb |= 1 << k
    return _cert_answer(sc, eqs, comb, led, stats)


def csp_partial_enum(text: str, led: Ledger) -> dict:
    sc, codes, eqs, residual, iface, stats = _decompose(text, led)
    n = len(sc.names)
    if len(iface) > CAP_VARS:
        raise NotApplicable("branch_cap")
    with led.stage("translate"):
        rows = _rows(eqs, led)
    with led.stage("communicate"):  # eliminate inner (non-interface) variables first: projection onto interface
        iset = set(iface)
        order = [v for v in range(n) if v not in iset] + iface
        led.tick(n)
        R, piv = rref(n, rows, order, led)
        imask = 0
        for v in iface:
            imask |= 1 << v
        proj, bad = [], None
        for m, r, comb in R:
            led.tick()
            if m == 0:
                if r:
                    bad = comb
                    break
                continue
            if m & ~imask == 0:
                proj.append((m, r))
    if bad is not None:
        return _cert_answer(sc, eqs, bad, led, stats)
    with led.stage("solve"):
        status, a = enum_residual(iface, residual, proj, led, 1 << CAP_VARS)
    if status == "CAP":
        raise NotApplicable("branch_cap")
    if status == "UNSAT":
        # Certificate: exhaustive enumeration over the interface against residual clauses + projected equations;
        # the projected equations are GF(2) combinations of the original equations (masks kept in R).
        return {"sat": False, "self_check": "enumeration", "stats": stats}
    with led.stage("reconcile"):  # extend the interface assignment through the reduced system (free inner vars = 0)
        model = [False] * n
        for v, b in a.items():
            model[v] = bool(b)
        tmask = 0
        for v in iface:
            if a[v]:
                tmask |= 1 << v
        for col, i in piv.items():
            led.tick(2)
            if col in iset:
                continue
            m, r, _ = R[i]
            model[col] = bool(r ^ (bin(m & tmask).count("1") & 1))
    ans = _sat_answer(sc, model, led)
    ans["self_check"] = "pass" if _selfcheck_model(sc, model, led) else "FAIL"
    ans["stats"] = stats
    return ans


def csp_partial_dpllx(text: str, led: Ledger) -> dict:
    sc, codes, eqs, residual, iface, stats = _decompose(text, led)
    with led.stage("translate"):
        rows = _rows(eqs, led)
    with led.stage("solve"):
        sat, model = dpll_xor(len(sc.names), residual, rows, led)
    if not sat:
        return {"sat": False, "self_check": "none", "stats": stats}
    ans = _sat_answer(sc, model, led)
    ans["self_check"] = "pass" if _selfcheck_model(sc, model, led) else "FAIL"
    ans["stats"] = stats
    return ans


PARTIAL_ROUTES = {"csp.xor_first": csp_xor_first, "csp.partial_enum": csp_partial_enum,
                  "csp.partial_dpllx": csp_partial_dpllx}
