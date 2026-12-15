"""Post-hoc diagnostic. Keep the registered scores unchanged."""
from collections import Counter
import json
from random import Random
from itertools import product
from pathlib import Path

from axiom.transformations.affine7 import Rule
from experiments.d002 import generate


def audit():
    log = Path(__file__).resolve().parents[1] / 'results/D002/run.jsonl'
    header, *rows = map(json.loads, log.read_text().splitlines())
    if [r['seed'] for r in rows] != list(range(9200, 9272)):
        raise ValueError('incomplete grid')
    print('setup ns', header['setup_ns'])
    for method in ('d001', 'd002'):
        for i in range(6):
            group = [r[method] for r in rows if r['group'] == i]
            print(method, i, dict(Counter(v['status'] for v in group)))
        print(method, 'ns fit/check', *(sum(r[method][k] for r in rows) for k in ('fit_ns', 'check_ns')))
    # D001 freezes at the first unique candidate. Later examples can remove it,
    # never add another. Recheck all 16 to measure the effect of that asymmetry.
    counts = Counter()
    for r in rows:
        d = r['d001']
        program = d['program']
        table = generate(r['seed'])
        if program is None:
            counts['no proposal'] += 1
            continue
        rule = Rule(*program)
        matches = [rule.predict(x, y) == z for x, y, z in table]
        if not all(matches[:d['reason']]) or sum(matches[16:]) != d['hits']:
            raise ValueError(r['seed'])
        if not all(matches[:16]):
            counts['rejected on prefix'] += 1
        elif not all(matches[16:]):
            counts['wrong retained'] += 1
        else:
            counts['exact retained'] += 1
    print('D001 rechecked', dict(counts))
    # After scoring only: align the discovered map with the generator's private coordinates.
    variants = Counter()
    for r in rows:
        if r['group'] != 4:
            continue
        key = list('abcdefg')
        Random(r['seed']).shuffle(key)
        learned, expr, cost = r['d002']['program']
        f = [learned.index(k) for k in key]
        if expr not in ('xy*', 'yx*') or cost != 1:
            raise ValueError('not multiplication')
        if any(f[(x*y+x+y) % 7] != f[x]*f[y] % 7 for x, y in product(range(7), repeat=2)):
            raise ValueError('conjugacy failure')
        variants[tuple(f)] += 1
    print('group 4 maps', dict(variants))


if __name__ == '__main__':
    audit()
