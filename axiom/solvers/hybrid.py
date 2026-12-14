"""Hybrid CNF + GF(2) solvers for E003 (charged to a Ledger).

* ``rref``         Gauss–Jordan over GF(2) with a chosen column order and combination masks (certificates).
* ``project``      Eliminate the "inner" columns first; the rows left with only "interface" columns are the exact
                   projection of the XOR system onto the interface variables (plus 0=1 rows if inconsistent).
* ``enum_residual`` (route R3c) backtracking over the interface variables only, checking residual clauses and
                   projected equations as soon as all their variables are assigned.
* ``dpll_xor``     (route R3b) DPLL (same rules as ``sat.dpll``: watched literals, static most-occurrence order,
                   True-first, chronological backtracking, no learning) whose propagation also eliminates the XOR
                   system under the current assignment, reporting conflicts (0 = 1) and implied units.

Op unit as everywhere: one machine-word operation per row XOR (ceil(cols/64)), one per row test, one per literal /
clause visited, one per assignment and undo.
"""
from __future__ import annotations

from ..costs import Ledger


def _words(n: int) -> int:
    return (n + 64) // 64


def rref(ncols: int, rows: list[tuple[int, int]], order: list[int], led: Ledger):
    """rows: [(bitmask over columns, rhs)] with an implicit combination mask per row (bit k = original row k).
    Eliminates columns in ``order``. Returns (reduced rows [(mask, rhs, comb)], pivots {col: row index})."""
    w = _words(ncols) + _words(len(rows))
    R = [[m, r, 1 << k] for k, (m, r) in enumerate(rows)]
    led.tick(len(R))
    pivots: dict[int, int] = {}
    nxt = 0
    for col in order:
        bit = 1 << col
        p = None
        for i in range(nxt, len(R)):
            led.tick()
            if R[i][0] & bit:
                p = i
                break
        if p is None:
            continue
        R[nxt], R[p] = R[p], R[nxt]
        for i in range(len(R)):
            led.tick()
            if i != nxt and R[i][0] & bit:
                R[i][0] ^= R[nxt][0]
                R[i][1] ^= R[nxt][1]
                R[i][2] ^= R[nxt][2]
                led.tick(w)
        pivots[col] = nxt
        nxt += 1
    return R, pivots


def enum_residual(iface: list[int], residual: list[list[int]], proj: list[tuple[int, int]], led: Ledger,
                  branch_cap: int):
    """Backtracking over interface variables (in the given order). residual: clauses (literal codes) over iface vars
    only; proj: projected equations (mask over variables, rhs) over iface vars only. Returns (status, assignment):
    status "SAT" with {var: 0/1}, "UNSAT", or "CAP" if more than branch_cap nodes were needed."""
    pos = {v: k for k, v in enumerate(iface)}
    due_c: list[list[list[int]]] = [[] for _ in iface]   # clauses checked when their last variable is set
    due_e: list[list[tuple[int, int]]] = [[] for _ in iface]
    for c in residual:
        led.tick(len(c))
        due_c[max(pos[l >> 1] for l in c)].append(c)
    for m, r in proj:
        vs = [v for v in iface if (m >> v) & 1]
        led.tick(len(vs) + 1)
        due_e[max(pos[v] for v in vs)].append((m, r))
    val: dict[int, int] = {}
    nodes = 0
    tmask = 0  # bitmask of variables currently true

    def ok(k: int) -> bool:
        for c in due_c[k]:
            led.tick(len(c))
            if not any(val[l >> 1] == 1 - (l & 1) for l in c):
                return False
        for m, r in due_e[k]:
            led.tick(_words(max(iface) + 1))
            if bin(m & tmask).count("1") % 2 != r:
                return False
        return True

    stack = [0]  # next value to try at depth k (0, then 1, then exhausted)
    k = 0
    if not iface:
        return "SAT", {}
    while True:
        if stack[k] > 1:
            stack.pop()
            v = iface[k]
            if v in val:
                if val[v]:
                    tmask &= ~(1 << v)
                del val[v]
            led.tick()
            k -= 1
            if k < 0:
                return "UNSAT", None
            stack[k] += 1
            continue
        nodes += 1
        if nodes > branch_cap:
            return "CAP", None
        v = iface[k]
        if v in val and val[v]:
            tmask &= ~(1 << v)
        val[v] = stack[k]
        if stack[k]:
            tmask |= 1 << v
        led.tick()
        if ok(k):
            if k == len(iface) - 1:
                return "SAT", dict(val)
            k += 1
            stack.append(0)
        else:
            stack[k] += 1


def dpll_xor(n: int, clauses: list[list[int]], eqs: list[tuple[int, int]], led: Ledger):
    """DPLL on clauses (literal codes) plus XOR equations [(var bitmask, rhs)]; returns (sat, model)."""
    from .sat import lit_code

    cls = [list(dict.fromkeys(c)) for c in clauses]
    W: list[list[int]] = [[] for _ in range(2 * n)]
    val = [-1] * n
    trail: list[int] = []
    units: list[int] = []
    occ = [0] * n
    for c in cls:
        led.tick(len(c) + len(c) * len(c))
        if not c:
            return False, None
    for ci, c in enumerate(cls):
        if any((l ^ 1) in c for l in c):
            continue
        for l in c:
            occ[l >> 1] += 1
        if len(c) == 1:
            units.append(c[0])
        else:
            W[c[0]].append(ci)
            W[c[1]].append(ci)
    wx = _words(n)
    for m, _ in eqs:
        led.tick(wx)
        for v in range(n):
            if (m >> v) & 1:
                occ[v] += 1
    order = sorted(range(n), key=lambda v: -occ[v])
    led.tick(max(1, n * max(1, n.bit_length())))
    st = {"unassigned": (1 << n) - 1, "true": 0}

    def value(l: int) -> int:
        v = val[l >> 1]
        return -1 if v < 0 else v ^ (l & 1)

    def assign(l: int) -> None:
        v = l >> 1
        val[v] = 1 ^ (l & 1)
        st["unassigned"] &= ~(1 << v)
        if val[v]:
            st["true"] |= 1 << v
        trail.append(l)
        led.tick()

    def unassign(l: int) -> None:
        v = l >> 1
        val[v] = -1
        st["unassigned"] |= 1 << v
        st["true"] &= ~(1 << v)
        led.tick()

    def xor_propagate() -> int:
        """Eliminate the XOR system restricted to unassigned variables. Returns -1 on conflict, else #units."""
        rows = []
        for m, r in eqs:
            led.tick(2 * wx)
            mu = m & st["unassigned"]
            ru = r ^ (bin(m & st["true"]).count("1") & 1)
            if mu == 0:
                if ru:
                    return -1
                continue
            rows.append([mu, ru])
        # Gauss–Jordan on the reduced rows
        piv_rows = []
        for i in range(len(rows)):
            m, r = rows[i]
            for pm, pr, pb in piv_rows:
                led.tick()
                if m & pb:
                    m ^= pm
                    r ^= pr
                    led.tick(wx)
            if m == 0:
                if r:
                    return -1
                continue
            pb = m & -m
            for j in range(len(piv_rows)):  # keep fully reduced
                led.tick()
                if piv_rows[j][0] & pb:
                    piv_rows[j][0] ^= m
                    piv_rows[j][1] ^= r
                    led.tick(wx)
            piv_rows.append([m, r, pb])
        nunits = 0
        for m, r, _ in piv_rows:
            led.tick()
            if m & (m - 1) == 0:  # single variable left: implied unit
                v = m.bit_length() - 1
                lit = lit_code(v, bool(r))
                if value(lit) == 0:
                    return -1
                if value(lit) < 0:
                    assign(lit)
                    nunits += 1
        return nunits

    qhead = 0

    def propagate() -> bool:
        nonlocal qhead
        while True:
            while qhead < len(trail):
                fl = trail[qhead] ^ 1
                qhead += 1
                ws = W[fl]
                keep: list[int] = []
                idx = 0
                while idx < len(ws):
                    ci = ws[idx]
                    idx += 1
                    led.tick()
                    c = cls[ci]
                    if c[0] == fl:
                        c[0], c[1] = c[1], c[0]
                    if value(c[0]) == 1:
                        keep.append(ci)
                        continue
                    moved = False
                    for k in range(2, len(c)):
                        led.tick()
                        if value(c[k]) != 0:
                            c[1], c[k] = c[k], c[1]
                            W[c[1]].append(ci)
                            moved = True
                            break
                    if moved:
                        continue
                    keep.append(ci)
                    if value(c[0]) == 0:
                        keep.extend(ws[idx:])
                        W[fl] = keep
                        return False
                    assign(c[0])
                W[fl] = keep
            if not eqs:
                return True
            u = xor_propagate()
            if u < 0:
                return False
            if u == 0 and qhead >= len(trail):
                return True

    for u in units:
        vu = value(u)
        if vu == 0:
            return False, None
        if vu < 0:
            assign(u)
    if not propagate():
        return False, None
    stack: list[tuple[int, int, bool, int]] = []
    ptr = 0
    while True:
        while ptr < n and val[order[ptr]] >= 0:
            led.tick()
            ptr += 1
        if ptr == n:
            return True, [v == 1 for v in val]
        var = order[ptr]
        stack.append((len(trail), lit_code(var, True), False, ptr))
        assign(lit_code(var, True))
        ok = propagate()
        while not ok:
            while stack and stack[-1][2]:
                stack.pop()
                led.tick()
            if not stack:
                return False, None
            tl, dl, _, p = stack.pop()
            for l in trail[tl:]:
                unassign(l)
            del trail[tl:]
            qhead = tl
            ptr = min(ptr, p)
            stack.append((tl, dl ^ 1, True, p))
            assign(dl ^ 1)
            ok = propagate()
