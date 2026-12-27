import random, json, bisect, sys
R = random.Random(12345); rnd = R.random

def ring(n, mode, reps):
    tot = 0
    for _ in range(reps):
        o = list(range(n)); R.shuffle(o); c = [0]*n
        for i in o:
            if not (c[i-1] and c[(i+1) % n]): c[i] = 1
        k = 0
        for i in range(n):
            if c[i]:
                nb = c[i-1] + c[(i+1) % n]
                if mode == 'one': k += nb != 1   # s0: those with exactly one neighbour go
                else: k += nb != 0               # s20: isolated ones go
        tot += k
    return tot/reps

def s5(days=4_000_000):
    stock = 88.0; due = None; lost = 0.0
    for t in range(days):
        if due == t: stock += 88; due = None
        d = 44*rnd()
        if d > stock: lost += d - stock; stock = 0.0
        else: stock -= d
        if stock < 44 and due is None: due = t + 6   # ordered evening t, arrives 6th morning after
    return lost/days

def s6(reps=300000):
    tot = 0
    for _ in range(reps):
        h = 1 if rnd() < .5 else -1; x = 0; n = 0
        while -9 < x < 9:
            if rnd() < .25: h = -h
            x += h; n += 1
        tot += n
    return tot/reps*42

def s13(days=4_000_000):
    a = b = 0.0; waste = 0.0   # a = two days old, b = one day old
    for t in range(days):
        c = 16.0; d = 32*rnd()
        u = min(a, d); a -= u; d -= u
        u = min(b, d); b -= u; d -= u
        u = min(c, d); c -= u
        waste += a
        a, b = b, c
    return waste/days

def s16(reps=20000):
    tot = 0
    for _ in range(reps):
        p = [1]*840; m = 840; s = 840
        while m > 420:
            i = int(rnd()*m); j = int(rnd()*(m-1))
            if j >= i: j += 1
            a, b = p[i], p[j]
            if a == 1 or b == 1:
                s -= (a == 1) + (b == 1)
                p[i] = a + b; p[j] = p[m-1]; p.pop(); m -= 1
        tot += s
    return tot/reps

def gamble(start, hi, lo, reps=1_500_000):
    tot = 0.0
    for _ in range(reps):
        m = start
        for r in range(20):
            if rnd() < .6: m += m/2
            else: m -= m/2
            if m >= hi or m <= lo: break
        tot += m
    return tot/reps

def s30(reps=1_000_000):
    tot = 0.0
    for _ in range(reps):
        prev = None
        for k in range(1, 10):
            q = 18*rnd()
            if k == 9 or (k >= 4 and q < prev): break
            prev = q
        tot += q
    return tot/reps

def s31(reps=1_000_000):
    tot = 0.0
    for _ in range(reps):
        best = -1.0
        for k in range(1, 10):
            q = 36*rnd()
            if k == 9 or (k >= 4 and q > best): break
            if q > best: best = q
        tot += q
    return tot/reps

def s34(reps=3000):
    tot = 0
    for _ in range(reps):
        L = []   # sorted starts of non-overlapping logs
        for _ in range(1200):
            x = rnd()*(16800-42)
            i = bisect.bisect_right(L, x-42); j = bisect.bisect_left(L, x+42)
            if i == j: L.insert(i, x)
            else: del L[i:j]
        tot += 42*len(L)
    return tot/reps

def s42(reps=2_000_000):
    tot = 0.0
    for _ in range(reps):
        m = min(rnd(), rnd(), rnd()); q = rnd()
        if not q < m: q = rnd()
        tot += 64*q
    return tot/reps

jobs = {0: lambda: ring(4680,'one',300), 5: s5, 6: s6, 13: s13, 16: s16,
        19: lambda: gamble(36,144,9), 20: lambda: ring(3720,'iso',300),
        25: lambda: gamble(78,156,19.5), 30: s30, 31: s31, 34: s34, 42: s42}
opens = {
 5: "Demand taken as continuous uniform; sixth morning after the evening of day t read as morning of day t+6; 'fewer than 44' applied to the store only, starting day has no order pending.",
 6: "Heading flip applies before the first pass too, as stated.",
 13: "Demand taken as continuous uniform.",
}
if __name__ == "__main__":
    import time
    out = []
    for k, f in jobs.items():
        t = time.time(); v = f(); print(k, v, round(time.time()-t,1), flush=True)
        out.append({"id": k, "value": round(v, 5), "open": opens.get(k, "")})
    json.dump(out, open('/private/tmp/claude-501/s/723110316957/scratchpad/shelf1/read2_a.json','w'), indent=1)
