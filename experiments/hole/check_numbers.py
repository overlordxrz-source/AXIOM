"""My own programs for the twelve missing rules, written from the sentences in holes0/1.json, sharing no code with holes0/1.py. Prints every number beside theirs.
Different routes where there is one: news by its differential equation, walk and fund exactly, cut, offers and land by numpy."""
import json, os, random, heapq, sys, numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../results/HOLE1/"); H = {h["kind"]: h for t in (0, 1) for h in json.load(open(R + f"holes{t}.json"))}
g = np.random.default_rng(20261227); rnd = random.Random(5)
def row(v, c):
    p, = c.values(); n = 400000; s = np.zeros(n + 2, int); w = g.random(n + 2) < p                      # one very long row, ends empty
    for i in (g.permutation(n) + 1).tolist():
        if w[i] and not s[i-1] and not s[i+1]: s[i] = 1
    s = s.tolist()
    if v == "one after another":
        for i in range(1, n + 1):
            if not s[i] and s[i-1] + s[i+1] == 1: s[i] = 1
        return sum(s)/n
    s = np.array(s)
    while True:
        a = (s[1:-1] == 0) & (s[:-2] + s[2:] == 1); s[1:-1][a] = 1
        if v == "once, together" or not a.any(): return s.sum()/n
def queue(v, c):
    gap, most, first = c.values(); N = 1500000; a = np.cumsum(g.exponential(gap, N)).tolist()
    if v == "waits outside":
        e = 0; tot = 0
        for t in a: e = e + 1 if e > t else t + first; tot += e - t
        return tot/N
    if v == "goes for good":
        out = []; tot = n = 0
        for t in a:
            out = [x for x in out if x > t]
            if len(out) < most: out.append(out[-1] + 1 if out else t + first); tot += out[-1] - t; n += 1
        return tot/n
    h = [(t, t) for t in a]; out = []; tot = n = 0                                                      # a sorted list is a heap
    while h:
        t, b = heapq.heappop(h); out = [x for x in out if x > t]
        if len(out) < most: out.append(out[-1] + 1 if out else t + first); tot += out[-1] - b; n += 1
        else: heapq.heappush(h, (t + 5, b))
    return tot/n
def cut(v, c):
    lim, n = c["longest piece allowed, in S"], c["cuts made at the same time"]; x = np.ones(2000000); res = np.zeros(len(x)); go = np.arange(len(x))
    while len(go):
        u = np.sort(np.concatenate([np.zeros((len(go), 1)), g.random((len(go), n)), np.ones((len(go), 1))], 1), 1); d = np.sort(np.diff(u, axis=1), 1)*x[go][:, None]; ok = d[:, -1] <= lim
        res[go[ok]] = d[ok, -1]
        if v == "trimmed": res[go[~ok]] = lim; break
        if v == "next longest": res[go[~ok]] = d[~ok, -2]; break
        x[go[~ok]] = d[~ok, -1]; go = go[~ok]
    return res.mean()
def merge(v, c):
    f, = c.values(); n = 6000; tot = []
    for _ in range(30):
        G = [1]*n; who = None
        if v == "two persons meet":
            up = list(range(n)); size = [1]*n
            def top(i):
                while up[i] != i: i = up[i]
                return i
            k = n
            while k > f*n:
                a, b = top(rnd.randrange(n)), top(rnd.randrange(n))
                if a != b:
                    if size[a] < size[b]: a, b = b, a
                    up[b] = a; size[a] += size[b]; k -= 1
            tot.append(sum(up[i] == i and size[i] == 1 for i in range(n))/n); continue
        while len(G) > f*n:
            if v == "smallest first": i = G.index(1)
            else: i = rnd.randrange(len(G))
            a = G[i]; G[i] = G[-1]; G.pop(); j = rnd.randrange(len(G)); G[j] += a
        tot.append(G.count(1)/n)
    return np.mean(tot)
def news(v, c):
    y, q = c.values(); x = 1 - y; h = 1e-4                                                             # shares: x has not heard, y tells; one step is one turning-to per teller
    def d(x, y): back = {"the teller stops": 1 - x, "both stop": 1 - x + y, "only a silent one stops him": 1 - x - y}[v]; return -x, q*x - back   # both divided by y
    while y > 0:
        a = d(x, y); b = d(x + h/2*a[0], y + h/2*a[1]); x += h*b[0]; y += h*b[1]
    return x
def stock(v, c):
    D = c["days until a lot is thrown away"]; L = [0.]*D; w = 0; N = 600000                             # L[0] the oldest
    for z in g.uniform(0, 2, N).tolist():
        w += L.pop(0); L.append(1.)
        if v == "the same share of every lot": s = sum(L); k = max(0, 1 - z/s); L = [a*k for a in L]
        else:
            for i in (range(D) if v == "oldest first" else reversed(range(D))): t = min(z, L[i]); L[i] -= t; z -= t
    return w/N
def order(v, c):
    st, q, lag, top, low = c["start"], c["amount ordered"], c["days until delivery"], c["wanted per day, at most"], c["order when below"]; N = 2000000; due = -1; m = 0; o = 0; h = st
    for t, z in enumerate(g.uniform(0, top, N).tolist()):
        if t == due: h += q; due = -1; k = min(o, h); o -= k; h -= k
        if z <= h: h -= z
        else:
            if v == "all or nothing": m += z
            else:
                m += z - h
                if v == "rest is owed": o += z - h
                h = 0
        if h < low and due < 0: due = t + lag
    return m/N
def land(v, c):
    tot = []
    for _ in range(300):
        L, n = c["strip"], c["pieces"]; X = []
        for x in g.uniform(0, L - 1, n).tolist():
            hit = [y for y in X if abs(y - x) < 1] if v != "lies on top" else []
            if not hit: X.append(x)
            elif v == "takes the place": X = [y for y in X if abs(y - x) >= 1] + [x]
            elif v == "rolls off" and len(hit) == 1:
                z = hit[0] + (1 if x > hit[0] else -1)
                if 0 <= z <= L - 1 and all(y is hit[0] or abs(y - z) >= 1 for y in X if y != hit[0]): X.append(z)
        X.sort(); tot.append(1 + sum(min(1, b - a) for a, b in zip(X, X[1:])))
    return np.mean(tot)
def walk(v, c):
    A, tu, b = c.values(); st = {}; todo = [(0, 1, 0)]; E = []                                          # (place, direction, place of last turn); by symmetry the first direction does not matter
    st[todo[0]] = 0
    for s in todo:
        x, d, m = s; out = []
        for p, d2, m2 in ((1 - tu, d, m), (tu, -d, x)):
            y = x + d2; back = {"to the start": (0, d2, 0), "one step back": (x, d2, m2), "to the last turn": (m2, d2, m2)}[v]
            out.append((p*b, back)); out.append((p*(1 - b), (y, d2, m2) if abs(y) < A else None))
        for p, z in out:
            if z is not None and z not in st: st[z] = len(st); todo.append(z)
            if z is not None: E.append((st[s], st[z], p))
    M = np.eye(len(st))
    for i, j, p in E: M[i, j] -= p
    return np.linalg.solve(M, np.ones(len(st)))[0]
def fund(v, c):
    f, n, p, lo, hi = c["first put at risk"], c["rounds at most"], c["chance to gain as much again"], c["over when down to"], c["over when it has reached"]; now = {(1.0, f): 1.0}; res = 0
    for k in range(n):
        new = {}
        for (x, b), w in now.items():
            b = min(b, x)
            for won, pr in ((True, p), (False, 1 - p)):
                y = x + b if won else x - b
                if y >= hi or y <= lo or k == n - 1: res += w*pr*y; continue
                nb = {"half of what is there": y/2, "always the same": f, "double after a loss": f if won else 2*b, "double after a gain": 2*b if won else f}[v]
                q = (round(y, 12), round(nb, 12)); new[q] = new.get(q, 0) + w*pr
        now = new
    return res
def tank(v, c):
    inn, room, use = c["comes in per day, on average"], c["room"], c["used per day"]; N = 2000000; h = m = 0
    for z in g.exponential(inn, N).tolist():
        if h + z > room:
            if v == "runs over": m += h + z - room; h = room
            elif v == "turned away": m += z
            else: m += h + z; h = 0
        else: h += z
        h = max(0, h - use)
    return m/N
def offers(v, c):
    a, n = c.values(); N = 2000000; best = g.random((N, a)).max(1); L = g.random((N, n)); up = L > best[:, None]; any_ = up.any(1); first = L[np.arange(N), up.argmax(1)]
    return np.where(any_, first, {"the last": L[:, -1], "best of the later ones": L.max(1), "nothing": np.zeros(N)}[v]).mean()
F = dict(row=row, queue=queue, cut=cut, merge=merge, news=news, stock=stock, order=order, land=land, walk=walk, fund=fund, tank=tank, offers=offers); bad = 0; good = 0
gap = lambda x: min(abs(a - b)/max(a, b) for i, a in enumerate(x) for b in x[:i])
for k in sys.argv[1:] or H:
    h = H[k]; O = {s: [F[k](v["name"], h["settings"][s]) for v in h["versions"]] for s in ("observed", "asked")}; T = {s: [h["numbers"][v["name"]][s] for v in h["versions"]] for s in O}
    off = max(abs(a/b - 1) for s in O for a, b in zip(O[s], T[s])); bad += off > .015; ok = gap(O["asked"]) > .10 and gap(O["observed"]) > .05; good += ok
    print(f"{k:7s} largest difference from theirs {off:.2%}{'  <-- LOOK' if off > .015 else ''}; my gaps observed {gap(O['observed']):.1%}, asked {gap(O['asked']):.1%} {'ok' if ok else 'TOO SMALL'} | " + "; ".join(f"{v['name']} {a:.4g} -> {b:.4g}" for v, a, b in zip(h["versions"], O["observed"], O["asked"])), flush=True)
print(f"kinds that pass: {good}; kinds that differ by more than 1.5%: {bad}")
