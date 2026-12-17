"""Frozen scorer for AX25. Reads results/AX25/{H,T}.jsonl and results/AX24/{H,T}.jsonl; no model code."""
import json
from pathlib import Path
import statistics as st
import sys

SEEDS, CELLS, TWINS, MARGIN, STEPS = (2401, 2402, 2403, 2404, 2405), ('C', 'D', 'G', 'P1', 'P2', 'Q1', 'R1', 'R2'), ('D', 'P1'), 200, 4000
N = len(SEEDS)*(len(CELLS)+len(TWINS))


def load(folder):
    out = {}
    for m in 'HT':
        rows = [json.loads(x) for x in (Path(folder)/f'{m}.jsonl').read_text().splitlines()]
        head, end, runs = rows[0], rows[-1], rows[1:-1]
        assert head['kind'] == 'header' and end['kind'] == 'end' and end['runs'] == len(runs) == N, m
        out[m] = {(r['cell'], r['seed'], r['twin']): r for r in runs}
        assert len(out[m]) == N
    return out


def t95(runs, c, s, twin=False):
    r = runs[c, s, twin]
    hit = next((x[0] for x in r['curve'] if x[1] >= .95), None)
    assert hit == r['T95']
    return STEPS+100 if hit is None else hit


def faster(data, a, b, twin=False):
    return {m: sum(t95(data[m], b, s, twin)-t95(data[m], a, s, twin) >= MARGIN for s in SEEDS) for m in 'HT'}


def gates(data, old):
    both = lambda n: all(v >= 4 for v in n.values())
    neither = lambda a, b: not any(v >= 4 for v in faster(data, a, b).values()) and not any(v >= 4 for v in faster(data, b, a).values())
    keys = ('initial', 'final', 'T95', 'predictions_sha256', 'curve')
    replay = {m: all(all(data[m][c, s, False][k] == old[m][c, s, False][k] for k in keys) for c in 'CDG' for s in SEEDS) for m in 'HT'}
    learned = {m: {c: sum(t95(data[m], c, s) <= STEPS for s in SEEDS) for c in CELLS} for m in 'HT'}
    med = {m: {c: st.median(t95(data[m], c, s) for s in SEEDS) for c in CELLS} for m in 'HT'}
    n = {'<'.join(k): faster(data, *k) for k in (('P1', 'D'), ('D', 'P1'), ('C', 'P1'), ('P2', 'D'), ('Q1', 'G'), ('G', 'Q1'), ('C', 'R1'), ('R1', 'C'))}
    tw = faster(data, 'P1', 'D', twin=True)
    return dict(
        valid=all(replay.values()), replay_of_AX24=replay,
        hits=dict(K1=both(n['P1<D']), K2=not any(v >= 4 for v in n['C<P1'].values()), K3=both(n['P2<D']),
                  K4=both(n['Q1<G']), K5=neither('C', 'R1')),
        reversed=dict(K1=both(n['D<P1']), K4=both(n['G<Q1']), K5=both(n['C<R1']) or both(n['R1<C'])),
        robust_K1=both(tw), seeds_faster=n, twin_seeds_faster={'P1<D': tw}, learned=learned, median_T95=med,
        twin_shift={m: {c: [t95(data[m], c, s, True)-t95(data[m], c, s) for s in SEEDS] for c in TWINS} for m in 'HT'})


def ax24(folder='results/AX24'):
    out = {}
    for m in 'HT':
        rows = [json.loads(x) for x in (Path(folder)/f'{m}.jsonl').read_text().splitlines()][1:-1]
        out[m] = {(r['cell'], r['seed'], r['twin']): r for r in rows}
    return out


def fake(times, tamper=False):
    d = {}
    for m in 'HT':
        runs = {}
        for c in CELLS:
            for s in SEEDS:
                for tw in ((False, True) if c in TWINS else (False,)):
                    t = times.get(c, 9e9)
                    curve = [[k, 1. if k >= t else .5, 1., 0.] for k in range(100, STEPS+1, 100)]
                    runs[c, s, tw] = dict(curve=curve, T95=t if t <= STEPS else None, initial='i', final='f'+c,
                                          predictions_sha256='p'+c)
        d[m] = runs
    old = {m: {k: dict(v, final=v['final']+('x' if tamper else '')) for k, v in d[m].items()} for m in 'HT'}
    return d, old


def selftest():
    leap = gates(*fake(dict(C=700, P1=800, P2=900, Q1=1500, R1=700, R2=700, D=4000)))
    assert leap['valid'] and leap['hits'] == dict(K1=True, K2=True, K3=True, K4=True, K5=True), leap['hits']
    infl = gates(*fake(dict(C=700, R1=700, R2=800)))
    assert not infl['hits']['K1'] and not infl['hits']['K2'] and not infl['hits']['K4'] and infl['hits']['K5']
    thr = gates(*fake(dict(C=700, R1=2000, P1=800, D=3000)))
    assert thr['reversed']['K5'] and not thr['hits']['K5']
    assert not gates(*fake(dict(C=700), tamper=True))['valid']
    return 'scorer self-test passed'


if __name__ == '__main__':
    print(selftest() if sys.argv[1] == 'selftest' else json.dumps(gates(load(sys.argv[1]), ax24()), indent=1))
