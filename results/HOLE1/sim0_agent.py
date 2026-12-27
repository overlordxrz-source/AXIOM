import json, time, numpy as np
from numba import njit

OUT = '/private/tmp/claude-501/s/723110316957/scratchpad/hole1/sim0_out.json'
res = []

def save(i, m, se):
    res.append({"id": i, "number": round(float(m), 4), "error": round(float(se), 5), "unclear": ""})
    res.sort(key=lambda r: r["id"])
    json.dump(res, open(OUT, 'w'), indent=1)
    print(i, m, se, flush=True)

def ms(x):
    x = np.asarray(x, float)
    return x.mean(), x.std(ddof=1) / len(x) ** 0.5

# ---------- traders ----------
@njit
def find(p, a):
    while p[a] != a:
        p[a] = p[p[a]]
        a = p[a]
    return a

@njit
def season(rule, stop, seed):
    np.random.seed(seed)
    n = 2000
    groups = n
    if rule == 0:  # two random traders
        p = np.arange(n); s = np.ones(n, np.int64)
        while groups > stop:
            a = find(p, np.random.randint(n)); b = find(p, np.random.randint(n))
            if a == b: continue
            p[b] = a; s[a] += s[b]; groups -= 1
        c = 0
        for i in range(n):
            if p[i] == i and s[i] == 1: c += 1
        return c
    s = np.ones(n, np.int64)  # sizes of the groups, first `groups` entries
    while groups > stop:
        if rule == 1:  # uniform pair of groups
            a = np.random.randint(groups); b = np.random.randint(groups - 1)
            if b >= a: b += 1
        else:  # one smallest group joins a random other
            m = n + 1; k = 0
            for i in range(groups):
                if s[i] < m: m = s[i]; k = 1; a = i
                elif s[i] == m:
                    k += 1
                    if np.random.randint(k) == 0: a = i
            b = np.random.randint(groups - 1)
            if b >= a: b += 1
        lo = min(a, b); hi = max(a, b)
        s[lo] += s[hi]; s[hi] = s[groups - 1]; groups -= 1
    c = 0
    for i in range(groups):
        if s[i] == 1: c += 1
    return c

def traders():
    for i, rule, stop in [(0,0,900),(29,0,1400),(7,1,1400),(17,1,900),(12,2,900),(16,2,1400)]:
        save(i, *ms([season(rule, stop, 1000*i+k) for k in range(1000)]))

# ---------- bakery ----------
@njit
def bakery(L, mode, days, seed):
    np.random.seed(seed)
    st = np.zeros(L)  # index = age
    nb = 100; per = days // nb
    out = np.zeros(nb)
    for d in range(-1000, nb * per):
        st[0] = 40.0
        want = np.random.random() * 80.0
        if mode == 2:
            tot = st.sum()
            keep = 1.0 - min(want, tot) / tot
            for a in range(L): st[a] *= keep
        else:
            for j in range(L):
                a = L - 1 - j if mode == 0 else j  # 0 oldest first, 1 freshest first
                g = min(want, st[a]); st[a] -= g; want -= g
        if d >= 0: out[d // per] += st[L - 1] / per
        for a in range(L - 1, 0, -1): st[a] = st[a - 1]
    return out

def bakeries():
    for i, L, mode in [(27,2,0),(1,5,0),(31,2,1),(36,5,1),(32,2,2),(38,5,2)]:
        save(i, *ms(bakery(L, mode, 20_000_000, i + 1)))

# ---------- bicycle counter ----------
@njit
def bike(mode, s0, N, seed):
    # mode 0: retry after 100 min, 1: wait outside, 2: leave
    np.random.seed(seed)
    CAP = 1 << 20
    q = np.zeros(CAP); qh = 0; qt = 0      # arrival times of those at the counter or outside (FIFO)
    rt = np.zeros(CAP); rf = np.zeros(CAP); rh = 0; rtl = 0  # retrials: time, first arrival
    na = np.random.exponential(30.0); dep = np.inf
    nb = 100; per = N // nb; warm = 100000
    out = np.zeros(nb); served = 0; maxorb = 0
    while served < warm + nb * per:
        tr = rt[rh % CAP] if rh < rtl else np.inf
        if dep <= na and dep <= tr:
            t = dep
            first = q[qh % CAP]; qh += 1
            if served >= warm: out[(served - warm) // per] += (t - first) / per
            served += 1
            dep = t + 20.0 if qh < qt else np.inf
            continue
        if na <= tr:
            t = na; first = na; na = t + np.random.exponential(30.0)
        else:
            t = tr; first = rf[rh % CAP]; rh += 1
        n = qt - qh
        if n >= 3 and mode != 1:
            if mode == 0:
                rt[rtl % CAP] = t + 100.0; rf[rtl % CAP] = first; rtl += 1
                if rtl - rh > maxorb: maxorb = rtl - rh
            continue
        q[qt % CAP] = first; qt += 1
        if n == 0: dep = t + s0
    assert maxorb < CAP // 2
    return out

def bikes():
    for i, mode, s0 in [(2,0,60),(4,0,30),(3,1,60),(26,1,30),(10,2,60),(21,2,30)]:
        save(i, *ms(bike(mode, float(s0), 20_000_000, i + 1)))

# ---------- farmer (exact distribution over all rounds, no sampling) ----------
def farmer(rule, target):
    live = {(80.0, 0.0, None): 1.0}
    done = 0.0
    for r in range(25):
        new = {}
        for (w, last, won), pr in live.items():
            if rule == 'fixed': st = 40.0
            elif rule == 'half': st = w / 2
            elif r == 0: st = 40.0
            elif rule == 'dw': st = 2 * last if won else 40.0
            else: st = 40.0 if won else 2 * last
            st = min(st, w)
            for win, q in ((True, .35), (False, .65)):
                v = w + st if win else w - st
                if v <= 20 or v >= target:
                    done += v * pr * q
                else:
                    k = (v, st, win) if rule in ('dw', 'dl') else (v, 0.0, None)
                    new[k] = new.get(k, 0.0) + pr * q
        live = new
    return done + sum(k[0] * p for k, p in live.items())

def farmers():
    for i, rule, tg in [(5,'fixed',400),(22,'fixed',240),(13,'dw',400),(8,'dw',240),
                        (25,'dl',400),(28,'dl',240),(20,'half',400),(39,'half',240)]:
        save(i, farmer(rule, tg), 0.0)

# ---------- piano ----------
@njit
def piano(n, fb, N, seed):
    np.random.seed(seed)
    nb = 100; per = N // nb
    out = np.zeros(nb)
    for b in range(nb):
        for _ in range(per):
            top = 0.0
            for k in range(3): top = max(top, np.random.random() * 500)
            best = 0.0; got = -1.0; x = 0.0
            for k in range(n):
                x = np.random.random() * 500
                if x > top:  # best of everything so far
                    got = x; break
                best = max(best, x)
            if got < 0:
                got = best if fb == 0 else (0.0 if fb == 1 else x)
            out[b] += got / per
    return out

def pianos():
    for i, n, fb in [(6,10,0),(35,3,0),(15,10,1),(14,3,1),(33,10,2),(30,3,2)]:
        save(i, *ms(piano(n, fb, 20_000_000, i + 1)))

# ---------- logs ----------
@njit
def logs(mode, m, seed):
    # mode 0 stay (union), 1 roll off, 2 discard new, 3 remove covered
    np.random.seed(seed)
    if mode == 0:
        x = np.sort(np.random.random(m) * 1197.0)
        tot = 3.0
        for i in range(1, m): tot += min(3.0, x[i] - x[i - 1])
        return tot
    g = np.full(402, -1.0)  # one log start per 3 m cell (cell c at index c+1)
    lim = 3.0 - 1e-9
    for _ in range(m):
        x = np.random.random() * 1197.0
        c = int(x // 3.0) + 1
        nh = 0; y = 0.0
        for j in range(c - 1, c + 2):
            if g[j] >= 0 and abs(g[j] - x) < lim:
                nh += 1; y = g[j]
                if mode == 3: g[j] = -1.0
        if nh > 0 and mode == 2: continue
        if nh > 0 and mode == 1:
            if nh > 1: continue
            z = y + 3.0 if x > y else y - 3.0
            if z < -1e-9 or z > 1197.0 + 1e-9: continue
            x = max(z, 0.0); c = int(x // 3.0) + 1
            bad = False
            for j in range(c - 1, c + 2):
                if g[j] >= 0 and abs(g[j] - x) < lim: bad = True
            if bad: continue
        assert g[c] < 0
        g[c] = x
    k = 0
    for j in range(402):
        if g[j] >= 0: k += 1
    return 3.0 * k

def logss():
    for i, mode, m in [(18,0,350),(9,0,2000),(11,1,350),(23,1,2000),(19,2,350),(24,2,2000),(37,3,350),(34,3,2000)]:
        save(i, *ms([logs(mode, m, 100000 * i + k) for k in range(20000)]))

for f in (farmers, traders, logss, pianos, bakeries, bikes):
    t = time.time(); f(); print(f.__name__, time.time() - t, flush=True)
