"""THINKPRICE, rehearsal: read the three tables (full price); run rule S once in the head (every step and look costs p) where two terms count as equal when they agree on the first K assignments;
then pay in full, in the same order, only for the terms that gave something in the head; if that does not reach 95%, go on with rule S. All connections that count are proved and paid.
rehearse.py first last procs"""
import sys; sys.argv, A_ = sys.argv[:1], sys.argv[1:]
from think import *
class Short(Mended):  # the same world seen through its first K assignments only
    def __init__(w, s, extra):
        super().__init__(s); full = w.N; w.K = full if extra is None else min(full, int(w.up[min(full, w.M + extra)]))
        w.V = w.V[:, :w.K]; w.N = w.K; w.up = np.minimum(w.up[:w.K + 1], w.K); w.M = min(w.M, w.K)
EXTRA = (0, 6, 12, 24, 48, None)
def one(s):
    w = Mended(s); S = float(bill_m(w, RULE_S)); d = dict(seed=s, tables=3 * round(w.N ** (1 / 3)) ** 2, S=S)
    for e in EXTRA:
        h = Short(s, e); h.goal = w.goal; log = []; hb = bill_m(h, RULE_S, note=lambda t, g, c: log.append((t, g))); hb = h.bill
        good = {x for l in h.laws for x in l}; good |= {int(NAMES[j, t]) for t in good for j in range(6)}; keep = [t for t, g in log if t in good]; n = [0]
        def order(v, r):
            for t in keep: n[0] += 1; yield t
            n.append(1)
            yield from RULE_S(v, r)
        b = float(bill_m(w, order)); false = sum(w.true[x] != w.true[y] for x, y in h.laws); d[str(e)] = [int(hb), b, len(h.laws), int(false), len(n) - 1]
    return d
if __name__ == "__main__":
    a, b, k = map(int, A_)
    with Pool(k) as P:
        for d in P.imap(one, range(a, b), 1): print(json.dumps(d), flush=True)
