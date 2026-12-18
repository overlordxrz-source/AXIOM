"""Summarise F020 runs: gap instances, how each is explained, remainder, P_impl test."""
import sys, json
from collections import Counter
R = [json.loads(l) for l in open(sys.argv[1])]
keys = sorted({(r.get('K', 2), r['loss']) for r in R})
for K, loss in keys:
    S = [r for r in R if r.get('K', 2) == K and r['loss'] == loss]
    gap = [r for r in S if r['N'] > r['A']]
    c = Counter()
    for r in gap:
        ea = min(r['V_a'], r['V_aa']) == r['A']; eb = r['V_b'] == r['A']; eall = r['V_all'] == r['A']
        c['explained a/a2 only' if ea and not eb else 'explained b only' if eb and not ea else
          'both a/a2 and b separately' if ea and eb else 'only combined rule' if eall else
          'remainder>0' if r['rem'] > 0 else 'other']+= 1
    rem = [r for r in gap if r['rem'] > 0]
    # share of total gap left as remainder
    tg = sum(r['N'] - r['A'] for r in gap); tr = sum(r['rem'] for r in gap)
    pimpl = [r for r in gap if not r['has_b'] and min(r['V_a'], r['V_aa']) > r['A']]
    print(f"K={K} {loss}: instances {len(S)}, gap {len(gap)}; {dict(c)}; remainder>0: {len(rem)}; "
          f"remainder share of total gap {tr}/{tg}; P_impl counterexamples (no b, a/a2 short): {len(pimpl)}")
    if pimpl[:1]: print('   first P_impl counterexample:', json.dumps(pimpl[0]))
    if rem[:1]: print('   first remainder>0:', json.dumps(rem[0]))
