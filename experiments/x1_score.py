"""Scorer for X1, written and committed before the confirmatory output was read. Forecasts X1-a..f as registered."""
import json
import statistics as st
import sys
from collections import defaultdict


def load(path):
    return [json.loads(x) for x in open(path)]


def score(rows):
    g = defaultdict(list)
    for r in rows:
        g[r['k'], r['pres'], r['m'], r['route']].append(r)
    med = lambda k, p, m, ro: st.median(r['queries'] for r in g[k, p, m, ro]) if g[k, p, m, ro] else None
    a = all(med(k, p, 0, 'SYS') < med(k, p, 0, 'BFS') for k in (12, 16) for p in ('E0', 'E1', 'E2'))
    a_ratio = med(16, 'E1', 0, 'SYS')/med(16, 'E1', 0, 'BFS')
    acc = {k: med(k, 'E2', 0, 'SYS')/med(k, 'E1', 0, 'SYS') for k in (8, 12, 16, 20)}
    sys_rows = [r for r in rows if r['route'] == 'SYS']
    wrong = sum(r['ok'] is False for r in sys_rows)
    censored = sum(r['ok'] is None for r in sys_rows)
    fa = {m: [r for r in rows if r['route'] == 'L' and r['m'] == m] for m in (2, 4, 6)}
    fa_rate = {m: sum(r['trans'] for r in v)/len(v) for m, v in fa.items()}
    acc_dec = [r for r in rows if r['route'] == 'L' and r['m'] and r['trans']]
    verify_rate = sum(r['ok'] for r in acc_dec)/len(acc_dec) if acc_dec else None
    e2 = [r for r in rows if r['route'] in ('L', 'SYS') and r['pres'] == 'E2']
    stop = med(16, 'E1', 0, 'L') >= med(16, 'E1', 0, 'BFS')
    return dict(
        stop_rule_fired=stop,
        hits={'X1-a': a and a_ratio <= .01, 'X1-b': acc[16] >= 5 and acc[20] >= 5 and acc[20] > acc[16],
              'X1-c': wrong == 0, 'X1-d': fa_rate[2] <= .2 and fa_rate[6] >= .6,
              'X1-e': verify_rate is not None and verify_rate >= .8, 'X1-f': not any(r['trans'] for r in e2)},
        a_ratio_k16_E1=a_ratio, accessibility_ratio=acc, sys_wrong=wrong, sys_censored=censored,
        trans_false_accept=fa_rate, accepted_decoy_verified=verify_rate, n_accepted_decoys=len(acc_dec),
        median_queries={f'{k}/{p}/{m}/{ro}': med(k, p, m, ro) for (k, p, m, ro) in sorted(g)},
        sys_detector_use={f'{k}/{p}/{m}': {d: sum(r['detector'] == d for r in g[k, p, m, 'SYS']) for d in ('TRANS', 'INVC', 'BFS')}
                          for (k, p, m, ro) in sorted(g) if ro == 'SYS'})


if __name__ == '__main__':
    print(json.dumps(score(load(sys.argv[1])), indent=1))
