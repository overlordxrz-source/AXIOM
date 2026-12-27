"""Own check of Astra's roadmap of 27 December, written from the text of appendices B, C and D (her sixcheck.py was read beforehand, nothing of it is used).   python3 check_roadmap.py"""
import itertools as I, numpy as np, time; from functools import lru_cache; from collections import Counter; from scipy.optimize import linprog
def feasible(names, trip): n = len(names); at = names.index; return [s for s in I.product((0, 1), repeat=n) if all(s[at(u)] == (1 if s[at(v)] == 0 and s[at(w)] == 0 else 0) for u, v, w in trip)]
def costs(R):
    """total number of questions over all settings of R: fixed list, order with stopping, order that also skips what already follows, free choice"""
    n = len(R[0]); N = len(R); full = frozenset(range(N)); col = [frozenset(i for i in full if R[i][q]) for q in range(n)]
    def cut(parts, q): return tuple(p for a in parts for p in (a & col[q], a - col[q]) if p)
    @lru_cache(None)
    def free(a): return 0 if len(a) < 2 else len(a) + min(free(a & col[q]) + free(a - col[q]) for q in range(n) if 0 < len(a & col[q]) < len(a))
    best = {}
    def walk(left, parts):                                  # parts depend only on the set of questions asked
        k = left
        if k in best: return best[k]
        if all(len(p) < 2 for p in parts): best[k] = (0, 0, 0); return best[k]
        o = []
        for q in left: d, s, t = walk(left - {q}, cut(parts, q)); o.append((1 + d, s + sum(len(p) for p in parts if len(p) > 1), t + sum(len(p) for p in parts if 0 < len(p & col[q]) < len(p))))
        best[k] = tuple(min(x[i] for x in o) for i in range(3)); return best[k]
    d, s, t = walk(frozenset(range(n)), (full,)); return d*N, s, t, free(full)
splits = lambda R: len({frozenset((frozenset(i for i in range(4) if R[i][q]), frozenset(i for i in range(4) if not R[i][q]))) for q in range(len(R[0])) if sum(r[q] for r in R) == 2})
print("C, D. the two puzzles; costs as averages: fixed list, order with stopping, order that skips what already follows, free choice")
for name, L, t in (("I, five questions", "abcde", "abc abd bae cae"), ("II, five questions", "abcde", "ebc ebd bea bad"), ("I, six questions", "abcdef", "abc abd bae cae fad"), ("II, six questions", "abcdef", "ebc ebd bea bad fbc")):
    R = feasible(L, t.split()); S = set(R); op = dict(smaller=(2, min), larger=(2, max), majority=(3, lambda *v: int(sum(v) > 1)), sums=(3, lambda *v: sum(v) % 2)); print(f"   {name:20s}", ["".join(map(str, r)) for r in R], "yes", [sum(c) for c in zip(*R)], "ones", sorted(map(sum, R)), "different even splits", splits(R), "costs", [x/len(R) for x in costs(R)], "kept by", [k for k, (m, f) in op.items() if all(tuple(f(*c) for c in zip(*q)) in S for q in I.product(R, repeat=m))], "in conditions", sorted(Counter("".join(t.split())).values()))
print("C. the table for four settings, every set of four different strings"); T = Counter()
for n in (3, 4, 5):
    for R in I.combinations(list(I.product((0, 1), repeat=n)), 4): T[n, min(splits(R), 2), tuple(x/4 for x in costs(R))] += 1
for k, v in sorted(T.items()): print("   questions", k[0], "| even splits", "2 or 3" if k[1] == 2 else k[1], "| costs", k[2], "|", v, "sets")
print("B. two problems, mismatch at most 1: largest possible error on readings that are all zero, by linear programs")
def rows(r):
    v = 2*r + 3; Q = []; tgt = []; off = []
    for t in (0, 1):                                        # variables of a problem: x, a, b, y1..yr-1, z1..zr-1 (last ones follow from the two sums)
        b = t*(2*r + 1); w = 2*(2*r + 1); e = lambda **k: None; u = np.eye(w); x, a, bb = u[b], u[b + 1], u[b + 2]; y = [u[b + 3 + j] for j in range(r - 1)]; z = [u[b + 3 + r - 1 + j] for j in range(r - 1)]; y.append(x + bb - sum(y, np.zeros(w))); z.append(x + a - sum(z, np.zeros(w))); Q += y + [a + sum((j + 1)*c for j, c in enumerate(y))] + z + [bb + sum((j + 1)*c for j, c in enumerate(z))]; tgt.append(x); off += [a, bb]
    return np.array(Q), tgt, np.array([off[0] - off[2], off[1] - off[3]])
def worst(Q, tgt, G, S):
    m = 0
    for x in tgt:
        p = linprog(-x, A_ub=np.vstack([G, -G]), b_ub=np.ones(4), A_eq=Q[list(S)] if S else None, b_eq=np.zeros(len(S)) if S else None, bounds=(None, None), method="highs")
        if p.status == 3 or p.status == 4 or p.fun is None: return np.inf
        m = max(m, -p.fun)
    return round(m, 6)
for r, sizes in ((2, range(4, 13)), (3, (7, 8, 13, 14))):
    Q, tgt, G = rows(r); a = time.time()
    for k in sizes: W = Counter(min(worst(Q, tgt, G, S), 99) for S in I.combinations(range(len(Q)), k)); lo = min(W); print(f"   r = {r}, {k} of {len(Q)} readings: smallest worst error {lo if lo < 99 else 'unbounded'} ({W[lo]} of {sum(W.values())} choices)", round(time.time() - a), "s", flush=True)
