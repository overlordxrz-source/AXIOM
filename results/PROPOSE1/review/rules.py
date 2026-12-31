"""Reviewer's simple orders, no learning. Same worlds as life.py (same seeds). rules.py SEED0 SEED1 W0 W1 out names..."""
import sys, os, time, numpy as np
sys.path.insert(0, os.path.abspath('../../../experiments/PROPOSE1')); sys.argv0 = sys.argv
import life as F; from life import *; from world import *
F_ = '../frozen_order.json'
import json; FR = [tuple(q) for q in json.load(open(F_))]; RANK = {q: i for i, q in enumerate(FR)}
LET = np.array([k[-3] for k in KIND]); OPS = np.array([k[-2] for k in KIND]); HALF = np.array([k[-1] for k in KIND]); FORM = np.array([k[1] for k in KIND])
def first(t):
    st, out = [t], []
    while st:
        u = st.pop()
        if u < 3: out.append(u) if u not in out else None
        else: st += [R[u], L[u]]
    return int(out == list(range(len(out))))
CAN = np.array([first(t) for t in range(T)])
def rr(seed, bysize):                                      # round-robin over kinds
    r = np.random.default_rng(seed); M = {q: list(r.permutation(m)) for q, m in MEMBERS.items()}; out = []
    for sizes in ([[0], [1], [2], [3]] if bysize else [[0, 1, 2, 3]]):
        G = [M[q][:] for q in sorted(M) if q[0] in sizes]
        while G:
            for g in G: out.append(int(g.pop()))
            G = [g for g in G if g]
    return out
def by(key, seed): r = np.random.default_rng(seed).random(T); return sorted(range(T), key=lambda t: (*key(t), r[t]))
s = SIZE
KEYS = {
 'random': lambda t: (s[t],),
 'few letters': lambda t: (s[t], LET[t]),
 'few ops': lambda t: (s[t], OPS[t]),
 'halves first': lambda t: (s[t], -HALF[t]),
 'letters, ops': lambda t: (s[t], LET[t], OPS[t]),
 'ops, letters': lambda t: (s[t], OPS[t], LET[t]),
 'len3 few letters': lambda t: (s[t], LET[t] if s[t] == 3 else 0),
 'len2 many, len3 few letters': lambda t: (s[t], LET[t] if s[t] == 3 else -LET[t]),
 'many letters': lambda t: (s[t], -LET[t]),
 'len3 letters+ops': lambda t: (s[t], LET[t] + OPS[t] if s[t] == 3 else 0),
 'len3 letters, ops': lambda t: (s[t], (LET[t], OPS[t]) if s[t] == 3 else (0, 0)),
 'canonical letters': lambda t: (s[t], -CAN[t]),
 'canonical, len3 few letters': lambda t: (s[t], -CAN[t], LET[t] if s[t] == 3 else 0),
 'len3 few letters, canonical': lambda t: (s[t], (LET[t], -CAN[t]) if s[t] == 3 else (0, -CAN[t])),
 'len2 many letters': lambda t: (s[t], -LET[t] if s[t] < 3 else 0),
 'canonical, len2 many, len3 few': lambda t: (s[t], -CAN[t], LET[t] if s[t] == 3 else -LET[t]),
 'len2 many, len3 few, canonical': lambda t: (s[t], LET[t] if s[t] == 3 else -LET[t], -CAN[t]),
 'len2 many, len3 halves, few': lambda t: (s[t], (-HALF[t], LET[t]) if s[t] == 3 else (-LET[t], 0)),
 'canonical, many letters': lambda t: (s[t], -CAN[t], -LET[t]),
 'many letters, canonical': lambda t: (s[t], -LET[t], -CAN[t]),
 'frozen, canonical inside': lambda t: (RANK[KIND[t]], -CAN[t]),
 'frozen, shuffled inside': lambda t: (RANK[KIND[t]],)}
def order(name):
    n, _, sd = name.partition('@'); sd = int(sd or 0)
    if n == 'frozen': return [t for q in FR for t in MEMBERS[q]]
    if n == 'old random': return BYSIZE
    if n == 'old letters': return LETTERS
    if n == 'round-robin in size': return rr(sd, True)
    if n == 'round-robin': return rr(sd, False)
    return by(KEYS[n], sd)
def one(a):
    seed, W0, W1, names, tgt = a; r = np.random.default_rng(seed); met = set(); O = {n: order(n) for n in names}; out = []
    for i in range(W1):
        w = Made(r, met, formula if i < 20 else foreign)
        if i < W0: continue
        row = []
        for n in names: w.reset(); sort_terms(w, O[n], tgt); row.append([next((x for x, q in w.curve if q >= a_ - 1e-9), w.bill) for a_ in (.5, .8, .9, .95, .99) if a_ <= tgt])
        out.append(row)
    return out
if __name__ == '__main__':
    s0, s1, W0, W1 = map(int, sys.argv[1:5]); out = sys.argv[5]; tgt = float(sys.argv[6]); names = sys.argv[7:]; t0 = time.time()
    with Pool(6) as P: Z = np.array(P.map(one, [(x, W0, W1, names, tgt) for x in range(s0, s1)], 1), float)
    np.savez_compressed(out, Z=Z, names=np.array(names)); base = Z[:, :, 0]; B = np.random.default_rng(0).integers(0, len(Z), (3000, len(Z)))
    print(f'{len(Z)} lives, worlds {W0 + 1}-{W1}; ratio to "{names[0]}"; geometric mean [lives redrawn] and ratio of sums, at', (.5, .8, .9, .95, .99)[:Z.shape[3]])
    for i, n in enumerate(names):
        txt = ''
        for j in range(Z.shape[3]): v = np.log(Z[:, :, i, j] / base[:, :, j]).mean(1); m = v[B].mean(1); txt += f'  {np.exp(v.mean()):.2f} [{np.exp(np.quantile(m, .025)):.2f},{np.exp(np.quantile(m, .975)):.2f}] {Z[:, :, i, j].sum() / base[:, :, j].sum():.2f} |'
        print(f'{n:<30}', txt)
    print(f'{time.time() - t0:.0f} s')
