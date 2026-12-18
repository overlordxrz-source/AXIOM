import sys, time, json
from fractions import Fraction as Q
sys.path.insert(0, '/Users/overlord/Projects/AXIOM')
from experiments.f010k_family import F, wstar
from experiments.f010i_oneworld import lb1
lam = lambda k: Q(1, 2 ** (k + 1))
qs = {Q(k, 120) for k in range(121)} | {Q(1, 4) / (sum(lam(k) for k in range(1, m + 1)) + Q(1, 4)) for m in range(1, 9)}
qs |= {1 - q for q in list(qs)}
for n, K in ((7, 4),):
    t0 = time.time(); w = wstar(n, K); pts = (Q(0),) + w + (Q(1),)
    ts = sorted({a + q * (b - a) for a in pts for b in pts if b > a for q in qs})
    v = lb1(w, K, ts, Q); print(json.dumps(dict(check='Q2 post hoc: lb1 on w*, t set adds the no-information worst points', n=n, K=K, lb1=str(v), F=str(F(n, K)), equal=v == F(n, K), n_t=len(ts), sec=round(time.time() - t0))), flush=True)
