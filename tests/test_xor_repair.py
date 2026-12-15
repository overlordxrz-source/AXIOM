"""E003b correctness gates for the repair probes (preregistration section 5).

Ps (subsumption-aware recovery): models(F) == models(eqs ∧ residual) exactly.
Pe (pure-pair elimination): models projected onto the remaining variables are equal, and reconstruction gives
models of F.
Negative controls: a planted unsound promotion and a planted unsound elimination must each fail.
Hidden structure: every shortened group implies its vertex XOR (brute force)."""
import itertools
import random

from axiom.costs import Ledger
from axiom.solvers.gf2 import gauss
from axiom.solvers.xor_partial import recover_partial
from axiom.solvers.xor_repair import eliminate_pure_pairs, reconstruct, recover_subsumption
from axiom.universe.csp import generate_tseitin_hidden, xor_clauses


def _codes(clauses):
    return [[2 * (abs(l) - 1) + (0 if l > 0 else 1) for l in c] for c in clauses]


def _sat(a, c):
    return any(a[l >> 1] == 1 - (l & 1) for l in c)


def _models(n, cls, eqs=()):
    return {a for a in itertools.product((0, 1), repeat=n)
            if all(sum(a[v] for v in vs) % 2 == r for vs, r in eqs) and all(_sat(a, c) for c in cls)}


def _corpus(seed0=0):
    """Small instances: hidden-structure Tseitin (both parities, all modes) and random CNFs with planted
    shortened / deleted / flipped groups (the latter two give classes with an unsubsumed missing pattern)."""
    out = []
    for V in (6, 8):
        for parity in ("odd", "even"):
            for mode in ("shorten", "split", "mixed"):
                for g in (0, 1, 2, 3):
                    for s in range(3):
                        n, cl, meta = generate_tseitin_hidden(V, 1000003 + 97 * s + g, 1.0 if s % 2 else 0.4,
                                                              mode, g, parity)
                        if n <= 14:
                            out.append(("tseitin", n, _codes(cl), meta))
    rng = random.Random(seed0)
    for t in range(150):
        n = rng.randint(4, 10)
        cl = []
        for _ in range(rng.randint(1, 3)):  # a few XOR groups, some damaged
            vs = rng.sample(range(1, n + 1), rng.choice((2, 3)))
            grp = xor_clauses(vs, rng.randint(0, 1))
            how = rng.choice(("intact", "shorten", "delete", "flip", "extra"))
            k = rng.randrange(len(grp))
            if how == "shorten" and len(grp[k]) > 1:
                grp[k] = grp[k][:-1]
            elif how == "delete":
                del grp[k]
            elif how == "flip":
                grp[k] = [-grp[k][0]] + grp[k][1:]
            elif how == "extra":
                grp.append([rng.choice((1, -1)) * v for v in vs[:-1]])
            cl.extend(grp)
        for _ in range(rng.randint(0, 6)):  # random noise clauses, widths 1-3
            w = rng.randint(1, 3)
            cl.append([rng.choice((1, -1)) * v for v in rng.sample(range(1, n + 1), min(w, n))])
        out.append(("random", n, _codes(cl), {}))
    return out


def _ps_equivalent(n, cl, bug=False):
    eqs, res, st = recover_subsumption(n, cl, Ledger(), _bug_promote_unsubsumed=bug)
    return _models(n, cl) == _models(n, res, eqs), st


def test_ps_equivalence():
    corpus = _corpus()
    repaired = 0
    for kind, n, cl, meta in corpus:
        ok, st = _ps_equivalent(n, cl)
        assert ok, (kind, n, cl)
        repaired += st["repaired_groups"]
    assert repaired >= 50  # the corpus genuinely exercises the repair path


def test_ps_planted_bug_is_caught():
    caught = sum(1 for kind, n, cl, _ in _corpus() if not _ps_equivalent(n, cl, bug=True)[0])
    assert caught >= 10, caught


def test_pe_equivalence_and_reconstruction():
    checked = 0
    for kind, n, cl, meta in _corpus(seed0=1):
        out, stack, st = eliminate_pure_pairs(n, cl, Ledger())
        elim = {v for v, _, _ in stack}
        keep = [v for v in range(n) if v not in elim]
        proj = {tuple(a[v] for v in keep) for a in _models(n, cl)}
        after = _models(n, out)
        assert {tuple(a[v] for v in keep) for a in after} == proj, (kind, cl)
        for a in after:
            full = reconstruct([bool(x) for x in a], stack)
            assert all(any(full[l >> 1] == (not (l & 1)) for l in c) for c in cl)
        checked += st["eliminated"]
    assert checked >= 20


def test_pe_planted_bug_is_caught():
    rng = random.Random(5)
    caught = 0
    for _ in range(200):
        n = rng.randint(3, 8)
        cl = [[rng.choice((1, -1)) * v for v in rng.sample(range(1, n + 1), rng.randint(1, 3))]
              for _ in range(rng.randint(2, 10))]
        cl = _codes(cl)
        out, stack, _ = eliminate_pure_pairs(n, cl, Ledger(), _bug_drop_resolvent=True)
        elim = {v for v, _, _ in stack}
        keep = [v for v in range(n) if v not in elim]
        if {tuple(a[v] for v in keep) for a in _models(n, cl)} != {tuple(a[v] for v in keep) for a in _models(n, out)}:
            caught += 1
    assert caught >= 5, caught


def test_shortened_groups_imply_their_xor():
    for V in (6, 8):
        for s in range(6):
            n, cl, meta = generate_tseitin_hidden(V, 2000003 + s, 1.0, "shorten", 2, "even")
            ms = _models(n, _codes(cl))
            for v, kind in meta["hidden"]:
                vs = [e - 1 for e in meta["inc"][v]]
                assert all(sum(a[x] for x in vs) % 2 == meta["charge"][v] for a in ms)


def test_full_size_recovery():
    """At V = 40: exact recovery misses hidden groups; Ps (shorten) and Pe+exact (split) recover all V equations,
    and the odd system is inconsistent (G-refute applies)."""
    for mode in ("shorten", "split", "mixed"):
        n, cl, meta = generate_tseitin_hidden(40, 3000017, 1.0, mode, 8)
        c = _codes(cl)
        e0, _, _ = recover_partial(n, c, Ledger())
        assert len(e0) == 40 - 8
        ps, _, _ = recover_subsumption(n, c, Ledger())
        out, stack, _ = eliminate_pure_pairs(n, c, Ledger())
        pe, _, _ = recover_partial(n, out, Ledger())
        pse, _, _ = recover_subsumption(n, out, Ledger())
        n_short = sum(1 for _, k in meta["hidden"] if k == "shorten")
        n_split = 8 - n_short
        assert len(ps) == 40 - n_split
        assert len(pe) == 40 - n_short
        assert len(pse) == 40
        assert gauss(n, pse, Ledger())[0] is False
