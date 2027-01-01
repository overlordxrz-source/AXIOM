"""THINKPRICE: read the three tables (full price), work all terms out in the head on h families of 6 assignments (p per step and per look), drop every term that agrees with no other, then let a rule choose among the rest; all finds are proved and paid as in PROPOSE2.
think.py first last procs  -> one line per world: S, then for each h: head steps, and the bill with rule S and with the plain rule 'still open / work left'"""
import sys, json, pathlib; ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path[:0] = [str(ROOT / "experiments/PROPOSE2"), str(ROOT / "experiments/PROPOSE2/rules")]
from simple3 import *
RULE_S = FOUND3['halves, operations, drawers + dry spell']; PLAIN = best([], False, None, .2); HS = (1, 2, 3, 4, 6, 10)
SMALL = [t for t in MAIN if 1 <= SIZE[t] <= 2]
def head(w, seed):  # rounds of thinking; after each: which terms still agree with another one, and what it has cost
    m = round(w.N ** (1 / 3)); r = np.random.default_rng([11, seed]); X = w.V[:3].astype(int); key = (X[0] * m + X[1]) * m + X[2]; at = np.argsort(key); trip = [q for q in product(range(m), repeat=3) if q[0] < q[1] < q[2]]; r.shuffle(trip); loose = [q for q in product(range(m), repeat=3) if len(set(q)) == 2 and q[0] == q[1]]; r.shuffle(loose)
    fam = []  # a family = an assignment in all namings; all letters different first (4 to 20 of them), then two equal
    for q in trip + loose: fam.append(sorted({int(at[(a * m + b) * m + c]) for a, b, c in permutations([int(x) for x in q])}))
    live = np.ones(T, bool); cls = np.zeros(T, int); steps = 0; out = {}
    for h in range(1, HS[-1] + 1):
        if h <= len(fam):
            a = fam[h - 1]; need = {int(t) for t in MAIN if live[t] and SIZE[t] > 0} | {int(t) for t in SMALL}; steps += len(need) * (len(a) + 1)  # one operation for each assignment, one look
            code = np.column_stack([cls, w.V[:, a]]); _, inv, n = np.unique(code[live], axis=0, return_inverse=True, return_counts=True); inv = inv.ravel(); i = np.flatnonzero(live); cls[i] = inv; live[i[n[inv] == 1]] = False
        if h in HS: out[h] = (steps, live.copy())
    return out
def only(rule, live):
    def order(w, r):
        for t in rule(w, r):
            if live[t]: yield t
    return order
def one(s):
    w = Mended(s); d = dict(seed=s, tables=3 * round(w.N ** (1 / 3)) ** 2, S=float(bill_m(w, RULE_S))); H = head(w, s); _, n = np.unique(w.true, return_counts=True); real = n[w.true] > 1
    for h, (st, live) in H.items(): assert live[real].all(); d[h] = [st, int(live[MAIN].sum()), int(real[MAIN].sum()), float(bill_m(w, only(RULE_S, live))), float(bill_m(w, only(PLAIN, live)))]
    return d
if __name__ == "__main__":
    a, b, k = map(int, sys.argv[1:4])
    with Pool(k) as P:
        for d in P.imap(one, range(a, b), 1): print(json.dumps(d), flush=True)
