"""LOOK2, afterwards: a fixed list is as good as any way of asking exactly when the number of settings is 2 to the power of (length of the shortest list).  Checked on every case.  python3 power2.py"""
import random, numpy as np; from three import W; from cheapest import costs, networks, sort
for n, k, seed in ((5, 120, 1), (6, 300, 2), (7, 60, 3)):
    rules = [R for R in W if 2 <= len(R) <= 7]; N, A, S, D = costs(n, networks(n, k, random.Random(seed)), rules); u = N >= 3; L = sort(N, A, S, D); d = np.zeros_like(D); d[u] = np.rint(D[u]/N[u]); p = N == 2**d; two = np.log2(np.where(u, N, 2)) % 1 == 0
    print(n, "cases", u.sum(), "| list is best", (L[u] == 1).sum(), "| settings = 2^length", p[u].sum(), "| the two agree in", ((L == 1) == p)[u].sum(), "| count is a power of two", two[u].sum(), "of these list best", (L[u & two] == 1).sum())
