"""HRLR, first build (v0): a space of runnable structures. A structure = look(x) and a move given by slots(y), learn(y,y2), move(y,mem).
slots(y): names of the memory entries the rule consults at y. learn(y,y2): {slot: value} that this stroke would need. move(y,mem): the result.
The layer pokes, throws out what is contradicted, wants repeated slots to agree (foretelling), fills the missing slots, answers or says UNKNOWN."""
import random
from worlds import N, far

def tables(looks):
    out = {}
    for k, f in looks.items():
        try:
            t = [int(f(x)) for x in range(N)]
        except Exception:
            continue
        if sorted(t) == list(range(N)):
            b = [0] * N
            for x, y in enumerate(t):
                b[y] = x
            out[k] = (t, b)
    return out

class Cand:
    def __init__(s, name, look, mover):
        s.name, (s.t, s.b), s.m, s.mem, s.n, s.agree, s.dead = name, look, mover, {}, {}, 0, None
    def see(s, x, fx):
        if s.dead:
            return
        try:
            y, y2 = s.t[x], s.t[fx]
            new = s.m["learn"](y, y2)
            if set(new) != set(s.m["slots"](y)) or s.m["move"](y, new) != y2:
                s.dead = (x, "this stroke fits no setting"); return
            for k, v in new.items():
                if k in s.mem and s.mem[k] != v:
                    s.dead = (x, s.foretell(x)); return
                s.agree += k in s.mem
                s.mem[k] = v; s.n[k] = s.n.get(k, 0) + 1
        except Exception as e:
            s.dead = (x, "error " + type(e).__name__)
    def foretell(s, x):
        try:
            y = s.t[x]
            return s.b[s.m["move"](y, s.mem)] if all(k in s.mem for k in s.m["slots"](y)) else None
        except Exception:
            return None

def solve(poke, starts, looks, movers, r, pairs=None, budget=24, first=10, need=2):
    """pairs: which (look, move) may be combined; None = all. Returns (answer or None, name, why)"""
    lt = tables(looks)
    C = [Cand((l, m), lt[l], movers[m]) for l in lt for m in movers if pairs is None or (l, m) in pairs]
    left, seen = budget, set()
    def do(x):
        nonlocal left
        left -= 1; seen.add(x); fx = poke(x)
        for c in C:
            c.see(x, fx)
    for x in r.sample(range(N), first):
        do(x)
    last = None
    while left:
        live = [c for c in C if not c.dead]
        if not live:
            return None, None, "every structure is contradicted"
        c = max(live, key=lambda c: c.agree)
        last = c
        cand = [x for x in r.sample(range(N), 400) if x not in seen]
        sl = {x: c.m["slots"](c.t[x]) for x in cand}
        missing = max(cand, key=lambda x: sum(k not in c.mem for k in sl[x]))
        if c.agree >= need and any(k not in c.mem for k in sl[missing]):
            do(missing)            # fill what the rule still has to know
        elif c.agree >= need:
            do(max(cand, key=lambda x: sum(c.n.get(k, 0) == 1 for k in sl[x])))   # test entries seen only once
        else:
            do(cand[0])
    live = [c for c in C if not c.dead and c.agree >= need]
    if not live:
        return None, None, "no structure foretold anything" if any(not c.dead for c in C) else "every structure is contradicted"
    ans = {}
    for c in live:
        tab = [c.foretell(x) for x in range(N)]
        a = []
        for s in starts:
            try:
                a.append(far(tab, s))
            except TypeError:
                a.append(None)
        if None not in a:      # a wider rule with unfilled entries does not speak
            ans.setdefault(tuple(a), []).append(c)
    if len(ans) != 1:
        return None, None, "survivors disagree" if ans else "an entry is missing"
    (a, cs), = ans.items()
    return a, max(cs, key=lambda c: c.agree).name, "foretold"

# reference structures, written by us: only for the check whether the machines can be told apart at all
from worlds import LOOK
digs = lambda y: (y >> 8, (y >> 4) & 15, y & 15)
MOVERS = {
    "steady": dict(slots=lambda y: ["c"], learn=lambda y, z: {"c": (z - y) % N}, move=lambda y, m: (y + m["c"]) % N),
    "jump": dict(slots=lambda y: [y % 16], learn=lambda y, z: {y % 16: (z - y) % N}, move=lambda y, m: (y + m[y % 16]) % N),
    "digits": dict(slots=lambda y: list(enumerate(digs(y))), learn=lambda y, z: dict(zip(enumerate(digs(y)), digs(z))), move=lambda y, m: sum(m[k] << s for k, s in zip(enumerate(digs(y)), (8, 4, 0)))),
    "belt": dict(slots=lambda y: [digs(y)[1]], learn=lambda y, z: {digs(y)[1]: (digs(z)[0] - digs(y)[2]) % 16}, move=lambda y, m: ((digs(y)[2] + m[digs(y)[1]]) % 16) << 8 | digs(y)[0] << 4 | digs(y)[1]),
}
