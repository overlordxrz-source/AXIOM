"""python read.py FILES: means over fields per part, helper length and arm; paired differences to 'effect' (parts 2, 3) or 'rebased' (part 1)."""
import sys, re, numpy as np
from collections import defaultdict
D = defaultdict(dict); N = defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        m = re.match(r'(\d) (\d+) (\d+) (\w+) ok (\d+) okh (\d+) of (\d+) wrong (\d+) q (\d+) used (\d+) twice (\d+) of (\d+) ?(.*)', l)
        if m: p, w, fd, arm = int(m[1]), int(m[2]), int(m[3]), m[4]; D[p, w][arm, fd] = [int(m[i]) for i in (5, 6, 7, 8, 9, 10, 11, 12)] + [m[13]]
        elif 'noise' in l: a = l.split(); N[int(a[0]), int(a[1])].append(int(a[-1]))
for (p, w), d in sorted(D.items()):
    arms = list(dict.fromkeys(a for a, _ in d)); fs = sorted({f for _, f in d}); ref = 'rebased' if p == 1 else 'effect'; print(f'== part {p}, helper of {w} words, {len(fs)} fields' if p > 1 else f'== part 1, {len(fs)} fields')
    for a in arms:
        x = np.array([d[a, f][:8] for f in fs], float); y = np.array([d[ref, f][:8] for f in fs], float); g = y[:, 0] - x[:, 0]; e = 1.96 * g.std(ddof=1) / len(g) ** .5
        print(f'{a:10s} solved {x[:, 0].mean():5.2f} of 20 | with helper {x[:, 1].sum() / max(1, x[:, 2].sum()):.2f} | helper used twice or more {x[:, 6].sum() / max(1, x[:, 7].sum()):.2f} | wrong proposals {x[:, 3].sum():.0f} | questions {x[:, 4].mean():.0f} | calculations {x[:, 5].mean() / 1e6:.2f}M | {ref} minus this {g.mean():+.2f} [{g.mean() - e:+.2f}, {g.mean() + e:+.2f}]')
    if p > 1: fixed = max(arms, key=lambda a: -1 if a in ('told', 'order_x4', 'hindsight') else np.mean([d[a, f][0] for f in fs])); best = np.mean([max(d[a, f][0] for a in arms if a not in ('told', 'order_x4', 'hindsight')) for f in fs]); print(f'best arm chosen with hindsight per field {best:.2f}; best single arm {fixed} {np.mean([d[fixed, f][0] for f in fs]):.2f}')
    if (p, w) in N: print('noise fields: other tables explained by the best word', np.bincount(N[p, w]))
