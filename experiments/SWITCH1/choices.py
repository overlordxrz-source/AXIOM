"""SWITCH1, step 1. Seven everyday problems, each with several textbook methods, on inputs cut from small installed system files. Every cost is an exact count of steps.
python choices.py practice|test OUT.npz    practice = files whose name hash is even, test = odd. Only counts and simple descriptions are kept."""
import os, sys, math, hashlib, heapq, time, bisect, numpy as np
from multiprocessing import Pool
PY = os.path.dirname(sys.executable); W = os.environ.get('SystemRoot', r'C:\Windows')
ROOTS = [W + '\\' + d for d in ('System32', 'Fonts', 'Media', 'INF', 'Cursors', 'Globalization', 'Help', 'SystemResources', 'IME', 'InputMethod', 'Microsoft.NET', 'PolicyDefinitions', 'schemas')] + [PY]
SKIP = ('\\config', '\\logfiles', '\\winevt', '\\sru', '\\spool', '\\tasks', '\\driverstore')
FIELD = {**{e: 'code' for e in ('.py', '.h', '.c', '.pyi', '.js', '.psm1', '.ps1')}, **{e: 'text' for e in ('.txt', '.html', '.xml', '.json', '.inf', '.adml', '.admx', '.xsd', '.rst')}, **{e: 'binary' for e in ('.dll', '.exe', '.sys', '.nls', '.ttf', '.fon', '.ico', '.cur', '.wav', '.pyc', '.mui', '.cat')}}
FILES = 260                                                # per field and half; forty questions of every problem per file
lg = lambda x: math.log2(max(x, 1))


def merge(a):
    if len(a) < 2: return a, 0
    m = len(a) // 2; (l, c), (r, d) = merge(a[:m]), merge(a[m:]); o, e = zip2(l, r); return o, c + d + e
def zip2(l, r):
    i = j = c = 0; o = []
    while i < len(l) and j < len(r):
        c += 1
        if r[j] < l[i]: o.append(r[j]); j += 1
        else: o.append(l[i]); i += 1
    return o + l[i:] + r[j:], c
def natural(a):
    runs, c = [[a[0]]], len(a) - 1
    for x in a[1:]:
        if x >= runs[-1][-1]: runs[-1].append(x)
        else: runs.append([x])
    while len(runs) > 1:
        n = []
        for i in range(0, len(runs) - 1, 2): o, e = zip2(runs[i], runs[i + 1]); n.append(o); c += e
        runs = n + (runs[-1:] if len(runs) % 2 else [])
    return c
def insertion(a):
    s, c = [], 0
    for x in a: p = bisect.bisect_right(s, x); c += len(s) - p + (p > 0); s.insert(p, x)
    return c
class K:                                                   # a number that counts how often it is compared
    n = 0; __slots__ = 'v'
    def __init__(s, v): s.v = v
    def __lt__(s, o): K.n += 1; return s.v < o.v
def heap(a, k=None):
    K.n = 0; h = [K(x) for x in a]
    if k is None:
        heapq.heapify(h)
        while h: heapq.heappop(h)
    else: heapq.nsmallest(k, h)
    return K.n
def quick(a, k=None):
    c, st = 0, [(a, k)]
    while st:
        b, q = st.pop()
        if len(b) < 2: continue
        p = sorted((b[0], b[len(b) // 2], b[-1]))[1]; c += 3 + len(b); l, r = [x for x in b if x < p], [x for x in b if x > p]; e = len(b) - len(l) - len(r)
        if q is None: st += [(l, None), (r, None)]
        elif q < len(l): st.append((l, q))
        elif q >= len(l) + e: st.append((r, q - len(l) - e))
    return c
def naive(t, p):
    c = 0
    for i in range(len(t) - len(p) + 1):
        j = 0
        while j < len(p):
            c += 1
            if t[i + j] != p[j]: break
            j += 1
        if j == len(p): break
    return c
def kmp(t, p):
    f, k, c = [0] * len(p), 0, 0
    for i in range(1, len(p)):
        while True:
            c += 1
            if p[i] == p[k]: k += 1; break
            if k == 0: break
            k = f[k - 1]
        f[i] = k
    k = 0
    for x in t:
        while True:
            c += 1
            if x == p[k]: k += 1; break
            if k == 0: break
            k = f[k - 1]
        if k == len(p): break
    return c
def horspool(t, p):
    m = len(p); sh = {x: m - 1 - i for i, x in enumerate(p[:-1])}; c, i = m, 0
    while i <= len(t) - m:
        j = m - 1
        while j >= 0:
            c += 1
            if t[i + j] != p[j]: break
            j -= 1
        if j < 0: break
        c += 1; i += sh.get(t[i + m - 1], m)
    return c
def lookups(s, b):
    c = 0
    for x in s:
        lo, hi = 0, len(b)
        while lo < hi:
            m = (lo + hi) // 2; c += 1
            if b[m] < x: lo = m + 1
            else: hi = m
    return c
def gallop(s, b):
    c = p = 0
    for x in s:
        st = 1
        while p + st < len(b) and b[p + st] < x: c += 1; st *= 2
        c += 1; lo, hi = p, min(p + st + 1, len(b))
        while lo < hi:
            m = (lo + hi) // 2; c += 1
            if b[m] < x: lo = m + 1
            else: hi = m
        p = lo
    return c
def myers(a, b):
    n, m, v, c = len(a), len(b), {1: 0}, 0
    for d in range(n + m + 1):
        for k in range(-d, d + 1, 2):
            c += 1; x = v[k + 1] if k == -d or (k != d and v[k - 1] < v[k + 1]) else v[k - 1] + 1
            while x < n and x - k < m and a[x] == b[x - k]: x += 1; c += 1
            v[k] = x
            if x >= n and x - k >= m: return c


def questions(raw, r):
    """[(problem, costs by method, features)]; features can be seen without running a method"""
    U = lambda a, b: int(round(math.exp(r.uniform(math.log(a), math.log(b))))); cut = lambda n: (lambda o: raw[o:o + n])(int(r.integers(0, len(raw) - n + 1))); out = []
    up = lambda a: float(np.mean(np.diff(np.frombuffer(bytes(a), np.uint8).astype(int)) >= 0)); top = lambda a: max(np.bincount(np.frombuffer(bytes(a), np.uint8))) / len(a)
    a = list(cut(U(8, 400))); n = len(a); common = dict(n=n, distinct=len(set(a)), ascending=up(a), commonest=top(a), span=max(a) - min(a) + 1)
    out.append(('sort', dict(insertion=insertion(a), merge=merge(a)[1], natural=natural(a), quick=quick(a), heap=heap(a), counting=2 * n + common['span']), common))
    k = min(n, U(1, max(n, 2))); out.append(('smallest k', dict(sort=merge(a)[1], heap=heap(a, k), split=quick(a, k - 1), scan=sum(n - 1 - i for i in range(k))), {**common, 'k': k}))
    t = cut(U(200, 4000)); m = U(2, 24); p = cut(m) if r.random() < .5 else (lambda o: t[o:o + m])(int(r.integers(0, len(t) - m + 1))); q = lambda x: t.count(bytes([x])) / len(t)
    out.append(('find text', dict(naive=naive(t, p), prefix=kmp(t, p), skip=horspool(t, p)), dict(m=m, n=len(t), first=q(p[0]), last=q(p[-1]), second=q(p[1]), alphabet=len(set(t)), distinct=len(set(p)) / m)))
    s, b = [sorted({int.from_bytes(z[i:i + 3], 'big') for i in range(len(z) - 2)}) for z in (cut(U(12, 1500)), cut(U(12, 1500)))]; s, b = sorted((s, b), key=len)
    out.append(('common part', dict(side_by_side=zip2(s, b)[1], lookups=lookups(s, b), gallop=gallop(s, b)), dict(small=len(s), big=len(b), spread_small=s[-1] - s[0], spread_big=b[-1] - b[0])))
    z = cut(U(50, 3000)); w = sorted({z[i:i + 5] for i in range(0, len(z) - 4, 5)}); x = w[int(r.integers(len(w)))][:int(r.integers(1, 6))]; lv = [sorted({y[:i] for y in w}) for i in range(6)]; pre = sorted(y for l in lv for y in l); L = len(x)
    out.append(('find in tree', dict(level_by_level=sum(len(l) for l in lv[:L]) + bisect.bisect_right(lv[L], x), deep_first=bisect.bisect_right(pre, x), deepening=sum(sum(len(l) for l in lv[:i + 1]) for i in range(L)) + bisect.bisect_right(sorted(y for l in lv[:L + 1] for y in l), x)), dict(depth=L, words=len(w), first=x[0], branches=len(lv[1]), nodes=len(pre))))
    nn = U(10, 120); o = int(r.integers(0, len(raw) - 3 * nn)); g = raw[o:o + nn]; e = int(r.integers(0, nn + 1)); h = raw[o + e:o + e + max(5, int(nn * r.uniform(.4, 1.6)))]; cnt = {c: h.count(bytes([c])) for c in set(g)}; hits = sum(cnt[c] for c in g)
    out.append(('compare', dict(table=len(g) * len(h), greedy=myers(g, h), matches=int(hits * (1 + lg(len(g)))) + len(g) + len(h)), dict(n=len(g), m=len(h), alphabet=len(set(g)), shared=len(set(g) & set(h)) / len(set(g) | set(h)), commonest=top(g))))
    z = np.frombuffer(cut(U(256, 8000)), np.uint8); v = np.bincount(z, minlength=256).argsort()[::-1][int(r.integers(0, 6))]; pos = np.flatnonzero(z == v if r.random() < .5 else z < v)
    if len(pos) > 1:
        gap = np.diff(np.r_[-1, pos]); runs = 1 + int((np.diff(pos) > 1).sum()); out.append(('store a set', dict(bitmap=len(z), listing=13 * len(pos), runs=26 * runs, gaps=int((2 * np.floor(np.log2(gap)) + 1).sum())), dict(universe=len(z), members=len(pos), density=len(pos) / len(z), sticks=float(np.mean(np.diff(pos) == 1)))))
    return out


def one(a):
    f, p = a
    try: raw = open(p, 'rb').read()
    except OSError: return None
    if len(raw) < 16384: return None
    h = hashlib.sha256(raw).hexdigest(); r = np.random.default_rng(int(h[:12], 16)); return f, h, [q for _ in range(40) for q in questions(raw, r)]


if __name__ == '__main__':
    t0 = time.time(); half = dict(practice=0, test=1)[sys.argv[1]]; L = {f: [] for f in ('code', 'text', 'binary')}
    for R in ROOTS:
        for d, ds, fs in os.walk(R):
            if any(s in d.lower() for s in SKIP): ds[:] = []; continue
            for f in fs:
                e = os.path.splitext(f)[1].lower(); h = hashlib.sha256(f.lower().encode()).hexdigest()
                if e in FIELD and int(h, 16) % 2 == half: L[FIELD[e]].append((h, e, os.path.join(d, f)))
    jobs = []
    for f, ps in L.items():
        n = {}; k = 0
        for h, e, p in sorted(ps):
            try: ok = 16384 <= os.path.getsize(p) < 65536       # FILEWAYS used only files of 64 KB and more
            except OSError: continue
            if ok and n.get(e, 0) < 90: n[e] = n.get(e, 0) + 1; jobs.append((f, p)); k += 1
            if k == FILES * 5 // 4: break
    with Pool(8) as P: res = [x for x in P.imap(one, jobs, 4) if x]
    seen, n, rows = set(), {}, []
    for f, h, q in res:
        if h in seen or n.get(f, 0) >= FILES: continue
        seen.add(h); n[f] = n.get(f, 0) + 1; rows += [(len(seen), f, *x) for x in q]
    out = {}
    for pr in dict.fromkeys(x[2] for x in rows):
        R = [x for x in rows if x[2] == pr]; out[pr + '|file'] = [x[0] for x in R]; out[pr + '|field'] = [x[1] for x in R]; out[pr + '|ways'] = list(R[0][3]); out[pr + '|cost'] = np.array([list(x[3].values()) for x in R], float); out[pr + '|names'] = list(R[0][4]); out[pr + '|x'] = np.array([list(x[4].values()) for x in R], float)
    np.savez_compressed(sys.argv[2], **out); print(n, 'questions', len(rows), f'{time.time() - t0:.0f} s')
