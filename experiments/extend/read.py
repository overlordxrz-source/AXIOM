"""python read.py FILES: every arm per part and length, the registered verdicts, the arm 'cautious', possibility 3, recognition."""
import sys, re, numpy as np
from collections import defaultdict
D = defaultdict(dict); V = defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        m = re.match(r'(\d) (\d+) (\d+) (\w+) ok (\d+) okh (\d+) of (\d+) wrong (\d+) q (\d+) used (\d+) twice (\d+) of (\d+) ?(.*)', l)
        if m: D[int(m[1]), int(m[2])][m[4], int(m[3])] = [int(m[i]) for i in range(5, 13)] + [m[13]]
        elif ' verdicts ' in l: a = l.split(); V[int(a[1])].append([int(x) for x in re.findall(r' (\d+)(?= short| long| noise| \||$)', l.split('verdicts')[1])])
ci = lambda g: (g.mean(), g.mean() - 1.96 * g.std(ddof=1) / len(g) ** .5, g.mean() + 1.96 * g.std(ddof=1) / len(g) ** .5)
bits = lambda n: float(re.search(r'bits (-?[\d.]+)', n)[1]) if 'bits' in n and 'e+' not in n else -9.
for (p, w), d in sorted(D.items()):
    fs = sorted({f for _, f in d}); ref = 'rebased' if p == 1 else 'effect'
    if p > 1:
        for f in fs: d['cautious', f] = d['effect', f] if bits(d['effect', f][8]) >= 5 else d['order', f]
    arms = list(dict.fromkeys(a for a, _ in d)); S = {a: np.array([d[a, f][:8] for f in fs], float) for a in arms}
    print(f'\n== part {p}, ' + (f'{w} of 10 training tables are noise' if p == 1 else f'helper of {w} words') + f', {len(fs)} fields')
    for a in arms:
        x = S[a]; g = ci(S[ref][:, 0] - x[:, 0])
        print(f'{a:11s} solved {x[:, 0].mean():5.2f}' + ('' if p == 1 else f' | with helper {x[:, 1].sum() / max(1, x[:, 2].sum()):.2f}, used twice {x[:, 6].sum() / max(1, x[:, 7].sum()):.2f}, without {(x[:, 0] - x[:, 1]).sum() / (20 * len(x) - x[:, 2].sum()):.2f}') + f' | wrong proposals {x[:, 3].sum():.0f} | questions {x[:, 4].mean():.0f} | calculations {x[:, 5].mean() / 1e6:.2f}M, most {x[:, 5].max() / 1e6:.2f}M | {ref} minus this {g[0]:+.2f} [{g[1]:+.2f}, {g[2]:+.2f}]')
    if p > 1:
        n = [d['effect', f][8] for f in fs]; print('effect chose', {k: sum(f'arity {k}' in x for x in n) for k in (1, 2)}, '(places); bits saved on training, quartiles', np.percentile([bits(x) for x in n], [25, 50, 75]).round(1), '; at least 5 bits in', sum(bits(x) >= 5 for x in n))
        if 'hindsight' in arms: print('h itself among the candidates in', sum(d['hindsight', f][8].endswith(' 1') for f in fs if ('hindsight', f) in d), 'fields')
        if w: 
            R = ['plain', 'order', 'storeall', 'besttable', 'editor', 'compress', 'blind', 'foreign']; G = {a: ci(S['effect'][:, 0] - S[a][:, 0]) for a in R}; ok = [a for a in R if G[a][0] >= .5 and G[a][1] > 0]; h = ci(S['effect'][:, 0] - S['effect_part'][:, 0]) if 'effect_part' in S else (0, 0, 0)
            print('RULE:', 'PASS' if len(ok) == len(R) else 'FAIL, not beaten by the margin: ' + ', '.join(a for a in R if a not in ok), '| abstraction rather than reuse of parts:', 'YES' if len(ok) == len(R) and h[0] >= .5 and h[1] > 0 else 'NOT SHOWN')
    else:
        n = [d['rebased', f][8] for f in fs]; print('verdict "common structure" in', sum('common 1' in x for x in n), 'of', len(n), '; word is phi itself in', sum('is_phi 1' in x for x in n))
        if V[w]: v = np.array(V[w], float).mean(0) / 10; print('said "outside" before (line, short, long, noise)', v[:4].round(3), '| "rule found" after', v[4:].round(3))
