"""BOXES: machines, notes, shelves. A machine is x -> back(move(look(x))): a way of looking and a way of moving. No constant is stored on disk before the run is over."""
import random
N = 4096
# ---------- ways of looking (all one-to-one on 0..4095)
LOOK = {
    "mirror": lambda x: int(f"{x:012b}"[::-1], 2),
    "crossings": lambda x: x ^ (x >> 1),
    "heap": lambda x: (x * (x + 1) // 2) % N,
    "street": lambda x: x // 2 if x % 2 == 0 else N - 1 - x // 2,
    "grid": lambda x: 64 * (x % 64) + x // 64,
}
TAB = {k: [f(x) for x in range(N)] for k, f in LOOK.items()}
BACK = {}
for k, t in TAB.items():
    assert sorted(t) == list(range(N)), k
    b = [0] * N
    for x, y in enumerate(t):
        b[y] = x
    BACK[k] = b
# ---------- ways of moving
def draw(kind, r):
    if kind == "steady":
        return r.randrange(101, N, 2)
    if kind == "jump":      # the jump depends on the last hex digit only; r -> r + t[r] is a permutation of the 16 cases
        p = r.sample(range(16), 16)
        return [((p[i] - i) % 16 + 16 * r.randrange(256)) % N for i in range(16)]
    if kind == "digits":
        return [r.sample(range(16), 16) for _ in range(3)]
    if kind == "belt":
        return [r.randrange(16) for _ in range(16)]
def go(kind, c, y):
    if kind == "steady":
        return (y + c) % N
    if kind == "jump":
        return (y + c[y % 16]) % N
    a, b, d = y >> 8, (y >> 4) & 15, y & 15
    if kind == "digits":
        return c[0][a] << 8 | c[1][b] << 4 | c[2][d]
    if kind == "belt":
        return ((d + c[b]) % 16) << 8 | a << 4 | b
BUILDS = {"A": ("mirror", "steady"), "B": ("crossings", "jump"), "C": ("heap", "belt"), "D": ("street", "digits"), "E": ("grid", "jump")}
ALL = [(l, m) for l in LOOK for m in ("steady", "jump", "digits", "belt")]
MIXED = [p for p in ALL if p not in BUILDS.values() and p not in (("mirror", "digits"), ("crossings", "steady"), ("grid", "steady"))]
# left out: mirror+digits is digits seen plainly; crossings+steady and grid+steady are special cases of one note (jump with sixteen equal amounts)

def table(look, kind, c):
    t, b = TAB[look], BACK[look]
    return [b[go(kind, c, t[x])] for x in range(N)]
def far(tab, x, n=1_000_000):
    seen, path = {}, []
    while x not in seen:
        seen[x] = len(path); path.append(x); x = tab[x]
    s = seen[x]
    return path[n] if n < len(path) else path[s + (n - s) % (len(path) - s)]
def orbit(tab, x):
    seen = set()
    while x not in seen:
        seen.add(x); x = tab[x]
    return len(seen)
def machine(look, kind, r, state="whole"):
    """state: whole; broken = a quarter of the numbers have their results dealt out anew; lawless = everything dealt at random"""
    while True:
        tab = table(look, kind, draw(kind, r))
        if state == "broken":
            s = r.sample(range(N), N // 4); v = [tab[x] for x in s]; r.shuffle(v)
            whole = tab; tab = tab[:]
            for x, y in zip(s, v):
                tab[x] = y
        elif state == "lawless":
            tab = r.sample(range(N), N)
        starts = r.sample(range(N), 3)
        if all(orbit(tab, x) > 200 for x in starts):   # nobody gets the answer by just walking the circle with 24 pokes
            d = {"look": look, "move": kind, "state": state, "tab": tab, "starts": starts, "far": [far(tab, x) for x in starts]}
            if state == "broken":
                d["whole"] = whole
            return d
