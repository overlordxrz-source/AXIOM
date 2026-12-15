"""E003b repair probes: recover XOR structure that is *hidden* but still implied.

Ps, subsumption-aware recovery
    A parity class p on a variable set S (|S| = d) is promoted to the equation XOR(S) = 1 - p when each of its
    2^(d-1) full-width patterns is either present as a clause, or subsumed by a present clause whose variables are a
    proper subset of S (and whose literals agree with the pattern). Every pattern clause is then implied by the
    formula, so the formula implies the equation.
    Only the exact pattern clauses of the promoted class are dropped; they are implied by the equation. The
    subsuming shorter clauses stay in the residual, because they are stronger than the equation.
    Hence models(F) = models(eqs ∧ residual) exactly.

Pe, elimination of pure-pair variables
    A variable occurring in exactly two clauses, (A ∨ y) and (B ∨ ¬y), is removed and the single resolvent (A ∨ B)
    is added; if the resolvent is a tautology, nothing is added. The models of the result are exactly the models of
    F projected onto the remaining variables. y is reconstructed from a model as follows: y = 0 if A is satisfied,
    else y = 1, in which case B is satisfied because the resolvent holds.

Literal codes are 2*i (positive) and 2*i+1 (negative). Every item read is charged to the ledger.
"""
from __future__ import annotations

from itertools import combinations

from ..costs import Ledger


def recover_subsumption(n: int, clauses: list[list[int]], led: Ledger, max_d: int = 6,
                        _bug_promote_unsubsumed: bool = False):
    """Returns (eqs, residual, stats); eqs are [(sorted var list, rhs)].
    ``_bug_promote_unsubsumed`` is a PLANTED BUG for the negative control: it promotes a class even when one
    pattern is neither present nor subsumed. Never set it outside tests."""
    by_set: dict[tuple[int, ...], list[tuple[int, ...]]] = {}
    residual: list[list[int]] = []
    for c in clauses:
        led.tick(len(c) + 1)
        key = tuple(sorted({l >> 1 for l in c}))
        if len(key) != len(c):
            residual.append(c)
            continue
        by_set.setdefault(key, []).append(tuple(sorted(c)))
    present = {}
    for key, cs in by_set.items():
        led.tick(len(cs))
        present[key] = set(cs)
    eqs, dropped = [], set()
    promoted_groups = repaired_groups = 0
    for key in list(by_set):
        d = len(key)
        if d < 2 or d > max_d:
            continue
        # literals of a full-width pattern: sign bit per variable
        subs = [sub for k in range(1, d) for sub in combinations(range(d), k)]
        for p in (0, 1):
            missing = covered_by_sub = 0
            pats = []
            for mask in range(1 << d):
                if bin(mask).count("1") % 2 != p:
                    continue
                pat = tuple(sorted(2 * key[i] + ((mask >> i) & 1) for i in range(d)))
                pats.append(pat)
                led.tick(d + 1)
                if pat in present[key]:
                    continue
                hit = False
                for sub in subs:  # look for a present clause on a proper subset with matching literals
                    led.tick(1)
                    skey = tuple(key[i] for i in sub)
                    if skey in present:
                        led.tick(len(sub))
                        if tuple(sorted(2 * key[i] + ((mask >> i) & 1) for i in sub)) in present[skey]:
                            hit = True
                            break
                if hit:
                    covered_by_sub += 1
                else:
                    missing += 1
            # promote only if every pattern is covered; a class with no exact clause at all is never promoted
            # (that would invent structure from short clauses alone; conservative)
            exact = len(pats) - missing - covered_by_sub
            ok = missing == 0 or (_bug_promote_unsubsumed and missing == 1)
            if ok and exact > 0:
                eqs.append((list(key), 1 - p))
                promoted_groups += 1
                repaired_groups += 1 if covered_by_sub or missing else 0
                for pat in pats:
                    if pat in present[key]:
                        dropped.add(pat)
    for key, cs in by_set.items():
        seen = set()
        for t in cs:
            led.tick(1)
            if t in dropped or t in seen:
                continue
            seen.add(t)
            residual.append(list(t))
    stats = {"equations": len(eqs), "promoted_groups": promoted_groups, "repaired_groups": repaired_groups,
             "residual_clauses": len(residual)}
    return eqs, residual, stats


def eliminate_pure_pairs(n: int, clauses: list[list[int]], led: Ledger, _bug_drop_resolvent: bool = False):
    """One pass of elimination of variables that occur in exactly two clauses with opposite signs.
    Returns (clauses', stack, stats); ``stack`` is used by ``reconstruct``.
    ``_bug_drop_resolvent`` is a PLANTED BUG for the negative control: it eliminates the variable but drops the
    resolvent, which loses the constraint (A v B). Never set it outside tests. (The first planted bug, eliminating
    a variable that occurs twice with the same sign, turned out to be sound: it is pure-literal elimination. The
    gate caught that; amendment A1.)"""
    occ: dict[int, list[int]] = {}
    for idx, c in enumerate(clauses):
        for l in c:
            led.tick(1)
            occ.setdefault(l >> 1, []).append(idx)
    alive = [True] * len(clauses)
    out_extra: list[list[int]] = []
    stack = []
    elim = 0
    touched: set[int] = set()  # variables of a resolvent made in this pass: not eliminated again (one pass)
    for v in sorted(occ):
        ids = occ[v]
        led.tick(1)
        if v in touched or len(ids) != 2 or not (alive[ids[0]] and alive[ids[1]]) or ids[0] == ids[1]:
            continue
        c1, c2 = clauses[ids[0]], clauses[ids[1]]
        l1 = next(l for l in c1 if l >> 1 == v)
        l2 = next(l for l in c2 if l >> 1 == v)
        led.tick(len(c1) + len(c2))
        if l1 == l2:
            continue
        pos, neg = (c1, c2) if not (l1 & 1) else (c2, c1)
        A = [l for l in pos if l >> 1 != v]
        B = [l for l in neg if l >> 1 != v]
        alive[ids[0]] = alive[ids[1]] = False
        res = sorted(set(A) | set(B))
        if not any((l ^ 1) in res for l in res) and not _bug_drop_resolvent:
            out_extra.append(res)
        stack.append((v, A, B))
        elim += 1
        for l in A + B:
            led.tick(1)
            touched.add(l >> 1)
    kept = [c for c, a in zip(clauses, alive) if a] + out_extra
    led.tick(len(kept))
    return kept, stack, {"eliminated": elim, "clauses_after": len(kept)}


def reconstruct(model: list[bool], stack) -> list[bool]:
    """Extend a model of the eliminated formula to the eliminated variables (reverse order)."""
    m = list(model)
    for v, A, B in reversed(stack):
        sat_a = any(m[l >> 1] == (not (l & 1)) for l in A)
        m[v] = not sat_a  # y = 0 if A satisfied, else y = 1 (then B holds via the resolvent)
    return m
