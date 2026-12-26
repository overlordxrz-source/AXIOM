"""CHAIN1's solver with one fault removed (found 27 December, 00:18, after its cells were read; the registered result stays with chain.solve):
there, moving on to more exchanges threw away candidates that were not contradicted but had foretold nothing yet (moves with many amounts, like digits). Here they are kept."""
from chain import *
def solve2(poke, starts, S, r, budget=24, first=10, need=3):
    seen = {x: poke(x) for x in r.sample(range(N), first)}; held = []
    for d, cands in enumerate(S.level):
        live = list(held)
        for k, q in cands:
            c = Live(k, q, S); c.d = d
            if all(c.see(x, y) for x, y in seen.items()): live.append(c)
        while live and len(seen) < budget:
            c = max(live, key=lambda c: c.told); some = [x for x in r.sample(range(N), 400) if x not in seen]; sl = {x: c.op.slots(c.pre[x]) for x in some}
            miss = max(some, key=lambda x: sum(a not in c.mem for a in sl[x]))
            x = miss if any(a not in c.mem for a in sl[miss]) else max(some, key=lambda x: sum(c.n.get(a, 0) == 1 for a in sl[x]))
            if c.told == 0 and d < len(S.level) - 1 and len(seen) > first + 3: break
            seen[x] = poke(x); live = [c for c in live if c.see(x, seen[x])]
        held = live
        good = [c for c in live if c.told >= need]; ans = {}
        for c in good:
            t = c.table()
            try: ans.setdefault(tuple(far(t, s) for s in starts), []).append(c)
            except TypeError: pass
        if len(ans) == 1: (a, cs), = ans.items(); return a, cs[0].q, d, "foretold"
        if good: return None, None, d, "survivors disagree" if ans else "an entry is missing"
    return None, None, None, "nothing foretold it"
