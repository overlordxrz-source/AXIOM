"""XOR recovery from CNF and Gaussian elimination over GF(2) (the parity route).

Recognition: group clauses by their variable set. A group over d variables is an XOR constraint iff it contains
exactly 2^(d-1) distinct full-width clauses whose numbers of negative literals all have the same parity p; the
constraint is then  XOR(vars) = 1 - p  (each clause forbids the one assignment with x_i = 1 exactly at its
negative literals). Recognition ops: one per literal read, one per clause grouped.

Elimination: equations are Python ints used as bit rows (bit j = variable j, bit nvars = right-hand side).
Op unit: one machine-word XOR, i.e. ceil((nvars + 1) / 64) per row operation (+ ceil(#eqs/64) for the combination
mask), plus one per row test (pivot search and elimination). Complete per-op charging since REVIEW_001.
Each row also carries a combination mask over the original equations, so an inconsistency yields a certificate:
a set of original equations whose sum is 0 = 1.
"""
from __future__ import annotations

from ..costs import Ledger


class NotXor(Exception):
    pass


def recover_xors(n: int, clauses: list[list[int]], led: Ledger) -> list[tuple[list[int], int]]:
    """clauses as literal codes (2*i / 2*i+1). Returns [(sorted var list, rhs)] or raises NotXor."""
    groups: dict[tuple[int, ...], list[list[int]]] = {}
    for c in clauses:
        led.tick(len(c) + 1)
        key = tuple(sorted({l >> 1 for l in c}))
        if len(key) != len(c):
            raise NotXor("repeated variable in clause")
        groups.setdefault(key, []).append(c)
    eqs = []
    for key, cs in groups.items():
        d = len(key)
        led.tick(len(cs) + 2 * sum(len(c) for c in cs))  # grouping + sort/dedup + parity sum (REVIEW_001)
        if len(cs) != 1 << (d - 1) or len({tuple(sorted(c)) for c in cs}) != len(cs):
            raise NotXor(f"group over {d} vars has {len(cs)} clauses")
        parities = {sum(l & 1 for l in c) % 2 for c in cs}
        if len(parities) != 1:
            raise NotXor("mixed parity group")
        eqs.append((list(key), 1 - parities.pop()))
    return eqs


def gauss(n: int, eqs: list[tuple[list[int], int]], led: Ledger):
    """Returns (True, model) or (False, certificate_rows) where certificate_rows indexes into eqs."""
    words = (n + 1 + 63) // 64
    cwords = (len(eqs) + 63) // 64
    rhs_bit = 1 << n
    rows = []
    for k, (vs, r) in enumerate(eqs):
        x = 0
        for v in vs:
            x ^= 1 << v
        if r:
            x ^= rhs_bit
        rows.append([x, 1 << k])
        led.tick(len(vs) + 1)
    pivots: list[tuple[int, int]] = []  # (column, row index)
    r = 0
    for col in range(n):
        bit = 1 << col
        p = None
        for i in range(r, len(rows)):
            led.tick()
            if rows[i][0] & bit:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            led.tick()  # row test (charged since REVIEW_001)
            if i != r and rows[i][0] & bit:
                rows[i][0] ^= rows[r][0]
                rows[i][1] ^= rows[r][1]
                led.tick(words + cwords)  # row XOR + combination-mask XOR (mask charged since REVIEW_001)
        pivots.append((col, r))
        r += 1
    for i in range(r, len(rows)):
        led.tick()
        if rows[i][0] == rhs_bit:
            comb = rows[i][1]
            return False, [k for k in range(len(eqs)) if (comb >> k) & 1]
    model = [False] * n
    for col, i in pivots:  # reduced row echelon form: free variables = 0
        model[col] = bool(rows[i][0] & rhs_bit)
        led.tick()
    return True, model
