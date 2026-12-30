"""OTHERKIND, the five worlds. Objects are cut from installed files, one object per file; the kind is the file type. Chains are one or two functions.
python worlds.py numbers|deciding|selfcheck      numbers = practice; deciding = lines, bytes, tables, orders"""
import os, sys, re, math, hashlib, html, unicodedata, urllib.parse, time, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', 'SWITCH1')]
TEXT = ('.py', '.h', '.json', '.inf', '.txt', '.html', '.yaml', '.js', '.svg', '.admx'); BYTES = ('.py', '.dll', '.cat', '.png', '.gz', '.fon', '.mui', '.json', '.exe', '.pyc'); EACH = 150


def primes(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def memo(g):
    d = {}
    def h(x):
        if x not in d: d[x] = g(x)
        return d[x]
    return h
big = lambda g: memo(lambda n: g(n) if 0 < n < 10 ** 13 else -1)     # outside that range every function answers -1
pr = memo(primes); prod = math.prod
def steps(n):
    c = 0
    while n != 1 and c < 999: n = n // 2 if n % 2 == 0 else 3 * n + 1; c += 1
    return c + 1
NUMBERS = {k: big(g) for k, g in dict(
    totient=lambda n: prod(p ** (e - 1) * (p - 1) for p, e in pr(n).items()), divisors=lambda n: prod(e + 1 for e in pr(n).values()), sigma=lambda n: prod((p ** (e + 1) - 1) // (p - 1) for p, e in pr(n).items()),
    radical=lambda n: prod(pr(n)), largest_prime=lambda n: max(pr(n), default=1), smallest_prime=lambda n: min(pr(n), default=1), n_primes=lambda n: 1 + sum(pr(n).values()), square_part=lambda n: prod(p ** (e // 2) for p, e in pr(n).items()),
    digit_sum=lambda n: sum(map(int, str(n))), digits=lambda n: len(str(n)), backwards=lambda n: int(str(n)[::-1]), root=math.isqrt, ones=lambda n: bin(n).count('1'), bits=int.bit_length, low_bit=lambda n: n & -n, odd_part=lambda n: n // (n & -n),
    bits_back=lambda n: int(bin(n)[:1:-1], 2), gray=lambda n: n ^ n >> 1, next=lambda n: n + 1, double=lambda n: 2 * n, half_up=lambda n: (n + 1) // 2, mod9=lambda n: n % 9 + 1, gcd12=lambda n: math.gcd(n, 12), triangle=lambda n: n * (n + 1) // 2, steps=steps, digits_sorted=lambda n: int(''.join(sorted(str(n), reverse=True)))).items()}
LINES = dict(lower=str.lower, upper=str.upper, title=str.title, capital=str.capitalize, swap=str.swapcase, fold=str.casefold, strip=str.strip, lstrip=str.lstrip, rstrip=str.rstrip, back=lambda s: s[::-1], sort=lambda s: ''.join(sorted(s)), once=lambda s: ''.join(dict.fromkeys(s)),
    no_space=lambda s: ''.join(s.split()), one_space=lambda s: ' '.join(s.split()), no_digit=lambda s: re.sub(r'\d', '', s), letters=lambda s: ''.join(c for c in s if c.isalpha()), no_punct=lambda s: re.sub(r'[^\w\s]', '', s), first=lambda s: (s.split() or [''])[0], last=lambda s: (s.split() or [''])[-1],
    tabs=str.expandtabs, url=urllib.parse.quote, unurl=urllib.parse.unquote, esc=html.escape, unesc=html.unescape, nfkd=lambda s: unicodedata.normalize('NFKD', s), ascii=lambda s: s.encode('ascii', 'ignore').decode(), dash=lambda s: s.replace('_', '-'), words_back=lambda s: ' '.join(s.split(' ')[::-1]), words_sort=lambda s: ' '.join(sorted(s.split(' '))))
def scan(f):
    def g(a):
        o = list(a[:1])
        for x in a[1:]: o.append(f(o[-1], x))
        return tuple(o)
    return g
def runs(a):
    o = []
    for x in a:
        if o and o[-2] == x: o[-1] += 1
        else: o += [x, 1]
    return tuple(o)
each = lambda f: lambda a: tuple(f(x) for x in a)
LISTS = dict(sort=lambda a: tuple(sorted(a)), down=lambda a: tuple(sorted(a, reverse=True)), back=lambda a: a[::-1], sums=scan(lambda p, x: (p + x) % 256), xors=scan(lambda p, x: p ^ x), high=scan(max), low=scan(min), diff=lambda a: a[:1] + tuple((y - x) % 256 for x, y in zip(a, a[1:])), once=lambda a: tuple(dict.fromkeys(a)), turn=lambda a: a[1:] + a[:1], flip=each(lambda x: 255 - x if x < 256 else x), nib=each(lambda x: x & 15), hi=each(lambda x: x >> 4),
    mirror=each(lambda x: int(f'{x & 255:08b}'[::-1], 2)), gray=each(lambda x: x ^ x >> 1), ranks=lambda a: tuple(sorted(range(len(a)), key=lambda i: a[i])), evens=lambda a: a[::2], runs=runs, double=each(lambda x: 2 * x % 256), signed=each(lambda x: min(x, 256 - x) if x < 256 else x), half=lambda a: a[:(len(a) + 1) // 2], cap=each(lambda x: min(x, 127)), swap=lambda a: tuple(x for i in range(0, len(a), 2) for x in a[i:i + 2][::-1]), count=lambda a: tuple(a.count(x) for x in a), top=lambda a: tuple(max(a) - x for x in a))
def T(f):
    def g(a): return tuple((np.asarray(f(np.array(a, np.int64).reshape(3, 3))) % 256).ravel().tolist())
    return g
full = lambda x: np.full((3, 3), x); det = lambda A: int(A[0, 0] * (A[1, 1] * A[2, 2] - A[1, 2] * A[2, 1]) - A[0, 1] * (A[1, 0] * A[2, 2] - A[1, 2] * A[2, 0]) + A[0, 2] * (A[1, 0] * A[2, 1] - A[1, 1] * A[2, 0]))
TABLES = {k: T(f) for k, f in dict(turn_over=lambda A: A.T, rot=np.rot90, lr=np.fliplr, ud=np.flipud, rows=lambda A: np.sort(A, 1), cols=lambda A: np.sort(A, 0), square=lambda A: A @ A, gram=lambda A: A @ A.T, sym=lambda A: A + A.T, skew=lambda A: A - A.T, upper=np.triu, lower=np.tril, diag=lambda A: np.diag(np.diag(A)), hollow=lambda A: A - np.diag(np.diag(A)), trace=lambda A: full(np.trace(A)), det=lambda A: full(det(A)), row_sum=lambda A: A.sum(1, keepdims=True) + 0 * A, col_sum=lambda A: A.sum(0, keepdims=True) + 0 * A, cum=lambda A: A.cumsum(1), neg=lambda A: -A, had=lambda A: A * A, comm=lambda A: A @ A.T - A.T @ A, top=lambda A: full(A.max()), diffs=lambda A: A - np.roll(A, 1, 1), roll=lambda A: np.roll(A, 1, 0)).items()}
comp = lambda p, q: tuple(p[x] for x in q); N = 8; ID = tuple(range(N)); inv = lambda p: tuple(sorted(ID, key=lambda i: p[i])); rev = lambda p: p[::-1]; com = lambda p: tuple(N - 1 - x for x in p)
def stack(p):
    o, s = [], []
    for x in p:
        while s and s[-1] < x: o.append(s.pop())
        s.append(x)
    return tuple(o + s[::-1])
def bubble(p):
    p = list(p)
    for i in range(N - 1):
        if p[i] > p[i + 1]: p[i], p[i + 1] = p[i + 1], p[i]
    return tuple(p)
def cycles(p):
    seen, o = set(), []
    for i in ID:
        while i not in seen: seen.add(i); o.append(i); i = p[i]
    return tuple(o)
def queue(p):
    q, o = [], []
    for x in p:
        if q and x < q[-1]: o.append(x)
        else: q.append(x)
    return tuple(o + q)
ORDERS = dict(inverse=inv, back=rev, complement=com, square=lambda p: comp(p, p), cube=lambda p: comp(p, comp(p, p)), fourth=lambda p: comp(comp(p, p), comp(p, p)), left=lambda p: p[1:] + p[:1], up=lambda p: tuple((x + 1) % N for x in p), stack=stack, bubble=bubble, cycles=cycles, queue=queue, half1=lambda p: tuple(sorted(p[:4])) + p[4:], half2=lambda p: p[:4] + tuple(sorted(p[4:])), swap=lambda p: (p[1], p[0]) + p[2:], turned=lambda p: rev(com(p)), with_back=lambda p: comp(comp(p, rev(ID)), inv(p)), first_in=lambda p: tuple(sorted(p[:2])) + p[2:], odd_even=lambda p: p[::2] + p[1::2], pairs=lambda p: tuple(x for i in range(0, N, 2) for x in sorted(p[i:i + 2])), min_front=lambda p: (0,) + tuple(x for x in p if x), max_end=lambda p: tuple(x for x in p if x != N - 1) + (N - 1,))
FUN = dict(numbers=NUMBERS, lines=LINES, bytes=LISTS, tables=TABLES, orders=ORDERS)


def cut(world, raw, r):
    if world in ('numbers', 'lines'):
        t = raw.decode('utf-16', 'ignore') if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else raw.decode('utf-8', 'ignore')
        if world == 'numbers': c = [x for x in {int(x) for x in re.findall(r'(?<![\w.])\d{1,9}(?![\w.])', t)} if x > 0]; return sorted(c)[int(r.integers(len(c)))] if c else None
        c = [x[:60] for x in t.splitlines() if len(x.strip()) >= 4]; return c[int(r.integers(len(c)))] if c else None
    n = dict(bytes=12, tables=9, orders=N)[world]
    if len(raw) < n: return None
    o = int(r.integers(0, len(raw) - n + 1)); a = tuple(raw[o:o + n]); return tuple(sorted(range(n), key=lambda i: a[i])) if world == 'orders' else a
def answers(world, obj):
    F = FUN[world]; one = [[f(x) for x in obj] for f in F.values()]; names = list(F) + [f'{g} of {f}' for f in F for g in F]
    return one + [[g(y) for y in row] for row in one for g in F.values()], names
def code(rows):
    d = {}; return np.array([[d.setdefault((j, x), len(d)) for j, x in enumerate(row)] for row in rows], np.int32)
def collect(half):
    from choices import ROOTS, SKIP
    L = {}
    for R in ROOTS:
        for d, ds, fs in os.walk(R):
            if any(s in d.lower() for s in SKIP): ds[:] = []; continue
            for f in fs:
                e = os.path.splitext(f)[1].lower()
                if e in TEXT + BYTES: h = hashlib.sha256(('3' + os.path.join(d, f).lower()).encode()).hexdigest(); int(h, 16) % 3 == half and L.setdefault(e, []).append((h, os.path.join(d, f)))
    return {e: sorted(v) for e, v in L.items()}
def world(a):
    import judge as J
    w, L, shuffle, start = a; r = np.random.default_rng(20261231); obj, kind = [], []
    for e in TEXT if w in ('numbers', 'lines') else BYTES:
        k, seen = [], set()
        for h, p in L.get(e, []):
            try:
                if not 200 <= os.path.getsize(p) < 3e6: continue
                raw = open(p, 'rb').read()
            except OSError: continue
            x = cut(w, raw, np.random.default_rng(int(h[:12], 16)))
            if x is not None and x not in seen: seen.add(x); k.append(x)       # no object twice within a kind
            if len(k) == EACH: break
        if len(k) >= 85: obj += k; kind += [e] * len(k)
    rows, names = answers(w, obj); O = J.classes(code(rows)); kind = np.array(kind); n = {e: int((kind == e).sum()) for e in dict.fromkeys(kind)}
    if shuffle: kind = r.permutation(kind)
    return w, shuffle, n, len(rows), len(O), J.test(O, kind, START=start)


if __name__ == '__main__':
    import judge as J
    t0 = time.time()
    if sys.argv[1] == 'selfcheck':                         # random input only; nothing about kinds or refutations is printed
        r = np.random.default_rng(3)
        for n in list(range(1, 400)) + [10 ** 6 + 3, 720720]:
            f = lambda k: NUMBERS[k](n); d = [i for i in range(1, n + 1) if n % i == 0] if n < 400 else None
            if d: assert (f('divisors'), f('sigma')) == (len(d), sum(d)) and f('totient') == sum(math.gcd(i, n) == 1 for i in range(1, n + 1)) and f('low_bit') * f('odd_part') == n and n % f('square_part') ** 2 == 0
        obj = dict(numbers=[int(x) for x in r.integers(1, 10 ** 9, 40)], lines=[''.join(chr(int(c)) for c in r.integers(32, 400, 30)) for _ in range(40)], bytes=[tuple(r.integers(0, 256, 12).tolist()) for _ in range(40)], tables=[tuple(r.integers(0, 256, 9).tolist()) for _ in range(40)], orders=[tuple(r.permutation(N).tolist()) for _ in range(40)])
        for x in obj['orders']: assert comp(x, inv(x)) == ID and all(sorted(f(x)) == list(ID) for f in ORDERS.values()); assert stack(ID) == ID and bubble(com(ID))[-1] == N - 1
        for a in obj['tables']: A = np.array(a).reshape(3, 3); assert TABLES['det'](a)[0] == round(np.linalg.det(A)) % 256
        for w, o in obj.items(): rows, nm = answers(w, o); assert len(rows) == len(nm) and all(len(x) == 40 for x in rows); print(w, len(FUN[w]), 'functions', len(rows), 'chains: all give an answer')
    else:
        ws, half = (['numbers'], 0) if sys.argv[1] == 'numbers' else (['lines', 'bytes', 'tables', 'orders'], 1); L = collect(half)
        with Pool(6) as P:
            jobs = [(w, L, s, t) for s in (0, 1) for w in ws for t in (J.START, J.LATE)]; res = {(a[0], a[2], a[3]): x for a, x in zip(jobs, P.imap(world, jobs))}
        for s in (0, 1):
            for w in ws:
                a, b = res[w, s, J.START], res[w, s, J.LATE]; J.show(w + (' KINDS SHUFFLED' if s else ''), a[5]); J.show('   after 30', b[5]); print('     worth after 30 against after 5:', J.grows(a[5], b[5])); s or print('     objects', {str(k): v for k, v in a[2].items()}, 'chains', a[3], 'different', a[4])
    print(f'{time.time() - t0:.0f} s')
