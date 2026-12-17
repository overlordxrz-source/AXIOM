"""Summarise a reuse run: median tries to the true account by target and arm."""
import json, sys, numpy as np
R = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
src = [r for r in R if r['kind'] == 'source']; print('sources solved', {t: f"{sum(r['solved'] for r in src if r['table']==t)}/{sum(1 for r in src if r['table']==t)}" for t in ('D24', 'Z2xZ24', 'Dic12')})
key = lambda r: (r['table'], r['kind'] + ('' if 'source' not in r or r['kind'] == 'source' else ' from '+r['source']))
G = {}
for r in R:
    if r['kind'] != 'source': G.setdefault(key(r), []).append(r)
for k in sorted(G):
    v = G[k]; t = [r['tries'] for r in v]; print(f"{k[0]:8s} {k[1]:30s} n={len(v):2d} solved {sum(r['solved'] for r in v):2d} median tries {int(np.median(t)):6d}  tries {sorted(t)}  CPU s {sum(r['sec'] for r in v):.1f}")
