"""SWITCH2, step 1. Ten new problems, two textbook methods each, every cost counted in two ways (A, B).
python problems.py OUT.npz      reads installed system files of 8 to 16 KB (never used by FILEWAYS or SWITCH1) once; prints no cost and no winner.
python problems.py OUT.npz more     the extension registered after run 1: 90 new questions per file (another seed), without 'shortest ways', whose race is hardly ever close"""
import os, sys, math, hashlib, heapq, time, bisect, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'SWITCH1'))
from choices import ROOTS, SKIP, FIELD
LO, HI, EACH, PER_EXT, PER_FIELD = 8192, 16384, 30, 150, 420
MORE = sys.argv[2:3] == ['more']; EACH = 90 if MORE else EACH


def merge_cost(a, less=None):
    """bottom-up merge sort: (sorted, tests, moves); with less=... every test is made and paid by itself"""
    runs, t, m = [[x] for x in a], 0, 0
    while len(runs) > 1:
        out = []
        for i in range(0, len(runs) - 1, 2):
            l, r = runs[i], runs[i + 1]; m += len(l) + len(r)
            if less is None: t += len(l) + bisect.bisect_left(r, l[-1]) if l[-1] <= r[-1] else len(r) + bisect.bisect_right(l, r[-1]); o = sorted(l + r)
            else:
                o, p, q = [], 0, 0
                while p < len(l) and q < len(r):
                    b, c = less(r[q], l[p]); t += c
                    if b: o.append(r[q]); q += 1
                    else: o.append(l[p]); p += 1
                o += l[p:] + r[q:]
            out.append(o)
        runs = out + (runs[-1:] if len(runs) % 2 else [])
    return (runs[0] if runs else []), t, m
def letters(x, y):                                         # is x < y, and letters looked at
    for i in range(len(x)):
        if x[i] != y[i]: return x[i] < y[i], i + 1
    return False, len(x)
def binary(s, x):                                          # lower bound; one test per halving
    lo, hi, c = 0, len(s), 0
    while lo < hi:
        m = (lo + hi) // 2; c += 1
        if s[m] < x: lo = m + 1
        else: hi = m
    return lo, c
def binary_word(s, x):
    lo, hi, c = 0, len(s), 0
    while lo < hi:
        m = (lo + hi) // 2; b, k = letters(s[m], x); c += k
        if s[m] == x: return m, c
        if b: lo = m + 1
        else: hi = m
    return -1, c
def huffman(cnt):
    if len(cnt) == 1: return cnt[0]
    h, t = list(cnt), 0; heapq.heapify(h)
    while len(h) > 1: x = heapq.heappop(h) + heapq.heappop(h); t += x; heapq.heappush(h, x)
    return t
def karatsuba(a, b, memo={}):                              # digit products, digit additions; lopsided numbers are cut into pieces of the shorter length
    a, b = max(a, b), min(a, b)
    if b <= 8: return a * b, 0
    if (a, b) in memo: return memo[a, b]
    if a >= 2 * b: p, s = karatsuba(b, b); q, u = karatsuba(a - b, b); r = p + q, s + u + b
    else:
        h = (a + 1) // 2; z = b - h
        if z <= 0: p, s = karatsuba(h, b); q, u = karatsuba(a - h, b); r = p + q, s + u + b
        else: x, y, w = karatsuba(h, h), karatsuba(a - h, z), karatsuba(h + 1, h + 1); r = x[0] + y[0] + w[0], x[1] + y[1] + w[1] + 2 * h + 4 * h + 2 * h
    memo[a, b] = r; return r
class C:
    n = 0; __slots__ = 'v'
    def __init__(s, v): s.v = v
    def __lt__(s, o): C.n += 1; return s.v < o.v
def paths(n, E):                                           # from a place with a road; array of distances against heap with leftovers
    g = [[] for _ in range(n)]
    for u, v, w in E: g[u].append((v, w))
    d, done, arr, full, rel = {E[0][0]: 0}, set(), 0, 0, 0
    while True:
        o = [(d[v], v) for v in d if v not in done]
        arr += n - len(done) - 1; full += n
        if not o: break
        x, u = min(o); done.add(u)
        for v, w in g[u]:
            rel += 1
            if x + w < d.get(v, 1 << 60): d[v] = x + w
    C.n = 0; h, D, fin, push, rel2 = [C((0, E[0][0]))], {E[0][0]: 0}, set(), 1, 0
    while h:
        x, u = heapq.heappop(h).v
        if u in fin: continue
        fin.add(u)
        for v, w in g[u]:
            rel2 += 1
            if x + w < D.get(v, 1 << 60): D[v] = x + w; push += 1; heapq.heappush(h, C((x + w, v)))
    return d, D, arr + rel, full + rel, C.n + rel2, C.n + rel2 + push


def questions(raw, r):
    """[(problem, (first A, second A, first B, second B), influences)]"""
    U = lambda a, b: int(round(math.exp(r.uniform(math.log(a), math.log(b))))); cut = lambda n: (lambda o: raw[o:o + n])(int(r.integers(0, len(raw) - n + 1))); two = lambda n: np.frombuffer(cut(2 * n), '<u2').astype(int); out = []
    top = lambda z: max(np.bincount(np.frombuffer(bytes(z), np.uint8))) / len(z)
    p, q, s, t = (U(4, 40) for _ in range(4)); A, B = np.frombuffer(cut(p * q), np.uint8).reshape(p, q).astype(int), np.frombuffer(cut(q * s), np.uint8).reshape(q, s).astype(int); z = lambda M: int(np.count_nonzero(M))
    out.append(('three tables', (p * q * s + p * s * t, q * s * t + p * q * t, z(A) * s + z(A @ B) * t, z(B) * t + z(A) * t), dict(p=p, q=q, r=s, s=t, empty_first=1 - z(A) / A.size, empty_second=1 - z(B) / B.size)))
    n, u, k = U(50, 2000), U(5, 500), U(5, 500); i = two(u) % n; e = np.sort(two(2 * k).reshape(-1, 2) % n, 1); L = int((e[:, 1] - e[:, 0] + 1).sum()); m = int((n - i).sum())
    out.append(('sums of stretches', (u + L, m + 2 * k, 2 * u + L, n + 2 * m + 2 * k), dict(n=n, changes=u, asked=k, stretch=L / k / n, place=m / u / n)))
    n = U(20, 1500); a = two(n).tolist(); seen, w = {}, None
    for j, x in enumerate(a):
        if x in seen: w = j * (j - 1) // 2 + seen[x] + 1; break
        seen[x] = j
    b, c, m = merge_cost(a); scan = next((j for j in range(1, n) if b[j] == b[j - 1]), n - 1); by = np.array(a, '<u2').tobytes()
    out.append(('first repeat', (w or n * (n - 1) // 2, c + scan, w or n * (n - 1) // 2, c + scan + m), dict(n=n, letters=len(set(by)), commonest=top(by), span=max(a) - min(a) + 1)))
    x, y = U(8, 300), U(8, 300); g, h = karatsuba(x, y); out.append(('long numbers', (x * y, g + h, 2 * x * y, 2 * g + h), dict(a=x, b=y)))
    n, k = U(50, 3000), U(2, 200); a = two(n).tolist(); keys = [a[int(j)] for j in r.integers(0, n, k // 2)] + two(k - k // 2).tolist(); at = {}
    for j, x in enumerate(a): at.setdefault(x, j + 1)
    lin = sum(at.get(x, n) for x in keys); b, c, m = merge_cost(a); c += sum(binary(b, x)[1] + 1 for x in keys)
    out.append(('many lookups', (lin, c, lin, c + m), dict(n=n, asked=k, distinct=len(at) / n, commonest=top(np.array(a, '<u2').tobytes()))))
    n = U(20, 1000); z = np.bincount(np.frombuffer(cut(n), np.uint8)); z = z[z > 0].tolist(); f = n * max(1, math.ceil(math.log2(len(z)))) + 8 * len(z); h = huffman(z)
    out.append(('code a text', (f, h + 16 * len(z), f, h + 12 * len(z)), dict(n=n, letters=len(z), commonest=max(z) / n, singles=z.count(1) / len(z))))
    L, w, k = U(2, 16), U(20, 400), U(5, 400); raww = cut(L * w); W = [raww[j * L:j * L + L] for j in range(w)]; keys = [W[int(j)] for j in r.integers(0, w, k)]; b, c, m = merge_cost(W, letters); memo = {x: binary_word(b, x)[1] for x in set(keys)}; c += sum(memo[x] for x in keys); nodes = len({x[:j] for x in W for j in range(1, L + 1)})
    out.append(('word list', ((w + k) * L, c, (w + k) * L + nodes, c + m), dict(length=L, words=w, asked=k, letters=len(set(raww)), firsts=len({x[0] for x in W}), commonest=top(raww))))
    n = U(200, 3000); z = cut(n); fix, mv, F, M, moved = [], [], 0, 0, 0
    for x in z:
        if x in fix: F += fix.index(x) + 1; j = mv.index(x); M += j + 1; moved += j > 0; mv.insert(0, mv.pop(j))
        else: F += len(fix); M += len(mv); moved += len(mv) > 0; fix.append(x); mv.insert(0, x)
    out.append(('list that reorders', (F, M, F, M + moved), dict(n=n, letters=len(fix), commonest=top(z), again=float(np.mean(np.diff(np.frombuffer(z, np.uint8).astype(int)) == 0)))))
    n = U(16, 1000); z = bytearray(cut(n)); z[0] |= 128; ones = int(np.unpackbits(np.frombuffer(bytes(z), np.uint8)).sum()); nz = n - z.count(0); sq = 8 * n - 1
    out.append(('powers', (sq + ones - 1, 254 + sq - 7 + nz - 1, .8 * sq + ones - 1, 254 + .8 * (sq - 7) + nz - 1), dict(n=n, ones=ones / 8 / n, not_zero=nz / n)))
    if MORE: return out
    n = U(10, 150); m = U(2 * n, max(2 * n + 1, min(3000, n * n // 3))); ww = cut(m); E = [(int(a), int(b), int(c) + 1) for (a, b), c in zip(r.integers(0, n, (m, 2)), ww)]; d, D, a1, a2, h1, h2 = paths(n, E); assert d == D
    out.append(('shortest ways', (a1, h1, a2, h2), dict(places=n, roads=m, commonest=top(ww), mean_length=sum(ww) / m)))
    return out


def pieces(raw):                                           # every 16-byte window by a rolling hash, one in sixteen kept
    v = np.zeros(len(raw) - 15, np.uint64); a = np.frombuffer(raw, np.uint8).astype(np.uint64)
    for i in range(16): v = v * np.uint64(1099511628211) + a[i:i + len(v)] + np.uint64(1)
    v ^= v >> np.uint64(29); return set(v[v % np.uint64(16) == 0].tolist())
def one(a):
    f, half, p = a
    try: raw = open(p, 'rb').read()
    except OSError: return None
    if not LO <= len(raw) < HI: return None
    h = hashlib.sha256(raw).hexdigest(); r = np.random.default_rng(int(h[12:24] if MORE else h[:12], 16)); return f, half, pieces(raw), [q for _ in range(EACH) for q in questions(raw, r)]


if __name__ == '__main__':
    t0 = time.time(); L = {}
    for R in ROOTS:
        for d, ds, fs in os.walk(R):
            if any(s in d.lower() for s in SKIP): ds[:] = []; continue
            for f in fs:
                e = os.path.splitext(f)[1].lower()
                if e in FIELD: h = hashlib.sha256(('2' + f.lower()).encode()).hexdigest(); L.setdefault((FIELD[e], int(h, 16) % 2), []).append((h, e, os.path.join(d, f)))
    jobs = []
    for (f, half), ps in sorted(L.items()):
        n = {}; k = 0
        for h, e, p in sorted(ps):
            try: ok = LO <= os.path.getsize(p) < HI
            except OSError: continue
            if ok and n.get(e, 0) < PER_EXT and k < PER_FIELD: n[e] = n.get(e, 0) + 1; k += 1; jobs.append((f, half, p))
    with Pool(8) as P: res = [x for x in P.imap(one, jobs, 4) if x]
    known, kept, rows, i = set(), {}, [], 0
    for f, half, w, q in sorted(res, key=lambda x: x[1]):  # practice first; a file sharing over 30% of its windows with files kept before is left out
        if len(w) < 20 or len(w & known) > .3 * len(w): continue
        known |= w; kept[f, half] = kept.get((f, half), 0) + 1; i += 1; rows += [(i, half, f, *x) for x in q]
    out = {}
    for pr in dict.fromkeys(x[3] for x in rows):
        R = [x for x in rows if x[3] == pr]; out[pr + '|file'] = [x[0] for x in R]; out[pr + '|half'] = [x[1] for x in R]; out[pr + '|field'] = [x[2] for x in R]; out[pr + '|cost'] = np.array([x[4] for x in R], float); out[pr + '|names'] = list(R[0][5]); out[pr + '|x'] = np.array([list(x[5].values()) for x in R], float)
    np.savez_compressed(sys.argv[1], **out); print('files looked at', len(res), 'kept', kept, 'questions', len(rows), f'{time.time() - t0:.0f} s')
