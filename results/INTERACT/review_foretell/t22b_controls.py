"""Controls for 22(b): (i) n = 2: no saving; (ii) a second coincidence (rho's coefficient of e_0 zero) changes a smaller group."""
import random
from t22b import build, true_prices, Q
rnd = random.Random(11)
N, R = build(rnd, 3, 2, True); tp = true_prices(R, 3, N); print("n=2 coincidence: whole group", tp[7], "(kn = 6)")
N, R = build(rnd, 3, 3, True); t, t2 = R[-2], R[-1]; lam = t2[N - 2] * pow(t[N - 2], Q - 2, Q) % Q; t2[0] = t[0] * lam % Q
tp = true_prices(R, 3, N); print("k=3 n=3, also rho_0 = 0: prices", {bin(a)[2:].zfill(3)[::-1]: tp[a] for a in range(1, 8)})
