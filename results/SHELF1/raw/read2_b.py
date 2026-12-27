import sys, json, os, random, heapq, bisect, time
from collections import deque
import numpy as np

R = np.random.default_rng(12345)
random.seed(98765)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'read2_b.json')

def chains(step, M, T, burn):
    """run M parallel chains; step() returns per-chain quantity of the day"""
    for _ in range(burn): step()
    acc = np.zeros(M)
    for _ in range(T): acc += step()
    m = acc / T
    return m.mean(), m.std() / np.sqrt(M)

# ---- shelf life, 3 days
def shelf(daily, demand, order, M=20000, T=3000):
    A = [np.zeros(M), np.zeros(M)]  # age1, age2 at the start of the morning (before delivery)
    def step():
        s = [np.full(M, float(daily)), A[0], A[1]]  # age 0,1,2
        d = demand(M)
        for i in order:
            u = np.minimum(s[i], d); s[i] = s[i] - u; d = d - u
        A[0], A[1] = s[0], s[1]
        return s[2]
    return chains(step, M, T, 100)

def q45(): return shelf(24, lambda M: R.random(M) * 48, [0, 1, 2])
def q116(): return shelf(34, lambda M: (R.random(M) < 1/3) * 102.0, [2, 1, 0])
def q182(): return shelf(36, lambda M: (R.random(M) < .5) * 72.0, [2, 1, 0])

# ---- reorder
def reorder(start, demand, Q, trigger, M=20000, T=5000):
    S = np.full(M, float(start)); due = np.zeros(M, int)  # due = mornings until arrival, 0 = none
    def step():
        arr = due == 1
        S[arr] += Q
        due[due > 0] -= 1
        d = demand(M)
        u = np.minimum(S, d); S[:] = S - u
        o = trigger(S) & (due == 0)
        due[o] = 3
        return d - u
    return chains(step, M, T, 500)

def q12(): return reorder(96, lambda M: (R.random(M) < .25) * 96.0, 96, lambda S: S < 48)
def q73(): return reorder(208, lambda M: R.random(M) * 104, 208, lambda S: S < 104)
def q81(): return reorder(216, lambda M: R.random(M) * 108, 216, lambda S: S <= 0)

# ---- stores with exponential inflow
def q66():
    M = 20000; x = np.zeros(M)
    def step():
        y = x + R.exponential(12, M); lost = np.maximum(y - 24, 0); x[:] = np.minimum(y, 24) * .25
        return lost
    return chains(step, M, 4000, 100)

def tank(cap, mean, M=20000, T=5000):
    x = np.zeros(M)
    def step():
        y = x + R.exponential(mean, M); lost = np.maximum(y - cap, 0)
        x[:] = np.maximum(np.minimum(y, cap) - mean, 0)
        return lost
    return chains(step, M, T, 500)
def q109(): return tank(144, 36)
def q131(): return tank(152, 76)

def q141():
    M = 20000; x = np.zeros(M)
    def step():
        y = x + R.exponential(24, M); lost = np.maximum(y - 48, 0); y = np.minimum(y, 48)
        x[:] = np.where(y >= 24, y - 24, y)
        return lost
    return chains(step, M, 5000, 500)

def stats(v):
    v = np.asarray(v, float); return v.mean(), v.std() / np.sqrt(len(v))

# ---- rings
def q56(reps=600, n=4440):
    res = []
    for _ in range(reps):
        order = list(range(n)); random.shuffle(order)
        a = [0] * n
        for i in order:
            if not (a[i-1] and a[(i+1) % n]): a[i] = 1
        x = np.array(a)
        res.append(int((np.roll(x, 1) ^ np.roll(x, -1)).sum()))
    return stats(res)

def q184(reps=400, n=7080):
    res = []
    for _ in range(reps):
        order = list(range(n)); random.shuffle(order)
        a = [0] * n
        for i in order:
            if not a[i-1] and not a[(i+1) % n]: a[i] = 1
        x = np.array(a)
        nb = np.roll(x, 1) + np.roll(x, -1)
        res.append(int((x | ((x == 0) & (nb == 1))).sum()))
    return stats(res)

# ---- staking
def stake(start, frac, p, hi, lo, M=4000000):
    x = np.full(M, float(start)); live = np.ones(M, bool)
    for _ in range(20):
        s = x * frac
        x = np.where(live, np.where(R.random(M) < p, x + s, x - s), x)
        live &= (x < hi) & (x > lo)
    return stats(x)
def q60(): return stake(18, .5, .4, 36, 4.5)
def q188(): return stake(38, .25, .6, 76, 9.5)

# ---- merging groups
def q62(M=4000, N=1680, target=1120):
    s = np.full(M, N, float); g = N
    while g > target:
        two = s * (s - 1); one = 2 * s * (g - s)
        s -= np.where(R.random(M) * (two + one) < two, 2, 1)
        g -= 1
    return stats(s)

def q136(M=4000, N=2640, target=1320):
    s = np.full(M, N, float); g = N
    while g > target:
        tot = g * (g - 1)
        r = R.random(M) * tot
        two = s * (s - 1); one = 2 * s * (g - s)
        s -= np.where(r < two, 2, np.where(r < two + one, 1, 0))
        g -= 1
    return stats(s)

def q107(M=4000, N=2760, target=1380):
    n1 = np.full(M, float(N)); n2 = np.zeros(M); g = N
    while g > target:
        a = n1 * (n1 - 1) / 2; b = n1 * n2
        assert (a + b > 0).all()
        c = R.random(M) * (a + b) < a
        n1 -= np.where(c, 2, 1); n2 += np.where(c, 1, -1)
        g -= 1
    return stats(n1)

# ---- rumours
def q87(M=4000, N=3480, k=174):
    u = np.full(M, N - k, float); a0 = np.full(M, float(k)); a1 = np.zeros(M)
    while True:
        live = (a0 + a1) > 0
        if not live.any(): break
        new = live & (R.random(M) * N < u)
        old = live & ~new
        first = R.random(M) * (a0 + a1) < a0
        u -= new
        a0 += new.astype(float) - (old & first)
        a1 += (old & first).astype(float) - (old & ~first)
    return stats(u)

def q97(M=4000, N=2040, k=102):
    u = np.full(M, N - k, float); a = np.full(M, float(k))
    while (a > 0).any():
        live = a > 0
        new = live & (R.random(M) * N < u)
        u -= new
        a += np.where(live, np.where(new, 1, -1), 0)
    return stats(u)

def q106(M=4000, N=2760, k=138):
    u = np.full(M, N - k, float); a0 = np.full(M, float(k)); a1 = np.zeros(M)
    while True:
        live = (a0 + a1) > 0
        if not live.any(): break
        new = live & (R.random(M) * N < u)
        old = live & ~new
        first = R.random(M) * (a0 + a1) < a0
        sp = new & (R.random(M) < .25)
        u -= new
        a0 += sp.astype(float) - (old & first)
        a1 += (old & first).astype(float) - (old & ~first)
    return stats(u)

def q137(M=4000, N=2760, k=138):
    u = (N - k - R.binomial(N - k, 1/6, M)).astype(float); a = np.full(M, float(k))
    while (a > 0).any():
        live = a > 0
        new = live & (R.random(M) * N < u)
        u -= new
        a += np.where(live, np.where(new, 1, -1), 0)
    return stats(u)

# ---- cutting
def cut(L, stop, mode, M=4000000):
    x = np.full(M, float(L)); idx = np.arange(M)
    while idx.size:
        c = R.random((2, idx.size))
        lo = np.minimum(c[0], c[1]); hi = np.maximum(c[0], c[1])
        p = np.stack([lo, hi - lo, 1 - hi])
        if mode == 'long': f = p.max(0)
        else: f = p.sum(0) - p.max(0) - p.min(0)
        x[idx] *= f
        idx = idx[x[idx] > stop]
    return stats(x)
def q103(): return cut(88, 44, 'long')
def q111(): return cut(32, 32/6, 'long')
def q159(): return cut(46, 23, 'mid')
def q171(): return cut(32, 32/6, 'mid')

# ---- covers / boards / frames
def rsa(L, w, gap, tries, reps):
    res = []; need = w + gap
    for _ in range(reps):
        pos = []
        for _ in range(tries):
            x = random.random() * (L - w)
            i = bisect.bisect_left(pos, x)
            if i > 0 and x - pos[i-1] < need: continue
            if i < len(pos) and pos[i] - x < need: continue
            pos.insert(i, x)
        res.append(len(pos) * w)
    return stats(res)
def q113(): return rsa(38400, 96, 96, 1200, 1500)
def q146(): return rsa(24800, 62, 0, 1200, 1500)

def q143(reps=1500, L=38400, w=96):
    res = []
    for _ in range(reps):
        pos = []
        for _ in range(1200):
            x = random.random() * (L - w)
            i = bisect.bisect_right(pos, x - w)
            j = bisect.bisect_left(pos, x + w)
            pos[i:j] = [x]
        res.append(len(pos) * w)
    return stats(res)

# ---- queues
def queue(mean, cap, service, balk=None, n=3000000, batches=30):
    out = []
    for b in range(batches):
        dq = deque(); t = 0.0; tot = 0.0; c = 0
        ex = R.exponential(mean, n // batches).tolist()
        for k, e in enumerate(ex):
            t += e
            while dq and dq[0] <= t: dq.popleft()
            m = len(dq)
            if cap is not None and m >= cap: continue
            if balk is not None and m > 0 and random.random() < balk: continue
            d = (dq[-1] if dq else t) + service(m)
            dq.append(d)
            if k >= 1000: tot += d - t; c += 1
        out.append(tot / c)
    return stats(out)
def q117(): return queue(38, 6, lambda m: 76 if m == 0 else 38)
def q121(): return queue(8, 3, lambda m: 16 if m == 0 else 8)
def q126(): return queue(24, 3, lambda m: 24 if m == 0 else 12)
def q165(): return queue(16, None, lambda m: 16, balk=.5, n=9000000)

# ---- walks
def walk(pturn, secs, tow=0.0, M=1000000):
    x = np.zeros(M, int); f = np.where(R.random(M) < .5, 1, -1); moves = np.zeros(M)
    idx = np.arange(M)
    while idx.size:
        n = idx.size
        ff = np.where(R.random(n) < pturn, -f[idx], f[idx]); f[idx] = ff
        xx = x[idx] + ff; moves[idx] += 1
        if tow: xx[R.random(n) < tow] = 0
        x[idx] = xx
        idx = idx[np.abs(xx) < 6]
    return stats(moves * secs)
def q122(): return walk(.25, 6, .1)
def q175(): return walk(.75, 24)
def q178(): return walk(.25, 12)

def q158(M=20000000):
    a = R.random(M) * 52; b = R.random(M) * 52; c = R.random(M) * 52
    return stats(np.where(b > a, b, c))

ids = [45,12,56,60,62,66,73,81,87,97,103,106,107,109,111,113,116,117,121,122,126,131,136,137,141,143,146,158,159,165,171,175,178,182,184,188]
if __name__ == '__main__':
    part = int(sys.argv[1])
    res = json.load(open(OUT)) if os.path.exists(OUT) else []
    for i in ids[12*part:12*part+12]:
        t = time.time()
        v, se = globals()['q%d' % i]()
        print(i, v, se, 'rel', se / abs(v) if v else None, 'sec', round(time.time() - t, 1), flush=True)
        res = [r for r in res if r['id'] != i] + [{'id': i, 'value': round(float(v), 5), 'open': ''}]
    json.dump(res, open(OUT, 'w'), indent=1)
    print('saved', len(res))
