"""SKIP1, part 1.  A question can be skipped when its answer already follows.  Cheap test: assume the opposite and follow single conditions until nothing changes or one breaks.
For every one of the rules on three yes/no things: does the cheap test see EVERY skip?  A miss is a network, some known answers and a thing whose answer follows although the test does not see it.
python3 witness.py PART PARTS"""
import itertools as I, random, sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "look")); from three import W, T
def follow(R, net, val):
    """val: list with 0, 1 or None; single conditions only.  Returns (still possible, number of conditions looked at)"""
    val = val[:]; seen = 0; go = True
    while go:
        go = False
        for t in net:
            seen += 1; ok = [r for r in R if all(val[v] is None or val[v] == r[i] for i, v in enumerate(t))]
            ok = [r for r in ok if all(r[i] == r[j] for i in range(3) for j in range(i) if t[i] == t[j])]
            if not ok: return False, seen, val
            for i, v in enumerate(t):
                if val[v] is None and len({r[i] for r in ok}) == 1: val[v] = ok[0][i]; go = True
    return True, seen, val
def settings(R, net, n): S = set(R); return [s for s in I.product((0, 1), repeat=n) if all(tuple(s[v] for v in t) in S for t in net)]
def miss(R, net, n, known, sol):
    """a thing whose answer follows from the known ones, unseen by the cheap test"""
    s = [x for x in sol if all(x[k] == v for k, v in known.items())]
    if not s: return None
    base = [known.get(i) for i in range(n)]
    for q in range(n):
        if q in known or len({x[q] for x in s}) == 2: continue
        v = base[:]; v[q] = 1 - s[0][q]
        if follow(R, net, v)[0]: return q
if __name__ == "__main__":
    part, parts = map(int, sys.argv[1:3]); rules = [R for R in W if 1 <= len(R) <= 7][part::parts]; r = random.Random(part); a = time.time(); good = {}; bad = {}
    for R in rules:
        cheap = bool(W[R] & {"smaller", "larger", "majority"}); found = None; tries = 0
        while tries < (400 if cheap else 60000) and not found:
            tries += 1; n = r.choice((3, 4, 5, 6)); net = [tuple(r.sample(range(n), 3)) for _ in range(r.randint(2, 2*n))]; sol = settings(R, net, n)
            if not sol: continue
            x = r.choice(sol); known = {i: x[i] for i in r.sample(range(n), r.randint(0, n - 1))}; q = miss(R, net, n, known, sol)
            if q is not None: found = (n, net, known, q)
        (good if found is None else bad)[R] = (sorted(W[R]), tries, found)
    kept = lambda d, c: sum(bool(W[R] & {"smaller", "larger", "majority"}) == c for R in d); print("part", part, "rules", len(rules), "| kept by smaller, larger or majority: no miss", kept(good, True), "miss", kept(bad, True), "| the others: no miss found", kept(good, False), "miss", kept(bad, False), "|", round(time.time() - a), "s")
    for R, (w, t, f) in good.items():
        if not W[R] & {"smaller", "larger", "majority"}: print("   no miss in", t, "networks:", ["".join(map(str, x)) for x in R], w)
