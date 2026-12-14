"""Parity (Tseitin) family and the CNF -> GF(2) route."""
import random

from axiom.baselines.routes import ROUTES, NotApplicable
from axiom.costs import Ledger
from axiom.representations import csp_text
from axiom.solvers.gf2 import NotXor, gauss, recover_xors
from axiom.solvers.sat import lit_code
from axiom.universe import csp
from axiom.universe.core import make_blind
from axiom.verifiers.oracle import brute_force_sat, verify


def codes(cl):
    return [[lit_code(abs(l) - 1, l > 0) for l in c] for c in cl]


def test_xor_clauses_encode_parity_exactly():
    from itertools import product
    for d in range(1, 5):
        for rhs in (0, 1):
            cl = csp.xor_clauses(list(range(1, d + 1)), rhs)
            assert len(cl) == 1 << (d - 1)
            for bits in product((0, 1), repeat=d):
                sat = all(any(bits[abs(l) - 1] == (l > 0) for l in c) for c in cl)
                assert sat == (sum(bits) % 2 == rhs)


def test_tseitin_satisfiability_follows_charge_parity_and_gauss_agrees():
    for seed in range(40):
        V = random.Random(seed).choice([4, 6, 8])
        for parity in ("odd", "even"):
            ci = csp.generate_tseitin(V, seed, parity)
            n, cl = ci.structure["n"], ci.structure["clauses"]
            truth = brute_force_sat(n, cl)
            assert truth == (parity == "even")
            sat, res = gauss(n, recover_xors(n, codes(cl), Ledger()), Ledger())
            assert sat == truth
            if sat:
                assert all(any(res[abs(l) - 1] == (l > 0) for l in c) for c in cl)


def test_broken_twin_is_refused():
    for seed in range(30):
        ci = csp.generate_tseitin(8, seed, "odd", broken=True)
        try:
            recover_xors(ci.structure["n"], codes(ci.structure["clauses"]), Ledger())
            raise AssertionError("broken Tseitin accepted as XOR system")
        except NotXor:
            pass


def test_route_answers_verified_and_tampered_certificate_rejected():
    rejected = 0
    for seed in range(20):
        ci = csp.generate_tseitin(10, seed, "odd")
        for enc in csp_text.ENCODINGS:
            r = csp_text.render(ci, enc, seed)
            a = ROUTES["csp.xor_gauss"](make_blind(r).text, Ledger())
            v = verify(r, a)
            assert v.correct and v.status == "certified" and "GF(2)" in v.reason
            # tamper: flip the right-hand side of one equation -> certificate invalid; the UNSAT claim must then be
            # re-checked independently (still true here), so check the certificate function directly
            from axiom.verifiers.oracle import _check_xor_certificate
            bad = [list(e) for e in a["xor_certificate"]]
            bad[0][1] ^= 1
            assert _check_xor_certificate(r, bad) is None
            rejected += 1
    assert rejected == 60


def test_route_refuses_non_parity_inputs():
    ci = csp.generate("two_sat", 12, 1)
    r = csp_text.render(ci, "logic", 1)
    try:
        ROUTES["csp.xor_gauss"](make_blind(r).text, Ledger())
        raise AssertionError("2-SAT accepted as XOR system")
    except NotApplicable:
        pass


def test_flip_mode_broken_twin_keeps_clause_count_and_is_refused():
    for seed in range(20):
        ok = csp.generate_tseitin(8, seed, "odd")
        br = csp.generate_tseitin(8, seed, "odd", broken=True, broken_mode="flip")
        assert len(br.structure["clauses"]) == len(ok.structure["clauses"]) == 32
        try:
            recover_xors(br.structure["n"], codes(br.structure["clauses"]), Ledger())
            raise AssertionError("flip-broken Tseitin accepted as XOR system")
        except NotXor:
            pass
