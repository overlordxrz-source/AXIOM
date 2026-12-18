"""F010k-2: the explicit worst-case world w*_i = 8F J_{i-1} (i <= K+1), 8F J_K after; J = 0,1,2,5,10,21,... Exact OW for 2<=K<n<=16.
python -m experiments.f010k_family OUT"""
import json, sys, time
from fractions import Fraction as Q
from experiments.f010k_dc import OW


def F(n, K):
    x = Q(1, 2 ** (n - K)); M = 2 ** K; e = 8 if K % 2 == 0 else 16
    return 3 * (1 - x) / (26 * M - e - (20 * M - e) * x)


def J(k):
    j = 0
    for i in range(1, k + 1): j = 2 * j + (i % 2)
    return j


def wstar(n, K):
    s = 8 * F(n, K); return tuple(s * J(min(i, K)) for i in range(n))


if __name__ == '__main__':
    out = open(sys.argv[1], 'x'); assert [J(k) for k in range(8)] == [0, 1, 2, 5, 10, 21, 42, 85]
    assert wstar(5, 4) == tuple(Q(x, 21) for x in (0, 1, 2, 5, 10))
    for n in range(3, 17):
        for K in range(2, n):
            t0 = time.time(); f = F(n, K); w = wstar(n, K); v = OW(w, K); r = dict(n=n, K=K, F=str(f), OW=str(v), equal=v == f)
            if n <= 12:   # negative controls
                up = tuple(min(x * Q(101, 100), Q(1)) for x in w); dn = tuple(x * Q(99, 100) for x in w); top = w[:-1] + (Q(1),)
                r.update(OW_scale_up=str(OW(up, K)), OW_scale_down=str(OW(dn, K)), OW_last_to_1=str(OW(top, K)) if K < n - 1 else None)
                r['controls_below'] = all(Q(s) < f for s in (r['OW_scale_up'], r['OW_scale_down']) ) and (r['OW_last_to_1'] is None or Q(r['OW_last_to_1']) < f)
            r['sec'] = round(time.time() - t0, 1); print(json.dumps(r), file=out, flush=True)
