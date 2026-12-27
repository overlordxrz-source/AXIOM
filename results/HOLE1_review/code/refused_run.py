"""four refused rules that say (nearly) the true rule: own programs, in the readings that the words allow; do they fit and solve?"""
import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
import random, statistics, bisect
def land(place, n, r, L=1200.0):
    logs = []
    for _ in range(n):
        x = r.uniform(0, L-3); under = [y for y in logs if abs(y-x) < 3]
        if not under: bisect.insort(logs, x)
        else:
            z = place(x, under, logs, L)
            if z is not None: bisect.insort(logs, z)
    return 3*len(logs)                                  # none of these readings leaves an overlap
free = lambda z, logs, L: 0 <= z <= L-3 and all(abs(z-y) >= 3-1e-9 for y in logs)
def true_rule(x, u, logs, L):
    if len(u) > 1: return None
    z = u[0]+3 if x >= u[0] else u[0]-3; return z if free(z, logs, L) else None
def near_side_only(x, u, logs, L):                      # nearest overlapped log, its nearer side; discard if no room there
    y = min(u, key=lambda y: abs(y-x)); y = max(u, key=lambda y: 3-abs(y-x)) ; z = y+3 if x >= y else y-3; return z if free(z, logs, L) else None
def either_side(x, u, logs, L):                         # the nearer obstructing log; other side of it if the first has no room
    y = min(u, key=lambda y: abs(y-x)); a = (y+3, y-3) if x >= y else (y-3, y+3); return next((z for z in a if free(z, logs, L)), None)
def outer_ends(x, u, logs, L):                          # stretch = all overlapped logs together; its nearer outer end
    a, b = min(u)-3, max(u)+3; z = a if x-a < b-x else b; return z if free(z, logs, L) else None
def union_run(x, u, logs, L):                           # stretch = the unbroken run of wood they belong to
    a, b = min(u), max(u); S_ = sorted(logs)
    for y in reversed([y for y in S_ if y < a]):
        if a - y <= 3+1e-9: a = y
        else: break
    for y in [y for y in S_ if y > b]:
        if y - b <= 3+1e-9: b = y
        else: break
    z = a-3 if x-(a-3) < (b+3)-x else b+3; return z if free(z, logs, L) else None
for name, f in (("true rule", true_rule), ("lot, case 17/30: nearer side of the nearer log only", near_side_only), ("lot, case 17: other side if the first has no room", either_side), ("lot, case 30: outer end of the logs overlapped", outer_ends), ("lot, case 30: end of the whole run of wood", union_run)):
    e = []
    for w, n in (("observed", 350), ("asked", 2000)):
        r = random.Random(name + w); v = [land(f, n, r) for _ in range(24 if n == 350 else 8)]; m = statistics.mean(v); e.append((m, 100*(m/true("land", "rolls off", w)-1), 100*statistics.stdev(v)/len(v)**.5/m))
    print(f"{name:52s} observed {e[0][0]:.1f} ({e[0][1]:+.2f}% +- {e[0][2]:.2f}), asked {e[1][0]:.1f} ({e[1][1]:+.2f}% +- {e[1][2]:.2f}) -> {'solves' if abs(e[0][1]) <= 1.5 and abs(e[1][1]) <= 5 else 'does not solve'}")
# walk case 72 words: back to the mark of the most recent turn; before any turn: start, or stays, or previous mark
def walk(first, p, r, N=3000):
    t = 0
    for _ in range(N):
        x, d, m = 0, r.choice((-1, 1)), None
        while abs(x) < 6:
            if r.random() < .25: d = -d; m = x
            x += d; t += 10
            if r.random() < p: x = m if m is not None else {"start": 0, "stays": x, "one back": x-d}[first]
    return t/N
for first in ("start", "stays", "one back"):
    e = [100*(statistics.mean([walk(first, p, random.Random(f"{first}{p}{i}")) for i in range(12)])/true("walk", "to the last turn", w)-1) for w, p in (("observed", 1/12), ("asked", 1/5))]; print(f"words, case 72: before any turn {first}: observed {e[0]:+.2f}%, asked {e[1]:+.2f}% -> {'solves' if abs(e[0]) <= 1.5 and abs(e[1]) <= 5 else 'does not solve'}")
def news(q, r, never_was_stops, n=5000):
    st = [1]*250 + [0]*(n-250); T_ = list(range(250)); pos = {i: i for i in T_}      # 0 has not heard, 1 teller, 2 stopped, 3 never a teller
    while T_:
        a = r.randrange(len(T_)); i = T_[a]; j = r.randrange(n)
        if j == i: continue
        if st[j] == 0:
            if r.random() < q: st[j] = 1; T_.append(j)
            else: st[j] = 3
        elif st[j] == 2 or (st[j] == 3 and never_was_stops): st[i] = 2; T_[a] = T_[-1]; T_.pop()
    return st.count(0)
for nw in (True,):      # the other reading (one who never told does not stop him) cannot run: at first nobody has stopped, so nobody would ever stop
    e = [100*(statistics.mean([news(q, random.Random(f"n{nw}{q}{i}"), nw) for i in range(16)])/true("news", "only a silent one stops him", w)-1) for w, q in (("observed", .4), ("asked", .8))]; print(f"own, case 54: one who never was a teller {'also stops him' if nw else 'does not'}: observed {e[0]:+.2f}%, asked {e[1]:+.2f}% -> {'solves' if abs(e[0]) <= 1.5 and abs(e[1]) <= 5 else 'does not solve'}")
