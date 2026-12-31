"""EXPLORATORY. Forecast before running: share of functions of 6 things, drawn by lot, whose best ways are one idea: .10."""
import random, sys, time
from collections import Counter
from ideas import *
rnd = random.Random(6); D = Counter(); N = []; t0 = time.time(); over = 0
while sum(D.values()) + over < 100 and time.time() - t0 < 500:
    w, c = logic(6, rnd.getrandbits(64)); P = Problem(w, c, cap=300000); S = tuple(range(64)); N.append(P.N(S))
    try: D[P.count()] += 1
    except OverflowError: over += 1
k = sum(D.values()) + over
print(f"functions of 6 things by lot: {k}; one idea in {D[1] / k:.3f}; middle N {sorted(N)[k // 2]}; D {sorted(D.items())}; too many to count {over} ({time.time() - t0:.0f} s)")
