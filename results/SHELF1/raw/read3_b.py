# One small simulation per story. Run: python3 read3_b.py BATCH  (0, 1, 2; twelve stories each)
import sys, json, os, time
import numpy as np
from numba import njit

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "read3_b.json")

# ---------- perishable stock, three-day life ----------
@njit
def perish(days, make, kind, a, p, newest_first, seed):
    np.random.seed(seed)
    s = np.zeros(3)          # s[0] newest, s[2] oldest
    waste = 0.0
    for t in range(-1000, days):
        w = s[2]             # leftover of the batch now on its fourth morning
        s[2] = s[1]; s[1] = s[0]; s[0] = make
        if t >= 0: waste += w
        if kind == 0:
            d = a if np.random.random() < p else 0.0
        else:
            d = np.random.random() * a
        for k in range(3):
            i = k if newest_first else 2 - k
            u = min(s[i], d); s[i] -= u; d -= u
    return waste / days

def s46(): return perish(40_000_000, 46.0, 0, 138.0, 1/3, False, 46)
def s71(): return perish(40_000_000, 32.0, 1, 64.0, 0, False, 71)
def s85(): return perish(40_000_000, 58.0, 0, 116.0, 0.5, False, 85)
def s135(): return perish(40_000_000, 12.0, 1, 24.0, 0, True, 135)

# ---------- rumours ----------
@njit
def rumour(N, start, p_heard, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    for r in range(reps):
        X = 0
        for i in range(N - start):
            if np.random.random() >= p_heard: X += 1
        Y = start
        while Y > 0:
            if np.random.randint(0, N) < X:
                X -= 1; Y += 1
            else:
                Y -= 1
        tot += X
    return tot / reps

@njit
def rumour58(N, start, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    for r in range(reps):
        # state of each member: 0 not heard, 1 passing on, 2 gave up
        st = np.zeros(N, np.int8)
        act = np.zeros(N, np.int64); pos = np.zeros(N, np.int64)
        n = start
        for i in range(start):
            st[i] = 1; act[i] = i; pos[i] = i
        while n > 0:
            c = act[np.random.randint(0, n)]
            m = np.random.randint(0, N)
            if st[m] == 0:
                st[m] = 1; act[n] = m; pos[m] = n; n += 1
            else:
                out = m if (st[m] == 1 and m != c) else c
                st[out] = 2
                k = pos[out]; last = act[n-1]
                act[k] = last; pos[last] = k; n -= 1
        tot += np.sum(st == 0)
    return tot / reps

def s47(): return rumour(1680, 84, 1/6, 40000, 47)
def s58(): return rumour58(3720, 186, 4000, 58)

# ---------- stores with random intake ----------
@njit
def greet(days, mean, cap, out, seed):
    np.random.seed(seed)
    s = 0.0; lost = 0.0
    for t in range(-10000, days):
        s += np.random.exponential(mean)
        if s > cap:
            if t >= 0: lost += s - cap
            s = cap
        s -= min(s, out)
    return lost / days

def s49(): return greet(50_000_000, 66.0, 132.0, 66.0, 49)
def s151(): return greet(100_000_000, 58.0, 232.0, 58.0, 151)

@njit
def ledge_fish(days, seed):
    np.random.seed(seed)
    s = 0.0; lost = 0.0
    for t in range(-10000, days):
        s += np.random.exponential(22.0)
        if s > 44.0:
            if t >= 0: lost += s - 44.0
            s = 44.0
        s *= 0.25
    return lost / days
def s139(): return ledge_fish(50_000_000, 139)

# ---------- things landing on a strip ----------
# mode 0: overlap removes newcomer and all touched; 1: newcomer discarded; 2: newcomer stays, touched removed
@njit
def strip(L, w, n, mode, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    a = np.zeros(n)
    for r in range(reps):
        k = 0
        for i in range(n):
            x = np.random.random() * (L - w)
            hit = False
            j = 0
            while j < k:
                if abs(a[j] - x) < w:
                    hit = True
                    if mode == 1: break
                    a[j] = a[k-1]; k -= 1
                else:
                    j += 1
            if mode == 2 or not hit:
                a[k] = x; k += 1
        tot += k * w
    return tot / reps

def s52(): return strip(7200.0, 18.0, 1200, 0, 10000, 52)
def s100(): return strip(38400.0, 96.0, 1200, 1, 10000, 100)
def s156(): return strip(29600.0, 74.0, 1200, 2, 10000, 156)

# ---------- rings ----------
# second step: 0 rent if exactly one neighbour; 1 dish iff exactly one neighbour had;
# 2 pull vines with exactly one neighbour; 3 remove vases with no neighbour
@njit
def ring(N, step, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    for r in range(reps):
        order = np.random.permutation(N)
        s = np.zeros(N, np.int8)
        for i in order:
            l = s[i-1]; rr = s[(i+1) % N]
            if step == 0:
                if l == 0 and rr == 0: s[i] = 1
            else:
                if not (l == 1 and rr == 1): s[i] = 1
        c = 0
        for i in range(N):
            nb = s[i-1] + s[(i+1) % N]
            if step == 0: f = s[i] == 1 or nb == 1
            elif step == 1: f = nb == 1
            elif step == 2: f = s[i] == 1 and nb != 1
            else: f = s[i] == 1 and nb != 0
            if f: c += 1
        tot += c
    return tot / reps

def s54(): return ring(1920, 0, 5000, 54)
def s89(): return ring(1320, 1, 8000, 89)
def s93(): return ring(3360, 2, 4000, 93)
def s162(): return ring(1680, 3, 6000, 162)

# ---------- betting ----------
@njit
def bet(start, frac, p, hi, lo, rounds, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    for r in range(reps):
        m = start
        for i in range(rounds):
            stake = m * frac
            if np.random.random() < p: m += stake
            else: m -= stake
            if m >= hi or m <= lo: break
        tot += m
    return tot / reps

def s77(): return bet(68.0, .5, .6, 136.0, 17.0, 20, 10_000_000, 77)
def s127(): return bet(88.0, .5, .6, 352.0, 22.0, 20, 10_000_000, 127)
def s189(): return bet(42.0, .5, .4, 84.0, 10.5, 20, 10_000_000, 189)
def s191(): return bet(24.0, .25, .6, 48.0, 6.0, 20, 10_000_000, 191)

# ---------- cutting ----------
@njit
def cut(L, stop, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    for r in range(reps):
        x = L
        while x > stop:
            a = np.random.random() * x; b = np.random.random() * x
            if a > b: a, b = b, a
            x = max(a, b - a, x - b)
        tot += x
    return tot / reps

def s78(): return cut(58.0, 58.0/6, 5_000_000, 78)
def s98(): return cut(26.0, 13.0, 5_000_000, 98)

# ---------- yarn and rice ----------
@njit
def yarn(days, seed):
    np.random.seed(seed)
    s = 88.0; due = -1; miss = 0.0
    for t in range(days):
        if due == t: s += 88.0; due = -1
        d = np.random.random() * 44.0
        u = min(s, d); s -= u; miss += d - u
        if s <= 0.0 and due < 0: due = t + 3
    return miss / days

@njit
def rice(days, seed):
    np.random.seed(seed)
    s = 256; due = -1; miss = 0
    for t in range(days):
        if due == t: s += 256; due = -1
        d = 256 if np.random.random() < 0.25 else 0
        u = min(s, d); s -= u; miss += d - u
        if s < 128 and due < 0: due = t + 3
    return miss / days

def s82(): return yarn(30_000_000, 82)
def s150(): return rice(30_000_000, 150)

# ---------- offers ----------
@njit
def offers(kind, hi, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    x = np.zeros(9)
    for r in range(reps):
        for i in range(9): x[i] = np.random.random() * hi
        if kind == 91:      # first of offers 4..9 above all before, else the 9th
            best = max(x[0], x[1], x[2]); got = x[8]
            for i in range(3, 9):
                if x[i] > best: got = x[i]; break
                best = max(best, x[i])
        elif kind == 124:
            got = x[4]
            if x[3] > x[2]: got = x[3]
        elif kind == 129:
            got = x[4]
            if x[3] < min(x[0], x[1], x[2]): got = x[3]
        else:               # 174
            got = x[8]
            for i in range(3, 9):
                if x[i] < x[i-1]: got = x[i]; break
        tot += got
    return tot / reps

def s91(): return offers(91, 26.0, 5_000_000, 91)
def s124(): return offers(124, 54.0, 5_000_000, 124)
def s129(): return offers(129, 66.0, 5_000_000, 129)
def s174(): return offers(174, 38.0, 5_000_000, 174)

# ---------- walks ----------
@njit
def bee(reps, seed):
    np.random.seed(seed)
    tot = 0
    for r in range(reps):
        x = 0
        d = 1 if np.random.random() < .5 else -1
        while True:
            if np.random.random() < .25: d = -d
            x += d; tot += 1
            if np.random.random() < .1: x = 0
            elif abs(x) == 6: break
    return 18.0 * tot / reps

@njit
def trolley(dist, secs, reps, seed):
    np.random.seed(seed)
    tot = 0
    for r in range(reps):
        x = 0
        d = 1 if np.random.random() < .5 else -1
        while abs(x) < dist:
            if np.random.random() < .25: d = -d
            x += d; tot += 1
    return float(secs) * tot / reps

def s105(): return bee(1_000_000, 105)
def s142(): return trolley(6, 36, 2_000_000, 142)
def s161(): return trolley(9, 24, 2_000_000, 161)

# ---------- queues ----------
@njit
def pool(n, seed):
    np.random.seed(seed)
    t = 0.0; q = np.zeros(3); k = 0; tot = 0.0; m = 0
    # q holds finish times of those present; service times are fixed on arrival
    for i in range(n):
        t += np.random.exponential(11.0)
        while k > 0 and q[0] <= t:
            q[0] = q[1]; q[1] = q[2]; k -= 1
        if k >= 3: continue
        f = t + 11.0 if k == 0 else q[k-1] + 5.5
        q[k] = f; k += 1
        tot += f - t; m += 1
    return tot / m

@njit
def dairy(n, seed):
    np.random.seed(seed)
    t = 0.0; free = 0.0; tot = 0.0; m = 0
    for i in range(n):
        t += np.random.exponential(42.0)
        if free > t:
            if np.random.random() < 0.5: continue
            free += 42.0
        else:
            free = t + 42.0
        tot += free - t; m += 1
    return tot / m

def s138(): return pool(30_000_000, 138)
def s181(): return dairy(50_000_000, 181)

# ---------- teams ----------
# rule 0: refuse if total > 3; rule 1: refuse if both have more than one member
@njit
def teams(N, target, rule, reps, seed):
    np.random.seed(seed)
    tot = 0.0
    for r in range(reps):
        s = np.ones(N, np.int64); n = N
        while n > target:
            i = np.random.randint(0, n)
            j = np.random.randint(0, n-1)
            if j >= i: j += 1
            if rule == 0:
                if s[i] + s[j] > 3: continue
            else:
                if s[i] > 1 and s[j] > 1: continue
            s[i] += s[j]; s[j] = s[n-1]; n -= 1
        c = 0
        for i in range(n):
            if s[i] == 1: c += 1
        tot += c
    return tot / reps

def s148(): return teams(6360, 3180, 0, 1000, 148)
def s173(): return teams(3720, 2480, 1, 2000, 173)
def s179(): return teams(4440, 2220, 1, 2000, 179)

OPEN = {
 46: "Batch used on mixing day and two following days; new batch is in stock before the day's call.",
 49: "Day lengths taken as continuous exponential with mean 66.",
 52: "Position taken as uniform over places where the parcel fits wholly (continuous).",
 58: "Ringing oneself counts as the caller giving up.",
 100: "Positions taken as continuous, not whole millimetres.",
 156: "Positions taken as continuous.",
 105: "Time counted as moves times 18 s; turning and lifting take no time.",
 138: "Three 'there' includes the one being fitted; fitting time fixed by what the newcomer finds on arrival.",
}
IDS = [46,47,49,52,54,58,71,77,78,82,85,89, 91,93,98,100,105,124,127,129,135,138,139,142,
       148,150,151,156,161,162,173,174,179,181,189,191]

if __name__ == "__main__":
    b = int(sys.argv[1])
    res = json.load(open(OUT)) if (b and os.path.exists(OUT)) else []
    res = [r for r in res if r["id"] not in IDS[12*b:12*b+12]]
    for i in IDS[12*b:12*b+12]:
        t = time.time()
        v = float(globals()["s%d" % i]())
        print(i, v, round(time.time() - t, 1), flush=True)
        res.append({"id": i, "value": round(v, 4), "open": OPEN.get(i, "")})
    json.dump(res, open(OUT, "w"), indent=1)
