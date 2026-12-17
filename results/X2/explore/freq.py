"""Exploratory, post hoc, n=3 bodies. Which Z_48 frequencies does each trained body's embedding use?
Prediction written before running: body 3101 (weakest transfer) uses fewer frequencies of full order 48 (p=.6)."""
import math, torch
import numpy as np
for s in (3101, 3102, 3103):
    E = torch.load(f'results/X2/main/A_{s}.pt')['emb'].double().numpy()
    P = (abs(np.fft.fft(E, axis=0))**2).sum(1); P = P/P[1:].sum()
    f = {k: P[k]+(P[48-k] if k != 24 else 0) for k in range(1, 25)}
    top = sorted(f.items(), key=lambda q: -q[1]); used = [(k, 48//math.gcd(k, 48), round(v, 3)) for k, v in top if v > .03]
    print(s, 'frequencies with >3% power (k, order, share):', used, '| full order:', sum(o == 48 for _, o, _ in used), '| power in order 48:', round(sum(v for k, v in f.items() if math.gcd(k, 48) == 1), 3))
