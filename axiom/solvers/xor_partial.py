"""Exact *partial* XOR recovery (E003). Never promotes an incomplete group.

A CNF clause set is split into
  * XOR equations: for a variable set S (|S| = d), if the clauses on exactly S contain ALL 2^(d-1) sign patterns of
    one parity class p (number of negative literals ≡ p mod 2), those 2^(d-1) clauses are jointly equivalent to the
    single equation XOR(S) = 1 - p (each clause forbids the one assignment with x_i = 1 exactly at its negative
    literals; the forbidden set is the whole class of assignments with parity p). They are replaced by the equation.
  * residual clauses: every other clause, kept verbatim (incomplete groups, the other parity class's clauses, clauses
    with a repeated variable, tautologies). Duplicate copies of a promoted clause are dropped (they are implied).
Equivalence: models(CNF) == models(equations ∧ residual) exactly (tests/test_partial_xor.py checks it by brute force,
with a planted promotion bug as negative control).

Literal codes: 2*i (positive) / 2*i+1 (negative), as in axiom.solvers.sat. Every item read is charged.
"""
from __future__ import annotations

from ..costs import Ledger


def recover_partial(n: int, clauses: list[list[int]], led: Ledger, _bug_promote_near_complete: bool = False):
    """Returns (eqs, residual, stats). eqs: [(sorted var list, rhs)], residual: list of clauses (literal codes).
    ``_bug_promote_near_complete`` is a PLANTED BUG for the negative control only: it also promotes a parity class
    that is missing one clause. Never set it outside tests."""
    groups: dict[tuple[int, ...], list[list[int]]] = {}
    residual: list[list[int]] = []
    for c in clauses:
        led.tick(len(c) + 1)
        key = tuple(sorted({l >> 1 for l in c}))
        if len(key) != len(c):  # repeated variable or tautology: never part of an XOR group
            residual.append(c)
            continue
        groups.setdefault(key, []).append(c)
    eqs = []
    promoted_groups = 0
    for key, cs in groups.items():
        d = len(key)
        led.tick(len(cs) + 2 * sum(len(c) for c in cs))  # grouping + sort/dedup + parity
        uniq: dict[tuple[int, ...], list[int]] = {}
        for c in cs:
            uniq.setdefault(tuple(sorted(c)), c)
        by_par: dict[int, list[tuple[int, ...]]] = {0: [], 1: []}
        for t in uniq:
            by_par[sum(l & 1 for l in t) % 2].append(t)
        full = 1 << (d - 1)
        promoted: set[tuple[int, ...]] = set()
        for p in (0, 1):
            need = full - (1 if _bug_promote_near_complete and full > 1 else 0)
            if len(by_par[p]) >= need and len(by_par[p]) > 0:
                if len(by_par[p]) == full or _bug_promote_near_complete:
                    eqs.append((list(key), 1 - p))
                    promoted.update(by_par[p])
        if promoted:
            promoted_groups += 1
        for t, c in uniq.items():
            if t not in promoted:
                residual.append(c)
    stats = {"groups": len(groups), "promoted_groups": promoted_groups, "equations": len(eqs),
             "residual_clauses": len(residual)}
    return eqs, residual, stats
