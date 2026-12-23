"""Own check of the review of CARRIED_OVER.md: bills for longer ways, false rewarded steps, parity by elimination, surprise against tries."""
import numpy as np
r = np.random.default_rng(5); b = 360.5
print('whole bill of 20 fields, with / without carrying over'); [print(f'  {l} bits:', *[f'{n} problems {(2 ** l * b + b * (20 * n - 1)) / (20 * (2 ** l * b + b * (n - 1))):.2f};' for n in (10 ** 3, 10 ** 4, 10 ** 6)]) for l in (np.log2(966), 20, 30)]
print('three rungs of 1,024, f false but rewarded choices per rung, full breadth:', {f: 1024 * (1 + (1 + f) + (1 + f) ** 2) for f in (0, 10, 102)})
need, agree = [], []
for t in range(300):
    s = r.integers(0, 2, 30); s[0] = 1; rows = []; m = 0
    while len(rows) < 30:
        v = r.integers(0, 2, 30); m += 1
        for u in rows: v = v ^ u if v[np.argmax(u)] else v
        if v.any(): rows.append(v)
    need.append(m); X = r.integers(0, 2, (4000, 30)); q = s.copy(); q[r.integers(30)] ^= 1; agree.append(((X @ s) % 2 == (X @ q) % 2).mean())
print(f'even/odd over 30 places: solved examples until elimination has the answer, mean {np.mean(need):.1f}; a rule wrong in one place agrees with {np.mean(agree):.3f} of answers')
for nm, conc, N in (('peaked', .02, 200), ('middle', .2, 200), ('flat', 2., 200), ('nearly flat', 20., 200)):
    out = []
    for rep in range(12):
        P = r.dirichlet(np.full(N, conc), 1024) + 1e-12; P /= P.sum(1, keepdims=True); k = 0; S = r.choice(N, 300, p=P[k]); lw = np.zeros(1024); su = lt = tf = tm = 0; rk = np.argsort(np.argsort(-P[k]))
        for s in S: w = np.exp2(lw - lw.max()); Q = w @ P / w.sum(); a, c = 1 + (Q > Q[s]).sum(), 1 + rk[s]; su += np.log2(P[k, s] / Q[s]); lt += np.log2(a / c); tf += a; tm += c; lw += np.log2(P[:, s])
        out.append((su, lt, tf / tm))
    print(f'1,024 ways of 10 bits, 300 problems, {nm}: surprise saved {np.mean([x[0] for x in out]):.1f} bits, doublings of tries saved {np.mean([x[1] for x in out]):.1f}, total tries fresh / with M {np.mean([x[2] for x in out]):.2f}')
