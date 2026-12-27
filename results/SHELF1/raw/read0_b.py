import json, sys, os, math, random, time
from collections import deque
R = random.Random(12345); U = R.random; E = R.expovariate
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'read0_b.json')

def mean(f, n):
    s = 0.0; q = 0.0
    for _ in range(n):
        v = f(); s += v; q += v*v
    m = s/n
    print('   se/mean %.5f' % (math.sqrt(max(q/n-m*m,0)/n)/abs(m) if m else 0))
    return m

def walk(turn, L, minutes, n, reset=0.0):
    def f():
        d = 1 if U() < .5 else -1; x = 0; k = 0
        while True:
            if U() < turn: d = -d
            x += d; k += 1
            if reset and U() < reset: x = 0; continue
            if x == L or x == -L: return k*minutes
    return mean(f, n)

def s50(): return walk(.25, 6, 12, 200000, .1)
def s152(): return walk(.75, 6, 6, 200000)
def s154(): return walk(.25, 9, 28, 200000)
def s167(): return walk(.25, 6, 11, 300000)

def s55():
    def f():
        a, b = 1560, 0; c = 1560
        while c > 780:
            w1 = a*(a-1)/2; w2 = a*b
            if U()*(w1+w2) < w1: a -= 2; b += 1
            else: a -= 1; b -= 1
            c -= 1
        return a
    return mean(f, 3000)

def pieces(total, frac, which, n):
    def f():
        x = total
        while x > total*frac:
            a, b = U(), U()
            if a > b: a, b = b, a
            x *= sorted((a, b-a, 1-b))[which]
        return x
    return mean(f, n)
def s57(): return pieces(72, 1/6, 2, 500000)
def s74(): return pieces(56, 1/2, 1, 800000)
def s84(): return pieces(58, 1/6, 1, 500000)
def s180(): return pieces(62, 1/2, 2, 800000)

def s64():
    def f():
        k = 132; i = sum(1 for _ in range(2508) if U() >= 1/6)
        while k:
            if U()*2640 < i: i -= 1; k += 1
            else: k -= 1
        return i
    return mean(f, 2000)

def bin_(cap, mu, keep, days):
    x = 0.0; lost = 0.0
    for _ in range(days):
        x += E(1/mu)
        if x > cap: lost += x-cap; x = cap
        x = keep(x)
    return lost/days
def s67(): return bin_(112, 56, lambda x: x-56 if x >= 56 else x, 6000000)
def s76(): return bin_(52, 26, lambda x: x*.25, 6000000)
def s120(): return bin_(56, 28, lambda x: x-28 if x > 28 else 0.0, 6000000)
def s149(): return bin_(72, 18, lambda x: x-18 if x > 18 else 0.0, 8000000)

def rsa(n):
    o = list(range(n)); R.shuffle(o); s = [0]*n
    for i in o:
        if not (s[i-1] and s[(i+1) % n]): s[i] = 1
    return s
def s68():
    def f():
        s = rsa(3480)
        return sum(1 for i in range(3480) if s[i] and (s[i-1] or s[(i+1) % 3480]))
    return mean(f, 600)
def s144():
    def f():
        s = rsa(1080)
        return sum(s[i-1] ^ s[(i+1) % 1080] for i in range(1080))
    return mean(f, 1000)
def s168():
    def f():
        n = 1320; o = list(range(n)); R.shuffle(o); s = [0]*n
        for i in o:
            if not s[i-1] and not s[(i+1) % n]: s[i] = 1
        return sum(1 for i in range(n) if s[i] or (s[i-1]+s[(i+1) % n]) == 1)
    return mean(f, 600)

def gamble(start, stake, p, hi, lo, n):
    def f():
        x = start
        for _ in range(20):
            x = x*(1+stake) if U() < p else x*(1-stake)
            if x >= hi or x <= lo: break
        return x
    return mean(f, n)
def s70(): return gamble(84.0, .25, .6, 168, 21, 1000000)
def s176(): return gamble(96.0, .5, .4, 192, 24, 2000000)

def inventory(days, init, demand, point, q, lag, empty=False):
    x = float(init); due = -1; lost = 0.0
    for d in range(days):
        if d == due: x += q; due = -1
        w = demand()
        if w > x: lost += w-x; x = 0.0
        else: x -= w
        if due < 0 and (x <= 0 if empty else x < point): due = d+lag
    return lost/days
def s75(): return inventory(5000000, 56, lambda: 56 if U() < .25 else 0, 28, 56, 3)
def s132(): return inventory(5000000, 208, lambda: U()*104, 104, 208, 6)
def s140(): return inventory(6000000, 192, lambda: U()*96, 0, 192, 3, True)
def s172(): return inventory(5000000, 152, lambda: U()*76, 76, 152, 3)

def perish(days, batch, demand):
    a = b = c = 0; waste = 0  # c oldest
    for _ in range(days):
        waste += c
        a, b, c = batch, a, b
        w = demand()
        if w:
            t = min(w, c); c -= t; w -= t
            t = min(w, b); b -= t; w -= t
            t = min(w, a); a -= t
    return waste/days
def s112(): return perish(4000000, 12, lambda: 36 if U() < 1/3 else 0)
def s190(): return perish(4000000, 48, lambda: 96 if U() < .5 else 0)

def s119():
    def f():
        n = 3120; i = n-156; e0 = 156; e1 = 0
        while e0+e1:
            first = U()*(e0+e1) < e0
            if U()*n < i:
                i -= 1
                if U() < .25: e0 += 1
            elif first: e0 -= 1; e1 += 1
            else: e1 -= 1
        return i
    return mean(f, 1500)

def placing(length, w, n, mutual):
    buckets = {}; count = 0
    for _ in range(n):
        x = U()*(length-w); k = int(x//w); hit = False
        for j in (k-1, k, k+1):
            l = buckets.get(j)
            if l:
                keep = [y for y in l if abs(y-x) >= w]
                if len(keep) != len(l):
                    hit = True; count -= len(l)-len(keep); buckets[j] = keep
        if not (mutual and hit):
            buckets.setdefault(k, []).append(x); count += 1
    return count*w
def s123(): return mean(lambda: placing(4800, 12, 1200, False), 1500)
def s147(): return mean(lambda: placing(26400, 66, 1200, True), 1500)

def s128():
    def f():
        m = min(U(), U(), U())
        a = U()
        if a < m: return 46*a
        return 46*U()
    return mean(f, 2000000)
def s134():
    def f():
        U(); U(); p = U(); a = U()
        if a > p: return 74*a
        return 74*U()
    return mean(f, 2000000)
def s155():
    def f():
        U(); U(); p = U()
        for _ in range(6):
            a = U()
            if a < p: break
            p = a
        return 24*a
    return mean(f, 2000000)
def s183():
    def f():
        m = max(U(), U(), U())
        for _ in range(6):
            a = U()
            if a > m: break
        return 52*a
    return mean(f, 2000000)

def queue(mu, s_empty, s_busy, cap, n, join=1.0):
    t = 0.0; q = deque(); tot = 0.0; m = 0
    for _ in range(n):
        t += E(1/mu)
        while q and q[0] <= t: q.popleft()
        k = len(q)
        if cap and k >= cap: continue
        if k and join < 1 and U() >= join: continue
        done = (q[-1]+s_busy) if k else t+s_empty
        q.append(done); tot += done-t; m += 1
    return tot/m
def s164(): return queue(7, 7, 3.5, 3, 4000000)
def s170(): return queue(21, 42, 21, 3, 4000000)
def s185(): return queue(22, 22, 22, 0, 6000000, .5)

def s160():
    def f():
        n = 5160; s = 258; i = n-s
        while s:
            r = U()*n
            if r < i: i -= 1; s += 1
            elif r < i+s-1: s -= 1   # the other teller stops
            else: s -= 1             # approacher stops
        return i
    return mean(f, 600)

ids = [50,55,57,64,67,68,70,74,75,76,84,112,119,120,123,128,132,134,140,144,147,149,152,154,155,160,164,167,168,170,172,176,180,183,185,190]
g = int(sys.argv[1])
res = json.load(open(OUT)) if os.path.exists(OUT) and g else []
for i in ids[12*g:12*g+12]:
    t = time.time(); v = globals()['s%d' % i]()
    print(i, v, '%.0fs' % (time.time()-t), flush=True)
    res.append({"id": i, "value": v, "open": ""})
json.dump(res, open(OUT, 'w'), indent=1)

# notes on what the stories left open
NOTES = {
 50: "Turn-about is decided before every move including the first; reset can also act on the move that reaches station six (as stated).",
 55: "Meeting taken as a uniformly random pair of distinct clusters.",
 152: "The turn chance is applied before the first step too.",
 154: "The turn chance is applied before the first step too.",
 167: "The turn chance is applied before the first step too.",
 123: "Positions taken as continuous; edges that only touch are not an overlap.",
 147: "Positions taken as continuous; edges that only touch are not an overlap.",
 128: "'Lower than every quote seen' includes the three turned down and the first of the two later ones.",
}
if g == 2:
    for r in res: r["open"] = NOTES.get(r["id"], "")
    json.dump(res, open(OUT, 'w'), indent=1)
