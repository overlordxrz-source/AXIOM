"""Exact first-action attacks and a separate retrospective paired audit."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
import json
from pathlib import Path
from statistics import mean, stdev


def require(ok, label):
    if not ok:
        raise ValueError(label)


def roots(ps, costs, truth):
    """Independent full policy DP; no prefix thresholds."""
    @cache
    def solve(state):
        vals = {truth(*w) for w in product(*[(0, 1) if x is None else (x,) for x in state])}
        if len(vals) == 1:
            return Q(0), []
        choices = {}
        for i, x in enumerate(state):
            if x is None:
                low, high = [solve(state[:i]+(b,)+state[i+1:])[0] for b in (0, 1)]
                choices[i] = costs[i]+(1-ps[i])*low+ps[i]*high
        best = min(choices.values())
        return best, [i for i, v in choices.items() if v == best]
    return solve((None,)*len(ps))


def crossing():
    bit = lambda x, d: x or d
    task = lambda x, y, z, d: (x and (y or z)) or d
    for q in (Q(1,100), Q(99,100)):
        for price in (5, 7, 8, 9, 11):
            a = roots((Q(3,4), Q(1,4), Q(1,2), q), (1,1,9,price*q), task)
            b = roots((Q(1,2),q), (4,price*q), bit)
            require(b[1] == ([1] if price < 8 else [0,1] if price == 8 else [0]), 'bit')
            require((3 in a[1]) == (price <= (9 if q < Q(1,2) else 6)), 'switch')
            if price == 8:
                require((3 in a[1]) != (q > Q(1,2)), 'wrong cutoff survived')
            print(json.dumps(dict(q=str(q), price=price, A=[str(a[0]),a[1]], B=[str(b[0]),b[1]])))


def contrast(m):
    top, marked = [set(map(tuple,m[k])) for k in ('top2','marked')]
    require(len(top) == len(marked) == 2, 'pair')
    require(top != marked or m['drop_top'] == m['drop_marked'], 'same pair')
    base = mean(m['drop_random'])
    return len(top & marked), m['drop_marked']-m['drop_top'], m['drop_top']-base


def timing():
    from scripts.h2e1v2_audit import interval, match
    root = Path('results/H2E1v2')
    summary = json.loads((root/'summary.json').read_text())
    rows = []
    for s in range(1,11):
        def read(arm):
            records = list(map(json.loads,(root/f'run_{arm}_s{s}.jsonl').read_text().splitlines()))
            require(all(r['seed']==s and r['arm']==arm for r in records), 'identity')
            return records[-1]['mechanism']
        control = read('B0')
        n, zero, ref = contrast(control)
        require(n == 2 and zero == 0, 'control')
        if s == 1:
            try:
                contrast(dict(control, drop_top=control['drop_top']+1/3000))
            except ValueError as e:
                require(str(e)=='same pair', 'wrong error')
            else:
                raise ValueError('missed corruption')
        kept, delta, final = contrast(read('B5'))
        rows.append(dict(seed=s, shared=kept, selection=delta, residual=final-ref,
                         registered=delta+final-ref))
    match(summary['mechanism']['H2-M_B5_minus_B0'], interval([r['registered'] for r in rows]))
    changed = [r['selection'] for r in rows if r['shared'] != 2]
    print(json.dumps(dict(changed=len(changed), changed_mean=mean(changed) if changed else None, rows=rows)))
    for key in ('selection','residual','registered'):
        xs = [r[key] for r in rows]
        loo = [xs[:i]+xs[i+1:] for i in range(10)]
        upper = [mean(v)+2.306*stdev(v)/3 for v in loo]
        print(json.dumps(dict(term=key, ci=interval(xs), loo_upper_range=[min(upper),max(upper)],
                              loo_negative=sum(x<0 for x in upper))))


if __name__ == '__main__':
    crossing()
    timing()
