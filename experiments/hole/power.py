"""How often the limits of HOLE1 are met: about 78 cases (first list fails) in 12 kinds, one answer an arm; versions differ in how easily their rule is found"""
import numpy as np; g = np.random.default_rng(3); n0 = np.array([5, 6, 6, 5, 3, 3, 2, 2, 3, 3, 4, 2])*2; n0 = (n0*78/n0.sum()).round().astype(int); from scipy.stats import t as T
def ci(d, k):
    n = np.bincount(k, minlength=12); m = d.mean(); s = np.bincount(k, d - m, 12); u = (n > 0).sum(); se = (u/(u - 1)*(s**2).sum())**.5/len(d); q = T.ppf(.975, u - 1); return m, m - q*se, m + q*se
def verdict(again, inner, lot, k):
    a, b = ci(inner - again, k), ci(inner - lot, k)
    return "YES" if a[0] >= .15 and a[1] > 0 and b[0] >= .10 and b[1] > 0 else "ANY FAR NOTES" if a[0] >= .15 and a[1] > 0 else "NO" if a[2] < .15 else "NOT SETTLED"
def one(pa, pi, pl, spread):
    k = np.repeat(np.arange(12), n0); e = g.normal(0, spread, 12)[k]; f = lambda p, w: (g.random(len(k)) < 1/(1 + np.exp(-(np.log(p/(1 - p))*1.1 + e + g.normal(0, w, 12)[k])))).astype(float); return verdict(f(pa, .3), f(pi, .5), f(pl, .3), k)
if __name__ == "__main__":
    for name, p in {"nothing helps": (.25, .25, .25), "far idea helps a little": (.25, .37, .27), "far idea helps": (.25, .5, .28), "far idea helps much": (.25, .6, .28), "any far notes help": (.25, .5, .5)}.items():
        v = [one(*p, .8) for _ in range(1500)]; print(f"{name:26s}", {q: round(np.mean([x == q for x in v]), 2) for q in ("YES", "ANY FAR NOTES", "NO", "NOT SETTLED")})
