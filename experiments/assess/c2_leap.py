"""C2. Exact: does ONE change of description make many mutually uncorrelated problems easy at once? AX24/AX25 cells (output bit = a xor h(b,c,d,e)), all 83,328 invertible linear descriptions of the five bits.
`leap` is AX25's measure (largest number of new inputs that must be combined before any new clue appears). AX24's review withdrew leap-as-cause: it is one of several properties that order learnability, so this is about leap, not about training.
Forecast: every single cell has some description with leap 1 (.9); one shared description brings all cells to leap 2 or less (.8), to leap 1 (.35); a random description leaves the pure parities harder than leap 1 in over 70% of cases (.85)."""
import json, itertools, numpy as np
maj = lambda a, b, c: (a & b) | (a & c) | (b & c)
C = dict(I=lambda b, c, d, e: 0 * b, A=lambda b, c, d, e: b & c, C=lambda b, c, d, e: b & maj(c, d, e), D=lambda b, c, d, e: b & (c ^ d ^ e), G=lambda b, c, d, e: b ^ c ^ (d & e), E=lambda b, c, d, e: b ^ c, F=lambda b, c, d, e: b ^ c ^ d ^ e)
B = np.array([[r >> i & 1 for i in range(5)] for r in range(32)]); H = np.array([[(-1) ** bin(r & m).count('1') for r in range(32)] for m in range(32)])
val = {k: 1 - 2 * (B[:, 0] ^ f(*B[:, 1:].T)) for k, f in C.items()}; spec = {k: [m for m in range(1, 32) if abs(H[m] @ v) > 1e-9] for k, v in val.items()}
pc = [bin(i).count('1') for i in range(32)]
def leap(S):
    seen, L, S = 0, 0, set(S)
    while True:
        S = {s for s in S if s & ~seen}
        if not S: return L
        s = min((s & ~seen for s in S), key=lambda z: pc[z]); L, seen = max(L, pc[s]), seen | s
own = {k: leap(s) for k, s in spec.items()}; cnt = {k: {} for k in C}; joint = {}; best = None; n = 0
for b in itertools.combinations(range(1, 32), 5):
    inv = [0] * 32; sp = [0]
    for i, v in enumerate(b): sp += [x ^ v for x in sp]
    if len(set(sp)) < 32: continue
    for c, x in enumerate(sp): inv[x] = c
    n += 1; l = {k: leap([inv[m] for m in s]) for k, s in spec.items()}; j = max(l.values()); joint[j] = joint.get(j, 0) + 1
    for k, v in l.items(): cnt[k][v] = cnt[k].get(v, 0) + 1
    if best is None or (j, sum(l.values())) < best[0]: best = ((j, sum(l.values())), b, l)
cor = max(abs(int(val[p] @ val[q])) / 32 for p, q in itertools.combinations(C, 2)); L = [f'C2: {n} invertible descriptions. Leap in the presented description: {own}. Largest |correlation| between two cells: {cor}', 'Share of descriptions by leap: ' + '; '.join(f'{k} ' + ', '.join(f'{a}: {100 * v / n:.1f}%' for a, v in sorted(d.items())) for k, d in cnt.items()), f'Largest leap over ALL cells under one shared description, counts: {dict(sorted(joint.items()))}', f'Best shared description (parity masks, bit 0 = a): {[format(x, "05b")[::-1] for x in best[1]]}, leaps {best[2]}']
open('results/ASSESS/c2.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
