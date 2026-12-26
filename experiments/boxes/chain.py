"""HRLR, second build (v1): no built-in "looking and moving". Supplied is only: a known solution is a chain of steps, and a stretch of one chain may stand in for a stretch of another.
A step is fixed (a one-to-one table on 0..4095) or open (slots, learn, move: amounts to be learned). A candidate is any chain with exactly one open step that needs at most two exchanges.
The layer tests 24 numbers. A candidate dies at the first contradiction and counts only if it foretold at least three whole results before seeing them (chance: 1 in 4,096 each). Fewer exchanges first."""
import itertools, random
from worlds import *
from layer import MOVERS

class Open:
    def __init__(s, slots, learn, move): s.slots, s.learn, s.move, s.c = slots, learn, move, {}
    def know(s, y, y2):
        k = y * N + y2
        if k not in s.c:
            try:
                d = s.learn(y, y2); s.c[k] = tuple(d.items()) if set(d) == set(s.slots(y)) and s.move(y, d) == y2 else None
            except Exception: s.c[k] = None
        return s.c[k]

def compose(tabs):
    t = list(range(N))
    for g in tabs: t = [g[y] for y in t]
    return t
def inverse(t):
    b = [0] * N
    for x, y in enumerate(t): b[y] = x
    return b

class Shelf:
    """chains: {name: [step, ...]}, a step is a list (table) or an Open. Holds all candidates by number of exchanges."""
    def __init__(s, chains, depth=2, longest=5):
        s.steps, seqs, by_table = [], [], {}
        for name, ch in chains.items():
            q = []
            for st in ch:
                k = tuple(st) if isinstance(st, list) else id(st)
                if k not in by_table: by_table[k] = len(s.steps); s.steps.append(st)
                q.append(by_table[k])
            seqs.append(tuple(q))
        s.open = {i for i, st in enumerate(s.steps) if isinstance(st, Open)}
        parts = {q[i:j] for q in seqs for i in range(len(q)) for j in range(i + 1, len(q) + 1)}
        s.level, seen, now, s.pre, s.post, keys = [], set(), set(seqs), {}, {}, set()
        for d in range(depth + 1):
            seen |= now; new = []
            for q in now:
                o = [i for i, a in enumerate(q) if a in s.open]
                if len(o) == 1:
                    a, m, b = q[:o[0]], q[o[0]], q[o[0] + 1:]; k = (s.table(a, s.pre), m, s.table(b, s.post, True))
                    if k not in keys: keys.add(k); new.append((k, q))
            s.level.append(new)
            if d < depth: now = {q[:i] + p + q[j:] for q in now for i in range(len(q)) for j in range(i + 1, len(q) + 1) for p in parts if len(q) - (j - i) + len(p) <= longest} - seen
        s.tab = {v[0]: v[1] for d in (s.pre, s.post) for v in d.values()}
    def table(s, q, memo, back=False):
        if q not in memo:
            t = compose([s.steps[i] for i in q]); t = inverse(t) if back else t; memo[q] = (hash(tuple(t)), t)
        return memo[q][0]

class Live:
    __slots__ = ("k", "q", "pre", "op", "post", "mem", "n", "told", "d")
    def __init__(s, k, q, S): s.k, s.q, s.pre, s.op, s.post, s.mem, s.n, s.told = k, q, S.tab[k[0]], S.steps[k[1]], S.tab[k[2]], {}, {}, 0
    def see(s, x, fx):
        d = s.op.know(s.pre[x], s.post[fx])
        if d is None: return False
        new = False
        for a, v in d:
            if a not in s.mem: new = True
            elif s.mem[a] != v: return False
        for a, v in d: s.mem[a] = v; s.n[a] = s.n.get(a, 0) + 1
        s.told += not new
        return True
    def table(s):
        back = inverse(s.post); out = []
        for x in range(N):
            y = s.pre[x]
            try: out.append(back[s.op.move(y, s.mem)] if all(a in s.mem for a in s.op.slots(y)) else None)
            except Exception: out.append(None)
        return out

def solve(poke, starts, S, r, budget=24, first=10, need=3):
    """-> (answer or None, how it is built, number of exchanges, why)"""
    seen = {x: poke(x) for x in r.sample(range(N), first)}
    for d, cands in enumerate(S.level):
        live = []
        for k, q in cands:
            c = Live(k, q, S)
            if all(c.see(x, y) for x, y in seen.items()): live.append(c)
        while live and len(seen) < budget:
            c = max(live, key=lambda c: c.told); some = [x for x in r.sample(range(N), 400) if x not in seen]; sl = {x: c.op.slots(c.pre[x]) for x in some}
            miss = max(some, key=lambda x: sum(a not in c.mem for a in sl[x]))
            x = miss if any(a not in c.mem for a in sl[miss]) else max(some, key=lambda x: sum(c.n.get(a, 0) == 1 for a in sl[x]))
            if c.told == 0 and d < len(S.level) - 1 and len(seen) > first + 3 and not any(c.told for c in live): break     # nothing foretold here: look one exchange further
            seen[x] = poke(x); live = [c for c in live if c.see(x, seen[x])]
        good = [c for c in live if c.told >= need]; ans = {}
        for c in good:
            t = c.table()
            try: ans.setdefault(tuple(far(t, s) for s in starts), []).append(c)
            except TypeError: pass
        if len(ans) == 1: (a, cs), = ans.items(); return a, cs[0].q, d, "foretold"
        if good: return None, None, d, "survivors disagree" if ans else "an entry is missing"
    return None, None, None, "nothing foretold it"

# ---------- machines of four forms
def make(form, r, state="whole"):
    """-> machine and the pieces it needs"""
    while True:
        L1, L2 = r.sample(list(LOOK), 2); mv = r.choice(["steady", "jump", "digits", "belt"])
        if form == "one": L1, mv = BUILDS[r.choice(list(BUILDS))]
        if form == "two": L1, mv = r.choice(MIXED)
        a = TAB[L1]; b = a
        if form == "in-out": b = TAB[L2]
        if form == "stacked": a = b = compose([TAB[L1], TAB[L2]])
        c = draw(mv, r); back = inverse(b); tab = [back[go(mv, c, a[x])] for x in range(N)]
        if state == "broken":
            s = r.sample(range(N), N // 4); v = [tab[x] for x in s]; r.shuffle(v)
            for x, y in zip(s, v): tab[x] = y
        if state == "lawless": tab = r.sample(range(N), N)
        st = r.sample(range(N), 3)
        if all(orbit(tab, x) > 200 for x in st):
            return dict(form=form, looks=[L1] + ([L2] if form in ("in-out", "stacked") else []), move=mv, state=state, tab=tab, starts=st, far=[far(tab, x) for x in st])
def shelf_for(m, r, lack=False):
    """builds on the shelf (four of the five), with every piece needed or, if lack, with one needed piece missing"""
    has = lambda sh: {BUILDS[b][0] for b in sh} >= set(m["looks"]) and m["move"] in {BUILDS[b][1] for b in sh}
    ok = [sh for k in (4, 3) for sh in itertools.combinations(BUILDS, k) if has(sh) != lack and (k == 4 or lack)]
    if lack:      # a piece that is not really lacking: steady is jump with equal amounts; mirror next to digits is digits again
        ok = [sh for sh in ok if not (m["move"] == "steady" and m["move"] not in {BUILDS[b][1] for b in sh} and "jump" in {BUILDS[b][1] for b in sh}) and not (m["move"] == "digits" and m["form"] != "in-out" and m["looks"][-1] == "mirror")]
    return r.choice([s for s in ok if len(s) == max(map(len, ok))]) if ok else None
def own_chains():
    """written by us, only to test this program: note k -> looking, moving, back"""
    return {b: [TAB[l], Open(**MOVERS[m]), BACK[l]] for b, (l, m) in BUILDS.items()}
