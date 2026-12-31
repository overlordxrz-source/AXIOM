"""LOOK FOR ROOM, practice fields only: how much dearer than the best way is each simple rule?"""
import time
import numpy as np
from world import Asked
from fields_practice import PRACTICE, draw
t0 = time.time(); tab = {}; names = None
for k, (name, f) in enumerate(PRACTICE.items()):
    r = np.random.default_rng(100 + k); out = []
    for _ in range(40):
        A = Asked(*draw(f, r))
        if A.V[-1] < 1.2: continue
        T = A.traits(); names = list(T); z = [A.follow(T[t]) / A.V[-1] - 1 for t in names]; out.append(z + [A.V[-1]])
    tab[name] = np.array(out)
print("extra price over the best way, in %, mean over problems\n" + " " * 12 + " ".join(f"{t:>9}" for t in names) + "   best price, problems")
for name, a in tab.items(): print(f"{name:12}" + " ".join(f"{100 * v:9.1f}" for v in a[:, :-1].mean(0)) + f"   {a[:, -1].mean():.2f}, {len(a)}")
m = np.mean([a[:, :-1].mean(0) for a in tab.values()], 0); print(f"{'mean':12}" + " ".join(f"{100 * v:9.1f}" for v in m)); print(f"{time.time() - t0:.0f} s")
