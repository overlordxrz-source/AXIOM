"""share of worlds solved part after part with clean steps only, against S^(2g).  python3 -B onego.py TRIES"""
import random, sys
W = int(sys.argv[1]); r = random.Random("onego"); worst = 0
def S(h, e):
    x = 1.0
    for _ in range(100000):
        y = 1 - (1 - (1 - e)*x)**h
        if abs(y - x) < 1e-12: break
        x = y
    return x
print("h | exceptions | parts | symbols | solved in one go, counted | S^(2g)")
for h in (2, 3, 4, 6):
    for e in (0, .1, .3, .5, .6, .7, .8, .9):
        for g, s in ((1, 200), (3, 200), (3, 31)):
            ok = 0
            for _ in range(W):
                good = True
                for part in range(g):
                    T = [r.sample(range(s), s) for _ in range(h)]; a, b = r.randrange(s), r.randrange(s); seen = {a}; Q = [a]
                    while Q and b not in seen:
                        x = Q.pop()
                        for t in T:
                            if r.random() >= e and t[x] not in seen: seen.add(t[x]); Q.append(t[x])
                    if b not in seen: good = False; break
                ok += good
            th = S(h, e)**(2*g); d = abs(ok/W - th); worst = max(worst, d if s == 200 else 0); print(f"{h} | {e} | {g} | {s} | {ok/W:.3f} | {th:.3f}{'   <-- off by more than .05' if d > .05 else ''}")
print("largest gap with 200 symbols", round(worst, 3))
