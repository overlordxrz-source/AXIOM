"""Are the counts right? Random numbers only, no real file, no comparison between methods."""
import random, numpy as np, time, problems as C
random.seed(5); r = np.random.default_rng(5)
def slow_merge(a):
    runs, t = [[x] for x in a], 0
    while len(runs) > 1:
        o = []
        for i in range(0, len(runs) - 1, 2):
            l, q, z = runs[i][:], runs[i + 1][:], []
            while l and q: t += 1; z.append(q.pop(0) if q[0] < l[0] else l.pop(0))
            o.append(z + l + q)
        runs = o + (runs[-1:] if len(runs) % 2 else [])
    return runs[0], t
for _ in range(400):
    a = [random.randrange(random.choice((3, 50, 9999))) for _ in range(random.randrange(1, 90))]; s, t, m = C.merge_cost(a); assert (s, t) == slow_merge(a) and s == sorted(a)
    s2, t2, m2 = C.merge_cost(a, lambda x, y: (x < y, 1)); assert (s2, t2, m2) == (s, t, m); x = random.choice(a + [-1, 10**5]); import bisect; assert C.binary(s, x)[0] == bisect.bisect_left(s, x)
def mul(a, b):                                             # Karatsuba by hand on digit lists, products counted
    if len(a) < len(b): a, b = b, a
    val = lambda d: sum(x << (8 * i) for i, x in enumerate(d))
    if len(b) <= 8: mul.n += len(a) * len(b); return val(a) * val(b)
    if len(a) >= 2 * len(b): return mul(a[:len(b)], b) + (mul(a[len(b):], b) << 8 * len(b))
    h = (len(a) + 1) // 2
    if len(b) <= h: return mul(a[:h], b) + (mul(a[h:], b) << 8 * h)
    dig = lambda v: [v >> (8 * i) & 255 for i in range(h + 1)]; x, y = mul(a[:h], b[:h]), mul(a[h:], b[h:]); return x + (y << 16 * h) + ((mul(dig(val(a[:h]) + val(a[h:])), dig(val(b[:h]) + val(b[h:]))) - x - y) << 8 * h)
for _ in range(300):
    a, b = [[random.randrange(256) for _ in range(random.randrange(1, 120))] for _ in 'ab']; mul.n = 0; v = lambda d: sum(x << (8 * i) for i, x in enumerate(d)); assert mul(a, b) == v(a) * v(b); assert mul.n == C.karatsuba(len(a), len(b))[0], (len(a), len(b))
assert C.huffman([1, 1, 2, 4]) == 14 and C.huffman([5]) == 5
W = [bytes(random.choices(b'abc', k=4)) for _ in range(60)]; s = C.merge_cost(W, C.letters)[0]; assert s == sorted(W) and all(s[C.binary_word(s, w)[0]] == w for w in W)
e = random.getrandbits(800) | 1 << 799; z = e.to_bytes(100, 'big'); x, n = 7, 0; y = x                       # powers: both methods done for real
for b in bin(e)[3:]:
    y = y * y % 1000003; n += 1
    if b == '1': y = y * x % 1000003; n += 1
T, n2 = [1, x], 0
for _ in range(254): T.append(T[-1] * x % 1000003); n2 += 1
w = T[z[0]]
for b in z[1:]:
    for _ in range(8): w = w * w % 1000003; n2 += 1
    if b: w = w * T[b] % 1000003; n2 += 1
assert w == y == pow(x, e, 1000003) and n == 799 + bin(e).count('1') - 1 and n2 == 254 + 792 + (100 - z.count(0)) - 1
t = time.time()
for i in range(40):
    raw = r.integers(0, random.choice((4, 40, 256)), 9000, dtype=np.uint8).tobytes(); Q = C.questions(raw, r); assert len(Q) == 10 and all(min(c) > 0 and np.isfinite(list(f.values())).all() for _, c, f in Q)
print('all counts right;', f'{(time.time() - t) / 40 * 1000:.0f} ms for one question of each problem')
