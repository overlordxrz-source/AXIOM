"""Frozen scorer for X1c (committed with the protocol, before the confirmatory run)."""
import json
import statistics as st
import sys
from collections import defaultdict

L = 4096
DET = ('DET-WALK-8', 'DET-WALK-32', 'DET-FRESH-8', 'DET-FRESH-32')


def score(rows):
    by = defaultdict(list)
    for r in rows:
        by[r['route'], r['pres'], r['m']].append(r)
    err = lambda v: sum(not r['correct'] for r in v)/len(v)
    clean = lambda ro, ps: [r for p in ps for r in by[ro, p, 0]]
    dec = lambda ro, ms=(2, 4, 6): [r for m in ms for r in by[ro, 'E1', m]]
    stop = any(not r['correct'] for r in rows if r['route'] == 'DIRECT') or \
        any(not r['correct'] for ro in ('TRY', 'REDUCE') for r in clean(ro, ('E0', 'E1')))
    try_m = {m: err(dec('TRY', (m,))) for m in (2, 4, 6)}
    accept = {g: sum(r['used'] != 'DIRECT' for r in dec(g, (4, 6)))/len(dec(g, (4, 6))) for g in DET}
    ks = sorted({r['k'] for r in rows})
    e_walk8 = all(st.median(r['queries'] for r in by['DET-WALK-8', p, 0] if r['k'] == k) < L for k in ks for p in ('E0', 'E1', 'E2'))
    routes = sorted({r['route'] for r in rows})
    total = {lam: {ro: sum(r['queries']+lam*(not r['correct']) for r in rows if r['route'] == ro) for ro in routes}
             for lam in (0, L, 100*L)}
    best = {lam: min(v, key=v.get) for lam, v in total.items()}
    return dict(
        stop_rule_fired=stop,
        hits={'C-a': err(clean('TRY', ('E0', 'E1'))) == 0 and err(clean('REDUCE', ('E0', 'E1', 'E2'))) == 0
              and err(clean('TRY', ('E2',))) >= .95,
              'C-b': all(.35 <= v <= .65 for v in try_m.values()),
              'C-c': accept['DET-FRESH-32'] < accept['DET-WALK-32'],
              'C-d': err(dec('DET-FRESH-32')) <= .2,
              'C-e': e_walk8,
              'C-f': best[0] == 'REDUCE' and best[100*L] == 'DIRECT' and best[L].startswith('DET')},
        try_decoy_error=try_m, decoy_accept_m46=accept,
        decoy_error={ro: err(dec(ro)) for ro in routes}, decoy_error_by_m={ro: {m: err(dec(ro, (m,))) for m in (2, 4, 6)} for ro in routes},
        clean_error={ro: {p: err(clean(ro, (p,))) for p in ('E0', 'E1', 'E2')} for ro in routes},
        median_queries={f'{ro}/{p}/{m}': st.median(r['queries'] for r in v) for (ro, p, m), v in sorted(by.items())},
        total_cost=total, best_route=best)


if __name__ == '__main__':
    print(json.dumps(score([json.loads(x) for x in open(sys.argv[1])]), indent=1))
