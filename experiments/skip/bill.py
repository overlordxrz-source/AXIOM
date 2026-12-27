"""SKIP1, part 2: the bill of knowing what can be skipped.
Puzzle: n yes/no things, conditions of ONE kind (a rule on three things), a hidden setting; the things are asked in a fixed order.  Before each question the solver may think; if the answer already follows it is skipped.
Unit of thinking: one look at one condition = 3 (three things read); in elimination: one entry of an equation touched = 1.  A question costs c.
One log per puzzle holds, for every question: does the answer follow, is it seen by FOLLOWING (always kept up to date), by PROBING (assume a value, follow), what the complete SEARCH costs, is it seen by the EQUATIONS hidden in the rule.
python3 bill.py PART PARTS NETS OUT      python3 bill.py check"""
import itertools as I, random, sys, os, time, json, collections as K; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "look")); from three import keeps, OPS, T
CAP = 200000
def orbits():
    """one rule for each class of rules that are the same after changing the order of the three places"""
    seen = set(); out = []
    for m in range(1, 9):
        for R in I.combinations(T, m):
            if R in seen: continue
            for g in I.permutations(range(3)): seen.add(tuple(sorted(tuple(t[i] for i in g) for t in R)))
            out.append(R)
    return out
def table(R):
    """allowed sets of values (1 = only no, 2 = only yes, 3 = both) of three things -> what is left after one look, or None"""
    out = [None]*64
    for d in I.product((1, 2, 3), repeat=3):
        ok = [t for t in R if all(d[i] >> t[i] & 1 for i in range(3))]
        if ok: out[d[0]*16 + d[1]*4 + d[2]] = tuple(sum(1 << v for v in {t[i] for t in ok}) for i in range(3))
    return out
class Net:
    def __init__(s, R, n, net):
        s.n, s.net, s.tab, s.R = n, net, table(R), R; s.at = [[] for _ in range(n)]
        for k, t in enumerate(net):
            for v in t: s.at[v].append(k)
    def follow(s, d, start):
        """d is changed in place; returns (still possible, looks)"""
        q = list(start); inq = set(q); looks = 0
        while q:
            k = q.pop(); inq.discard(k); a, b, c = s.net[k]; looks += 1; new = s.tab[d[a]*16 + d[b]*4 + d[c]]
            if new is None: return False, looks
            for v, w in zip((a, b, c), new):
                if w != d[v]:
                    d[v] = w
                    for j in s.at[v]:
                        if j != k and j not in inq: q.append(j); inq.add(j)
        return True, looks
    def search(s, d, looks=0):
        """is there a setting inside d (already followed)?  returns (yes, no or None at the cap, looks)"""
        o = [v for v in range(s.n) if d[v] == 3]
        if not o: return True, looks
        v = max(o, key=lambda v: sum(1 for k in s.at[v] if min(d[x] for x in s.net[k]) < 3)) # the most tied-up open thing first
        for w in (1, 2):
            e = d[:]; e[v] = w; ok, k = s.follow(e, s.at[v]); looks += k
            if ok:
                ok, looks = s.search(e, looks)
                if ok or ok is None: return ok, looks
            if looks > CAP: return None, looks
        return False, looks
def equations(R):
    """all equations 'sum of some of the three = const' that every allowed combination obeys"""
    return [(m, c) for m in range(1, 8) for c in (0, 1) if all(sum(t[i] for i in range(3) if m >> i & 1) % 2 == c for t in R)]
def eliminate(net, R, n):
    """which things follow by sums from the EARLIER things, whatever the answers: reduce so that every equation is led by its LAST thing.  cost = entries touched"""
    base = []; E = equations(R)
    for m, c in E:                                      # only independent ones
        x = m
        for b in base: x = min(x, x ^ b)
        if x: base.append(x)
    lead = {}; cost = 0
    for t in net:
        for m in base:
            row = {t[i] for i in range(3) if m >> i & 1}; cost += len(row)
            while row:
                l = max(row)
                if l not in lead: lead[l] = row; break
                cost += len(lead[l]); row = row ^ lead[l]
    return set(lead), cost
def play(R, n, m, r):
    """one puzzle -> log"""
    x = [r.randint(0, 1) for _ in range(n)]; S = set(R); net = []; tries = 0
    while len(net) < m:
        t = tuple(r.sample(range(n), 3)); tries += 1
        if tuple(x[v] for v in t) in S: net.append(t)
        elif tries > 200*m + 2000: return None
    N = Net(R, n, net); d = [3]*n; ok, looks = N.follow(d, range(m)); assert ok; led, ecost = eliminate(net, R, n); log = []; pre = looks
    for q in range(n):
        if d[q] < 3: log.append(dict(follows=1, by="follow", up=0, probe=0, search=0, eq=int(q in led))); assert d[q] == 1 << x[q]; continue
        p = 0; dead = None; left = []
        for w in (1, 2):
            e = d[:]; e[q] = w; ok, k = N.follow(e, N.at[q]); p += k
            if not ok: dead = w; break
            left.append(e)
        s = p; by = "probe" if dead else None
        if not dead:
            for w, e in zip((1, 2), left):
                ok, k = N.search(e); s += k
                if ok is None: by = "cap"; break
                if not ok: dead = w; by = "search"; break
        if dead: assert dead != 1 << x[q]
        d[q] = 1 << x[q]; ok, k = N.follow(d, N.at[q]); assert ok
        log.append(dict(follows=int(dead is not None), by=by, up=k, probe=p, search=s, eq=int(q in led)))
        if q in led and by not in ("cap",): assert dead is not None      # sound: what follows by sums does follow
    return dict(pre=pre, ecost=ecost, log=log)
def check():
    """control: 'follows' against the list of all settings, small puzzles, every rule"""
    r = random.Random(5); bad = n_q = f = eqs = 0; aff = 0
    for R in orbits():
        for _ in range(3):
            n = 8; m = r.randint(2, 12); st = r.getstate(); g = play(R, n, m, r)
            if g is None: continue
            r.setstate(st); x = [r.randint(0, 1) for _ in range(n)]; S = set(R); net = []
            while len(net) < m:
                t = tuple(r.sample(range(n), 3))
                if tuple(x[v] for v in t) in S: net.append(t)
            sol = [s for s in I.product((0, 1), repeat=n) if all(tuple(s[v] for v in t) in S for t in net)]
            for q in range(n):
                now = [s for s in sol if s[:q] == tuple(x[:q])]; true = len({s[q] for s in now}) == 1; n_q += 1; f += true; bad += true != bool(g["log"][q]["follows"]); eqs += g["log"][q]["eq"]
                if keeps(R, "sum of three"): aff += true != bool(g["log"][q]["eq"])
    print("control: questions", n_q, "follow", f, "| log differs from the list of all settings:", bad, "| rules kept by sums: equations differ from the list:", aff, "| kinds of rule", len(orbits()))
if __name__ == "__main__":
    if sys.argv[1] == "check": check(); sys.exit()
    part, parts, nets = map(int, sys.argv[1:4]); a = time.time(); out = open(sys.argv[4], "w"); caps = 0
    for i, R in enumerate(orbits()):
        if i % parts != part: continue
        for n in (12, 48, 192):
            for d in (.5, 1, 1.5, 2, 3):
                for z in range(nets if n < 192 else nets//2):
                    g = play(R, n, int(d*n), random.Random(f"{i} {n} {d} {z}"))
                    if g is None: continue
                    caps += sum(x["by"] == "cap" for x in g["log"]); out.write(json.dumps(dict(rule=i, n=n, d=d, z=z, pre=g["pre"], ecost=g["ecost"], log=[(x["follows"], x["by"], x["up"], x["probe"], x["search"], x["eq"]) for x in g["log"]])) + "\n")
    print("part", part, "caps", caps, round(time.time() - a), "s")
