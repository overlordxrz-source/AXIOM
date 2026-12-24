"""Reads results/MAPS/builder.txt: finds per arm, ratios to fresh, seeds resampled. python experiments/maps/builder_read.py"""
import random
runs, lang, seed = {}, 'full', None
for l in open('results/MAPS/builder.txt'):
    if l.startswith('=='): lang = 'equal'
    elif l.startswith('seed'): seed = int(l.split()[1]); lang_now, lang = lang, 'full'
    elif l.startswith('ARM'): x = l.split(); runs.setdefault((lang_now, 'repeat' if seed > 100 else 'first'), {}).setdefault(seed, {})[x[1]] = (int(x[3]), int(x[4]))
g = random.Random(0)
for k, d in runs.items():
    s = sorted(d)
    for j, nm in ((0, 'any sound rule'), (1, 'two-exit corridor rule')):
        for a in ('practised', 'luck_only', 'told'):
            f = lambda t: sum(d[i][a][j] for i in t) / max(1, sum(d[i]['fresh'][j] for i in t)); q = sorted(f(g.choices(s, k=len(s))) for _ in range(4000)); print(k, nm, a, sum(d[i][a][j] for i in s), 'against fresh', sum(d[i]['fresh'][j] for i in s), f'ratio {f(s):.2f} [{q[100]:.2f}, {q[3899]:.2f}] ({len(s)} seeds)')
