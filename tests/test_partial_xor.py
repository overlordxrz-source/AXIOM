"""E003 exact-semantics gate: partial XOR recovery preserves the model set exactly, and never promotes an
incomplete group. A planted promotion bug must make the equivalence check fail (negative control)."""
import itertools
import random

from axiom.costs import Ledger
from axiom.solvers.xor_partial import recover_partial
from axiom.universe import csp


def _codes(clauses):
    return [[2 * (abs(l) - 1) + (0 if l > 0 else 1) for l in c] for c in clauses]


def _models_cnf(n, cls):
    out = set()
    for a in itertools.product((0, 1), repeat=n):
        if all(any(a[l >> 1] == 1 - (l & 1) for l in c) for c in cls):
            out.add(a)
    return out


def _models_split(n, eqs, residual):
    out = set()
    for a in itertools.product((0, 1), repeat=n):
        if all(sum(a[v] for v in vs) % 2 == r for vs, r in eqs) and \
                all(any(a[l >> 1] == 1 - (l & 1) for l in c) for c in residual):
            out.add(a)
    return out


def _corpus():
    """Small instances (n <= 12): intact and corrupted Tseitin, planted XOR groups with noise, random CNF."""
    rng = random.Random(20261214)
    out = []
    for V in (4, 6, 8):
        for seed in range(6):
            for parity in ("odd", "even"):
                out.append(csp.generate_tseitin(V, seed, parity).structure)
                out.append(csp.generate_tseitin(V, seed, parity, broken=True, broken_mode="flip").structure)
                out.append(csp.generate_tseitin(V, seed, parity, broken=True, broken_mode="delete").structure)
    for _ in range(60):
        n = rng.randint(3, 10)
        cls = []
        for _ in range(rng.randint(1, 4)):  # planted groups, some deliberately incomplete or mixed-parity
            d = rng.randint(1, min(4, n))
            vs = rng.sample(range(1, n + 1), d)
            p = rng.randint(0, 1)
            pats = [s for s in itertools.product((0, 1), repeat=d) if sum(s) % 2 == p]
            keep = pats if rng.random() < 0.5 else rng.sample(pats, max(1, len(pats) - rng.randint(0, 2)))
            for s in keep:
                cls.append([-v if b else v for v, b in zip(vs, s)])
            if rng.random() < 0.2:  # add one clause of the other parity class
                s = [1 - pats[0][0]] + list(pats[0][1:])
                cls.append([-v if b else v for v, b in zip(vs, s)])
        for _ in range(rng.randint(0, 5)):  # noise clauses
            w = rng.randint(1, min(3, n))
            cls.append([v if rng.random() < 0.5 else -v for v in rng.sample(range(1, n + 1), w)])
        if rng.random() < 0.1:
            cls.append([1, -1, 2] if n >= 2 else [1, -1])  # tautology / repeated variable
        cls.append(list(cls[0]))  # a duplicate clause
        out.append({"n": n, "clauses": cls})
    return out


def _check(bug: bool) -> list[str]:
    failures = []
    for k, st in enumerate(_corpus()):
        n, cls = st["n"], _codes(st["clauses"])
        if n > 12:
            continue
        eqs, residual, _ = recover_partial(n, cls, Ledger(), _bug_promote_near_complete=bug)
        if _models_cnf(n, cls) != _models_split(n, eqs, residual):
            failures.append(f"instance {k}")
    return failures


def test_partial_recovery_preserves_models_exactly():
    assert _check(bug=False) == []


def test_negative_control_planted_promotion_bug_is_caught():
    assert len(_check(bug=True)) > 0


def test_intact_tseitin_fully_promoted_and_flip_group_kept_as_cnf():
    st = csp.generate_tseitin(10, 3, "odd").structure
    eqs, res, stats = recover_partial(st["n"], _codes(st["clauses"]), Ledger())
    assert len(eqs) == 10 and res == [] and stats["promoted_groups"] == 10
    st = csp.generate_tseitin(10, 3, "odd", broken=True, broken_mode="flip").structure
    eqs, res, stats = recover_partial(st["n"], _codes(st["clauses"]), Ledger())
    assert len(eqs) == 9 and len(res) == 4  # the corrupted group stays as 4 CNF clauses, never an equation
