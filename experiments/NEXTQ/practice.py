"""Practice fields only: floor, simple measure, sampled measure, list made at the start, network trained on the other fields or on its own field."""
import time
import numpy as np
from world import Asked
from fields_practice import PRACTICE, draw
from learn import sample, train
t0 = time.time(); P = {}; D = {}
for k, (name, f) in enumerate(PRACTICE.items()):
    r = np.random.default_rng(200 + k); P[name] = []; D[name] = []
    while len(P[name]) < 40:
        A = Asked(*draw(f, r)); 
        if A.V[-1] >= 1.2: P[name].append(A)
    while len(D[name]) < 80:
        A = Asked(*draw(f, r))
        if A.V[-1] >= 1.2: D[name].append(sample(A, r))
print("mean price; extra in % of the best: by lot | measure | gain | from 10, 30, 100 worlds | list at the start | look2 | net, other fields | net, own field")
R = []
for name, As in P.items():
    r = np.random.default_rng(9); other = train([d for m in D if m != name for d in D[m]]); own = train(D[name]); Z = []
    for A in As:
        T = A.traits(); b = A.V[-1]
        Z.append([A.lot(), A.follow(T["infl"]), A.follow(T["gain"])] + [A.follow(A.sampled(K, r)) for K in (10, 30, 100)] + [A.list_(T["infl"][-1]), A.follow(T["look2"]), A.follow(other(A)), A.follow(own(A))])
        Z[-1] = [100 * (z / b - 1) for z in Z[-1]] + [b]
    Z = np.array(Z); m = Z.mean(0); R.append(m); print(f"{name:11} {m[-1]:.2f} | " + " | ".join(f"{v:6.2f}" for v in m[:-1]), f"  share of the avoidable got by the measure {1 - m[1] / m[0]:.2f}", flush=True)
m = np.mean(R, 0); print(f"{'mean':11} {m[-1]:.2f} | " + " | ".join(f"{v:6.2f}" for v in m[:-1])); print(f"{time.time() - t0:.0f} s")
