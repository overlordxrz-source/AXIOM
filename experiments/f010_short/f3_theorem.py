"""F3. Exact check of the statements in research/papers/F010/short_proof/F010_SHORT_PROOF.md, brute force, not via the run formula.
H(n,K) = 1/( 2^K/U(n-K) + sum_{k=K-1,K-3,..>=1} 2^(k-1)/U(1) ), U(m) = (1-x)/(6-4x) for a decoder that picks one slot, V(m) = (1-x)/8 for one that may mix, x = 2^-m.
a) the list w is admissible and all K+1 pairs cost at least H, by direct evaluation at one threshold (1 <= K < n <= 9, both decoders); b) no K reads separate all pairs; c) the inequality of the upper bound, H(n-2,K-1)/4 <= H(n,K) for even K, to n = 40; d) H = F for K >= 2 and the paper's U(n-1)/2 at K = 1.
Forecast: all hold (.95); negative control: with 1.01 H in place of H the list is no longer admissible (.99)."""
from fractions import Fraction as Q; import itertools
out = []; say = lambda s: (out.append(s), print(s, flush=True)); X = lambda m: Q(1, 2 ** m)
N = dict(one=lambda m: (1 - X(m)) / (6 - 4 * X(m)) if m else Q(0), mix=lambda m: (1 - X(m)) / 8 if m else Q(0))
def H(n, K, U): return Q(0) if n == K else 1 / (2 ** K / U(n - K) + sum(Q(2 ** (k - 1)) / U(1) for k in range(K - 1, 0, -2)))
def cost(a, t): n = len(a); return [sum((a[i] - t) * Q(1, 2 ** (i + 2)) for i in range(j) if a[i] > t) + sum((t - a[i]) * Q(1, 2 ** (i + 2)) for i in range(j, n) if a[i] < t) for j in range(n + 1)]
def game(a, b, t, mix):
    p, q = cost(a, t), cost(b, t); v = min(map(max, zip(p, q)))
    if mix:
        for i, j in itertools.combinations(range(len(p)), 2):
            d = (p[i] - q[i]) - (p[j] - q[j])
            if d: s = (q[j] - p[j]) / d; v = min(v, s * p[i] + (1 - s) * p[j]) if 0 < s < 1 else v
    return v
def pairs(n, K, D, U):
    w = [Q(0), Q(0)]; [w.append(w[k - 1] + D * 2 ** (k - 1) / U(1)) for k in range(1, K + 1)]; w = w + [w[K + 1]] * (n - K - 1); base = w[1:n + 1]; C = []
    for k in range(1, K + 1): a, b = base[:], base[:]; a[k - 1], b[k - 1] = w[k - 1], w[k + 1]; C.append((a, b, (w[k - 1] + w[k + 1]) / 2))
    m = n - K; lo = w[K]; th = Q(1, 2) if U(1) == Q(1, 16) else (Q(1, 4)) / (Q(1, 4) + (1 - X(m)) / 2); C.append((base[:K] + [lo] * m, base[:K] + [Q(1)] * m, lo + th * (1 - lo))); return base, C
adm = lambda a: a == sorted(a) and a[0] >= 0 and a[-1] <= 1
for name, U in N.items():
    tot = ok = sep = bad = eqF = 0
    for n in range(2, 10):
        for K in range(1, n):
            D = H(n, K, U); base, C = pairs(n, K, D, U); tot += 1; ok += adm(base) and all(adm(a) and adm(b) and game(a, b, t, name == 'mix') >= D for a, b, t in C); sep += any(not any(all(a[i] == b[i] == base[i] for i in S) for a, b, _ in C) for S in itertools.combinations(range(n), K))
            _, C2 = pairs(n, K, D * Q(101, 100), U); bad += not all(adm(a) and adm(b) and game(a, b, t, name == 'mix') >= D * Q(101, 100) for a, b, t in C2)
            if name == 'one': x = X(n - K); e = 8 if K % 2 == 0 else 16; eqF += D == (3 * (1 - x) / (26 * 2 ** K - e - (20 * 2 ** K - e) * x) if K >= 2 else U(n - 1) / 2)
    ine = sum(H(n - 2, K - 1, U) / 4 <= H(n, K, U) for n in range(3, 41) for K in range(2, n, 2)); al = sum(1 for n in range(3, 41) for K in range(2, n, 2)); rec = all(H(n, K, U) == (H(n - 1, K - 1, U) / 2 if K % 2 else 1 / (4 / H(n - 2, K - 2, U) + 1 / U(1))) for n in range(2, 30) for K in range(1, n))
    say(f"{name}: pairs admissible and at least H in {ok} of {tot}; cases where some K reads separate all pairs {sep}; 1.01 H fails in {bad} of {tot}; inequality holds in {ine} of {al}; both recursions exact {rec}" + (f"; equals the paper's values in {eqF} of {tot}" if name == 'one' else ''))
say('mix, exact values: ' + ', '.join(f'({n},{K}) {H(n, K, N["mix"])}' for n in range(2, 6) for K in range(1, n)))
say('mix / one in the limit of large K and n-K: ' + f'{float(H(60, 30, N["mix"]) / H(60, 30, N["one"])):.4f}')
open('results/F010_SHORT/f3.txt', 'w').write('\n'.join(out) + '\n')
