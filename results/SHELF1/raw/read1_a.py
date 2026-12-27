import random, json, time, math

OUT = "/private/tmp/claude-501/s/723110316957/scratchpad/shelf1/read1_a.json"

def mean_se(f, n):
    s = q = 0.0
    for _ in range(n):
        x = f(); s += x; q += x * x
    m = s / n
    return m, math.sqrt(max(q / n - m * m, 0) / n)

def s2():
    r = random.random
    def one():
        h = 96.0
        for _ in range(20):
            h = h * 1.5 if r() < 0.6 else h * 0.5
            if h >= 192 or h <= 24: break
        return h
    return mean_se(one, 1500000)

def s4():
    r = random.random
    def one():
        m = min(r(), r(), r()); x = r()
        return 22 * (x if x < m else r())
    return mean_se(one, 1500000)

def walk(pturn, dist, secs, n):
    r = random.random
    def one():
        d = 1 if r() < 0.5 else -1
        x = t = 0
        while -dist < x < dist:
            if r() < pturn: d = -d
            x += d; t += 1
        return t * secs
    return mean_se(one, n)

def s9():  return walk(0.25, 9, 48, 600000)
def s48(): return walk(0.75, 6, 35, 1000000)

def s15():
    r = random.random
    def one():
        for i in range(3): prev = r()
        for i in range(4, 10):
            x = r()
            if x < prev or i == 9: return 34 * x
            prev = x
    return mean_se(one, 1500000)

def s17():
    r = random.random
    def one():
        r(); r(); c = r(); d = r()
        return 18 * (d if d > c else r())
    return mean_se(one, 1500000)

def s21():
    # fixed service times 56 / 28; Poisson arrivals; at most six in the office
    ex = random.expovariate
    from collections import deque
    t = 0.0; q = deque(); total = 0.0; n = 0; blocks = []
    for b in range(50):
        bt = 0.0; bn = 0
        for _ in range(100000):
            t += ex(1 / 28)
            while q and q[0] <= t: q.popleft()
            if len(q) >= 6: continue
            fin = (q[-1] + 28) if q else t + 56
            q.append(fin); bt += fin - t; bn += 1
        blocks.append(bt / bn)
    m = sum(blocks) / len(blocks)
    return m, math.sqrt(sum((x - m) ** 2 for x in blocks) / (len(blocks) - 1) / len(blocks))

def s29():
    r = random.random
    def one():
        L = 26.0
        while True:
            a, b = r() * L, r() * L
            if a > b: a, b = b, a
            L = sorted((a, b - a, L - b))[1]
            if L <= 13: return L
    return mean_se(one, 1000000)

def s37():
    r = random.random
    def one():
        s, m = 1320, 0
        while s + m > 880:
            g = s + m
            u = r() * g * (g - 1)
            if u < s * (s - 1): s -= 2; m += 1        # two singles
            elif u < s * (s - 1) + 2 * s * m: s -= 1  # one single, one larger
        return s
    return mean_se(one, 4000)

def s44():
    ex = random.expovariate
    level = 0.0; blocks = []
    for b in range(100):
        sp = 0.0
        for _ in range(100000):
            level += ex(1 / 18)
            if level > 36: sp += level - 36; level = 36.0
            if level >= 18: level -= 18
        blocks.append(sp / 100000)
    m = sum(blocks) / 100
    return m, math.sqrt(sum((x - m) ** 2 for x in blocks) / 99 / 100)

def s51():
    r = random.random
    N = 2040
    def one():
        quiet = sum(1 for _ in range(N - 102) if r() < 1 / 6)
        keen = 102; unheard = N - 102 - quiet
        while keen:
            if r() * N < unheard: unheard -= 1; keen += 1
            else: keen -= 1
        return unheard
    return mean_se(one, 4000)

def s59():
    r = random.random
    old, mid = 0, 0   # batches aged 2 and 1 at the start of the day (before today's)
    blocks = []
    for b in range(100):
        sh = 0
        for _ in range(100000):
            new = 44
            if r() < 1 / 3:
                need = 132
                k = min(old, need); old -= k; need -= k
                k = min(mid, need); mid -= k; need -= k
                k = min(new, need); new -= k
            sh += old
            old, mid = mid, new
        blocks.append(sh / 100000)
    m = sum(blocks) / 100
    return m, math.sqrt(sum((x - m) ** 2 for x in blocks) / 99 / 100)

OPEN = {
 2: "Stake and holdings taken as exact fractions of a pound (no rounding to coins).",
 4: "Prices taken as continuous amounts; 'lower' means strictly lower.",
 9: "The turn-round chance also applies before the first move.",
 15: "Fees taken as continuous amounts.",
 17: "Offers taken as continuous amounts.",
 21: "Service times 56 s and 28 s taken as fixed, not random averages.",
 29: "",
 37: "",
 44: "Inflow taken as exponential with mean 18; tank assumed to start empty (irrelevant in the long run).",
 48: "The turn-round chance also applies before the first step.",
 51: "",
 59: "Shredding counted as what remains of a batch after its third day; today's batch arrives before any request.",
}

if __name__ == "__main__":
    random.seed(12345)
    res = []
    for i, f in [(2,s2),(4,s4),(9,s9),(15,s15),(17,s17),(21,s21),(29,s29),(37,s37),(44,s44),(48,s48),(51,s51),(59,s59)]:
        t = time.time(); m, se = f()
        print(i, m, "se", se, "rel", se / m, "sec", round(time.time() - t, 1), flush=True)
        res.append({"id": i, "value": round(m, 4), "open": OPEN[i]})
    json.dump(res, open(OUT, "w"), indent=1)
