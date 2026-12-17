"""F010g: F010f's attack, seeded at the analytic extremal level. Epsilon 1/5. JSON to stdout."""
import json
import sys
import numpy as np
from experiments import f010f as f


def extremal(P, n, k):
    """Barycentric point: u alternates, so each price sits at the end of its interval; a_p.. at the top (=2)."""
    L = P['L']; p = k+1; M = 2.**(k+2); S = 1/P['low']
    w = np.r_[2/L[:p-1], M+1/L[p-1:].sum()]/S
    e = np.r_[0, np.cumsum(w)]
    a = np.array([e[i+1] if (p-1-i) % 2 == 0 else e[i] for i in range(p)]+[1.]*(n-p))
    b = np.diff(np.r_[0, a, 1])                                    # gaps = barycentric weights, vertex r has last r prices high
    return b[::-1]


def seeded(P, n, k, rng):
    x0 = extremal(P, n, k); top = f.attack(P, rng, 900, 8, 200)
    assert np.allclose(x0.sum(), 1) and (x0 >= -1e-12).all()
    for i in range(40):
        a = 0 if i == 0 else 10**rng.uniform(-4, 0)
        y = rng.dirichlet(np.full(n+1, .3)) if i % 2 else np.eye(n+1)[0]
        x = (1-a)*x0+a*y; v, t = f.value(P, x); step = .1
        for _ in range(120):
            z = np.clip(x*(1+step*rng.normal(size=n+1)), 0, None); z /= z.sum(); u, s = f.value(P, z)
            if u > v: x, v, t = z, u, s
            else: step = max(step*.95, 1e-5)
        if v > top[0]: top = (v, x, t)
    return top


def main():
    out = {}
    for n in range(4, 11):
        for k in range(1, n-1):
            P = f.setup(n, k, 0.)
            if P['old'] <= P['low']*(1+1e-12) or k > 7: continue
            for eps in (0., .2)+((.3,) if (n, k) == (7, 3) else ()):
                P = f.setup(n, k, eps); v, x, t = seeded(P, n, k, np.random.default_rng(707+10*n+k))
                out[f'{n},{k},{eps}'] = r = dict(found=v, lower=float(P['low']), old_upper=float(P['old']), over=float(v-P['low']), ratio=float(v/P['low']), t=1+t)
                print(n, k, eps, r, file=sys.stderr, flush=True)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
