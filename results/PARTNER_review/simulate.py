"""The policies of the note, played with exact random integers; the policy sees only what it pays for."""
import random
random.seed(20261227); BIG = 10**12
class Game:
    def __init__(g, r, kind, lo=0, hi=BIG, far=None):
        d = lambda: random.randint(lo, hi); g.r = r; g.n = 0; g.seen = set(); a, b = d(), d(); g.v = {}; g.x = []
        for i in (1, 2):
            if i == 2:
                e = far or d
                if kind in ('B', 'N'): a = e()
                if kind in ('A', 'N'): b = e()
            x = d(); g.x.append(x); y = [d() for _ in range(r-1)]; y.insert(random.randrange(r), x+b-sum(y)); z = [d() for _ in range(r-1)]; z.insert(random.randrange(r), x+a-sum(z))
            for j in range(r): g.v['y', i, j+1] = y[j]; g.v['z', i, j+1] = z[j]
            g.v['A', i] = a + sum((j+1)*c for j, c in enumerate(y)); g.v['B', i] = b + sum((j+1)*c for j, c in enumerate(z))
    def __call__(g, *k):
        if k not in g.seen: g.seen.add(k); g.n += 1
        return g.v[k]
    def all(g, s, i): return [g(s, i, j+1) for j in range(g.r)]
def ya(g, i): y = g.all('y', i); return sum(y), g('A', i) - sum((j+1)*c for j, c in enumerate(y))       # x+b, a
def zb(g, i): z = g.all('z', i); return sum(z), g('B', i) - sum((j+1)*c for j, c in enumerate(z))       # x+a, b
def strangers(g):                       # policy for "partner or none"
    s1, a1 = ya(g, 1); s2, a2 = ya(g, 2); x1 = sum(g.all('z', 1)) - a1
    if a1 != a2: return x1, sum(g.all('z', 2)) - a2
    return x1, s2 - (s1 - x1)
def halves(g):                          # policy for "partner, half partner or none"
    s1, a1 = ya(g, 1); x1 = sum(g.all('z', 1)) - a1; b1 = s1 - x1; y2 = g.all('y', 2); t2 = sum(g.all('z', 2))
    if sum(y2) - b1 == t2 - a1: return x1, t2 - a1
    return x1, t2 - (g('A', 2) - sum((j+1)*c for j, c in enumerate(y2)))
def joint(g): s1, a = ya(g, 1); t2, b = zb(g, 2); return s1 - b, t2 - a
def joint_law(g):                       # strangers' offsets come from another range (>= 10^14): the joint plan sees it for nothing
    s1, a = ya(g, 1); t2, b = zb(g, 2)
    if b < 10**14: return s1 - b, t2 - a
    return sum(g.all('z', 1)) - a, sum(g.all('y', 2)) - b
def run(name, pol, r, kind, n=3000, **k):
    bad = 0; c = set()
    for _ in range(n): g = Game(r, kind, **k); ans = pol(g); bad += tuple(ans) != tuple(g.x); c.add(g.n)
    print(f'{name:34s} r={r} world {kind}: wrong {bad}/{n}, readings {sorted(c)}')
for r in (2, 3, 5):
    print(f'-- r={r}: 2r+2={2*r+2} 3r+2={3*r+2} 4r+1={4*r+1} 4r+2={4*r+2}')
    for nm, pol in (('policy partner-or-none', strangers), ('policy with half partners', halves), ('joint plan, told partner', joint)):
        for k in 'PABN': run(nm, pol, r, k)
print('-- coincidences: offsets and all else drawn from 0..9 (probability 1 no longer holds)'); [run('policy partner-or-none, small', strangers, 3, k, lo=0, hi=9) for k in 'PN']; [run('policy with half partners, small', halves, 3, k, lo=0, hi=9) for k in 'PABN']
print('-- strangers whose offsets follow ANOTHER continuous law'); far = lambda: random.randint(10**14, 2*10**14); [run('joint plan reading the law', joint_law, r, k, far=far) for r in (2, 3) for k in 'PN']
print('-- hint of price t bought first, share p of pairs are partners, r=3, strangers possible: mean cost with hint, without')
for p in (1, .5, .1):
    for t in (.2, 1, 2, 2.9): w = p*(8+t)+(1-p)*(14+t); o = p*11+(1-p)*14; print(f'   p={p} t={t}: {w:.2f} {o:.2f}', 'pays' if w < o-1e-9 else 'does not pay', '| p*r =', round(p*3, 2))
