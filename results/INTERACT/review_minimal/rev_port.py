"""Limits question, settled for Astra's example? A look (supports in m unknowns) SHOWS WHICH PLANS ANSWER q if for every set S of
readings: q in span(S)  <=>  nu(S + q) = nu(S)   (the generic prediction of the look). Search all support patterns of readings
and q in m = 3, 4, 5 unknowns (q's support pinned to {0..s-1}). Mode 'all': every S; mode 'triples': only |S| = 3 (cheapest plans).
Positive control: Astra's six plus G = e4, question e4 (port = sets containing G): a pattern must be found, while no pattern shows
every dependency. Also: q = (1,2,4) lies in no plane spanned by readings, so its port is 'rank 3' (the bases of M(K4))."""
import itertools, sys
from rev23 import rank_q, nu_bf, patterns, matroid

def port_patterns(R, q, m, mode, limit=1):
    k = len(R); n = len(q)
    answers = {S: rank_q([R[i] for i in S] + [q]) == rank_q([R[i] for i in S] or [[0] * n]) for t in range(0, k + 1) for S in itertools.combinations(range(k), t)}
    tests = [S for S in answers if (mode == "all" or len(S) == 3)]
    order = [0, 1, 2] + list(range(3, k)) if k >= 3 else list(range(k))
    pos = {v: i for i, v in enumerate(order)}
    by_last = {v: [S for S in tests if S and max(pos[u] for u in S) == pos[v]] for v in order}
    subs = [frozenset(s) for t in range(1, m + 1) for s in itertools.combinations(range(m), t)]
    found = []
    for t in range(1, m + 1):
        Q = frozenset(range(t)); Sp = {}
        if mode == "all" and answers[()]: continue
        def go(i):
            if len(found) >= limit: return
            if i == k: found.append((Q, dict(Sp))); return
            v = order[i]
            for s in subs:
                Sp[v] = s
                if all((nu_bf([Sp[u] for u in S] + [Q]) == nu_bf([Sp[u] for u in S])) == answers[S] for S in by_last[v]): go(i + 1)
                del Sp[v]
        go(0)
    return found

if __name__ == "__main__":
    R6 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 1, 1)]; q = (1, 2, 4)
    planes = [S for S in itertools.combinations(range(6), 2) if rank_q([R6[i] for i in S] + [q]) == 2]
    print("pairs of readings whose plane contains q:", planes, "| sets answering q are exactly the sets of rank 3:",
          all((rank_q([R6[i] for i in S] + [q]) == rank_q([R6[i] for i in S])) == (rank_q([R6[i] for i in S]) == 3) for t in range(1, 7) for S in itertools.combinations(range(6), t)), flush=True)
    for m in (3, 4, 5):
        for mode in ("triples", "all"):
            print("Astra q=(1,2,4) m=%d mode=%-7s patterns showing the port: %d" % (m, mode, len(port_patterns(R6, q, m, mode))), flush=True)
    R7 = [tuple(list(v) + [0]) for v in R6] + [(0, 0, 0, 1)]; q7 = (0, 0, 0, 1)
    f = port_patterns(R7, q7, 4, "all")
    print("control (Astra's six + G = e4, q = e4) m=4: port shown by a pattern:", bool(f), f[0] if f else None, flush=True)
    print("control: patterns showing EVERY dependency of the same seven readings in m=4:", patterns(matroid(R7), 7, 4, list(range(7))), flush=True)
    # changed menu F = (3,1,1): its look in the basis (c, a, b - c) of line-plane normals
    Rc = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (3, 1, 1)]
    W = [(v[2], v[0], v[1] - v[2]) for v in Rc]; M = matroid(Rc)
    S = [frozenset(i for i, x in enumerate(w) if x) for w in W]
    print("changed menu: dependent triples", sorted(X for X in M if len(X) == 3 and M[X] == 2), "| in basis (c, a, b-c) rank = nu for all 63 sets:",
          all(M[X] == nu_bf([S[i] for i in X]) for X in M if X), flush=True)
