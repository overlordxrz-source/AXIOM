"""'Told' ceiling for X7: how many group tables are consistent with the givens when the solver is TOLD that
the table is a relabelled copy of a reference group O?  Exact, by backtracking over labellings
sigma: labels -> elements of O with sigma(x)*sigma(y) = sigma(z) for every given cell (x, y) -> z.
Each consistent sigma gives the table T'[x][y] = sigma^-1(sigma(x) sigma(y)); sigma and a.sigma give the same
table for every automorphism a of O, so #tables = #sigma / |Aut(O)|.  We count sigma up to a cap and report
'unique' (#sigma == |Aut(O)|), 'multiple', or 'none'."""
import numpy as np


def automorphism_count(O):
    """|Aut(O)| by brute force over images of a generating pair (exact for 2-generated groups)."""
    n = len(O)
    e = next(a for a in range(n) if all(O[a][x] == x for x in range(n)))
    gens = two_generators(O, e)
    cnt = 0
    for u in range(n):
        for v in range(n):
            phi = extend_hom(O, e, gens, (u, v))
            if phi is not None and len(set(phi)) == n:
                cnt += 1
    return cnt


def closure(O, e, gens):
    seen = {e}; frontier = [e]
    while frontier:
        x = frontier.pop()
        for g in gens:
            y = O[x][g]
            if y not in seen:
                seen.add(y); frontier.append(y)
    return seen


def two_generators(O, e):
    n = len(O)
    for a in range(n):
        for b in range(a + 1, n):
            if len(closure(O, e, [a, b])) == n:
                return (a, b)
    raise ValueError('not 2-generated')


def extend_hom(O, e, gens, imgs):
    """Extend g_i -> imgs_i to a map phi on O by BFS words; return phi if it is a homomorphism, else None."""
    n = len(O)
    phi = [-1] * n; phi[e] = e
    order = [e]
    for x in order:
        for g, h in zip(gens, imgs):
            y = O[x][g]; v = O[phi[x]][h]
            if phi[y] == -1:
                phi[y] = v; order.append(y)
            elif phi[y] != v:
                return None
    for a in range(n):
        for b in range(n):
            if phi[O[a][b]] != O[phi[a]][phi[b]]:
                return None
    return phi


def count_sigma(G, O, cap):
    """Number of labellings sigma consistent with the givens G (-1 = unknown), up to cap."""
    n = len(O)
    cells = [(int(x), int(y), int(G[x, y])) for x, y in np.argwhere(G >= 0)]
    by_label = [[] for _ in range(n)]
    for c in cells:
        for l in set(c):
            by_label[l].append(c)
    # order labels by number of givens they appear in (most constrained first)
    order = sorted(range(n), key=lambda l: -len(by_label[l]))
    sigma = [-1] * n; used = [False] * n
    count = [0]

    def consistent(l):
        for x, y, z in by_label[l]:
            sx, sy, sz = sigma[x], sigma[y], sigma[z]
            if sx >= 0 and sy >= 0:
                p = O[sx][sy]
                if sz >= 0 and sz != p:
                    return False
            # injectivity is enforced by `used`
        return True

    def propagate(stack):
        """Force sigma(z) from sigma(x), sigma(y), and sigma(y) from sigma(x), sigma(z), etc."""
        changed = True
        while changed:
            changed = False
            for x, y, z in cells:
                sx, sy, sz = sigma[x], sigma[y], sigma[z]
                tgt = None
                if sx >= 0 and sy >= 0 and sz < 0:
                    tgt, val = z, O[sx][sy]
                elif sx >= 0 and sz >= 0 and sy < 0:
                    tgt, val = y, LEFTDIV[sx][sz]
                elif sy >= 0 and sz >= 0 and sx < 0:
                    tgt, val = x, RIGHTDIV[sz][sy]
                elif sx >= 0 and sy >= 0 and sz >= 0:
                    if O[sx][sy] != sz:
                        return False
                    continue
                if tgt is not None:
                    if used[val] and sigma[tgt] != val:
                        return False
                    sigma[tgt] = val; used[val] = True; stack.append(tgt); changed = True
        return True

    LEFTDIV = [[next(c for c in range(n) if O[a][c] == b) for b in range(n)] for a in range(n)]   # a*c = b
    RIGHTDIV = [[next(c for c in range(n) if O[c][b] == a) for b in range(n)] for a in range(n)]  # c*b = a

    def rec(i):
        if count[0] >= cap:
            return
        while i < n and sigma[order[i]] >= 0:
            i += 1
        if i == n:
            count[0] += 1
            return
        l = order[i]
        for v in range(n):
            if used[v]:
                continue
            sigma[l] = v; used[v] = True
            stack = [l]
            if consistent(l) and propagate(stack):
                rec(i + 1)
            for t in stack:
                used[sigma[t]] = False; sigma[t] = -1
            if count[0] >= cap:
                return

    rec(0)
    return count[0]


def told_status(G, O, aut=None):
    aut = aut or automorphism_count(O)
    c = count_sigma(G, O, cap=2 * aut)
    if c == 0:
        return 'none', c
    if c % aut:
        raise AssertionError(f'sigma count {c} not a multiple of |Aut| {aut}')
    return ('unique' if c == aut else 'multiple'), c


def told_table(G, O):
    """One table consistent with the givens under 'isomorphic to O' (None if none): first sigma found."""
    n = len(O)
    found = []
    import numpy as _np
    # reuse count_sigma's search by a cap of 1 and capture sigma via a wrapper
    cells = [(int(x), int(y), int(G[x, y])) for x, y in _np.argwhere(G >= 0)]
    sigma = [-1] * n; used = [False] * n
    def ok():
        return all(O[sigma[x]][sigma[y]] == sigma[z] for x, y, z in cells
                   if sigma[x] >= 0 and sigma[y] >= 0 and sigma[z] >= 0)
    order = sorted(range(n), key=lambda l: -sum(l in c for c in cells))
    def rec(i):
        if found:
            return
        if i == n:
            found.append(list(sigma)); return
        l = order[i]
        for v in range(n):
            if not used[v]:
                sigma[l] = v; used[v] = True
                if ok():
                    rec(i + 1)
                sigma[l] = -1; used[v] = False
                if found:
                    return
    rec(0)
    if not found:
        return None
    s = found[0]; inv = {v: k for k, v in enumerate(s)}
    return _np.array([[inv[O[s[x]][s[y]]] for y in range(n)] for x in range(n)])
