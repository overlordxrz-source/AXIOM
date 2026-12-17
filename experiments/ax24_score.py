"""Frozen scorer for AX24. Reads H.jsonl and T.jsonl; no model code. Registered gates only."""
import json
from pathlib import Path
import statistics as st
import sys

SEEDS, CELLS, MARGIN = (2401, 2402, 2403, 2404, 2405), 'IACDGEF', 200


def load(folder):
    out = {}
    for m in 'HT':
        rows = [json.loads(x) for x in (Path(folder)/f'{m}.jsonl').read_text().splitlines()]
        head, end, runs = rows[0], rows[-1], rows[1:-1]
        assert head['kind'] == 'header' and end['kind'] == 'end' and end['runs'] == len(runs) == 51, m
        out[m] = (head['steps'], {(r['cell'], r['seed'], r['twin']): r for r in runs})
        assert len(out[m][1]) == 51
    return out


def t95(data, m, c, s, twin=False):
    steps, runs = data[m]
    r = runs[c, s, twin]
    hit = next((x[0] for x in r['curve'] if x[1] >= .95), None)
    assert hit == r['T95']
    return steps+100 if hit is None else hit


def faster(data, a, b, twin=False):
    """Per model: seeds where a reaches 95% at least MARGIN steps before b (censored = budget + 100)."""
    return {m: sum(t95(data, m, b, s, twin)-t95(data, m, a, s, twin) >= MARGIN for s in SEEDS) for m in 'HT'}


def ranks(v):
    return [sum(y < x for y in v)+(sum(y == x for y in v)+1)/2 for x in v]


def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    sa, sb = sum((x-ma)**2 for x in a), sum((x-mb)**2 for x in b)
    return sum((x-ma)*(y-mb) for x, y in zip(a, b))/(sa*sb)**.5 if sa*sb else 0.


def gates(data):
    both = lambda n: all(v >= 4 for v in n.values())
    learned = {m: {c: sum(t95(data, m, c, s) <= data[m][0] for s in SEEDS) for c in CELLS} for m in 'HT'}
    med = {m: {c: st.median(t95(data, m, c, s) for s in SEEDS) for c in CELLS} for m in 'HT'}
    n = {k: faster(data, *k) for k in ('CE', 'EC', 'CD', 'DG', 'GD')}
    tw = {k: faster(data, *k, twin=True) for k in ('CE', 'CD')}
    rho = corr(*(ranks([med[m][c] for c in CELLS]) for m in 'HT'))
    x = {m: data[m][1]['X', SEEDS[0], False]['held'] for m in 'HT'}
    return dict(
        hits=dict(P1=all(learned[m][c] == 5 for m in 'HT' for c in 'IA'), P2=both(n['CE']), P3=both(n['CD']),
                  P4=both(n['DG']), P5=all(learned[m]['F'] <= 1 for m in 'HT'), P6=rho >= .9),
        P2_reversed=both(n['EC']), robust_to_rounding=dict(P2=both(tw['CE']), P3=both(tw['CD'])),
        seeds_faster={'<'.join(k): v for k, v in n.items()}, twin_seeds_faster={'<'.join(k): v for k, v in tw.items()},
        learned=learned, median_T95=med, rank_agreement=rho,
        control_ok=all(v['mixed'] < .55 and v['exact'] < .01 for v in x.values()), control=x,
        twin_shift={m: {c: [t95(data, m, c, s, True)-t95(data, m, c, s) for s in SEEDS] for c in 'CDE'} for m in 'HT'})


def fake(times, steps=4000, xacc=.5):
    d = {}
    for m in 'HT':
        runs = {}
        keys = [(c, s, False) for c in CELLS for s in SEEDS]+[(c, s, True) for c in 'CDE' for s in SEEDS]+[('X', 2401, False)]
        for c, s, tw in keys:
            t = times.get(c, 9e9)
            curve = [[k, 1. if k >= t else .5, 1., 0.] for k in range(100, steps+1, 100)]
            runs[c, s, tw] = dict(curve=curve, T95=t if t <= steps else None, held=dict(mixed=xacc, exact=0.))
        d[m] = (steps, runs)
    return d


def selftest():
    jump = gates(fake(dict(I=100, A=400, C=900, D=2000, G=3000, E=2500)))
    assert all(jump['hits'].values()) and not jump['P2_reversed'] and jump['control_ok']
    count = gates(fake(dict(I=100, A=400, E=500, C=2000, D=2000, G=2000, F=2100)))
    assert count['P2_reversed'] and not any(count['hits'][k] for k in ('P2', 'P3', 'P4', 'P5'))
    tie = gates(fake(dict(I=100, A=400, C=2000, E=2100, D=2100)))
    assert not tie['hits']['P2'] and not tie['hits']['P3'] and not tie['P2_reversed']
    floor = gates(fake(dict(I=100)))
    assert not floor['hits']['P1'] and not floor['hits']['P2'] and floor['hits']['P5']
    assert not gates(fake({}, xacc=.6))['control_ok']
    return 'scorer self-test passed'


if __name__ == '__main__':
    print(selftest() if sys.argv[1] == 'selftest' else json.dumps(gates(load(sys.argv[1])), indent=1))
