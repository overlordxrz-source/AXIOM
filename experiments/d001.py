"""D001. Run with the installed editable package. Stdout is JSONL evidence."""
import json
import random
from itertools import product

from axiom.transformations.affine7 import ALPHABET, certified, count, learn
from axiom.universe.core import BlindInstance


def surface(data):
    return BlindInstance('', json.dumps(data))


def evaluate(table, gates, inputs):
    wires = list(inputs)
    for u, v in gates:
        wires.append(table[wires[u], wires[v]])
    return wires[-3:]


def verify(table, gates, target, proposed):
    return proposed == sum(evaluate(table, gates, t) == target for t in product(ALPHABET, repeat=3))


def trial(seed, a, b):
    rng = random.Random(seed)
    key = list(ALPHABET)
    rng.shuffle(key)
    c = rng.randrange(7)
    table = {(x, y): key[(a*i+b*j+c) % 7] for i, x in enumerate(key) for j, y in enumerate(key)}
    # Start in public order so the shuffle carries no private enumeration order.
    triples = [(x, y, table[x, y]) for x, y in product(ALPHABET, repeat=2)]
    rng.shuffle(triples)
    rule, n = learn(surface(triples))
    if n and learn(surface(triples[:n])) != (rule, n):
        raise ValueError('prefix replay')
    if not certified(rule, surface(triples)):
        raise ValueError(('uncertified', seed, n))
    baseline, _ = learn(surface(triples), fixed=True)
    x, y, z = triples[-1]
    bad = surface(triples[:-1] + [(x, y, ALPHABET[(ALPHABET.index(z)+1) % 7])])
    wrong, m = learn(bad)
    if certified(wrong, bad):
        raise ValueError(('false acceptance', seed))
    counts = []
    for q in range(4):
        gates = [(rng.randrange(i), rng.randrange(i)) for i in range(3, 12)]
        draw = rng.choices(ALPHABET, k=3)
        target = draw if q % 2 else evaluate(table, gates, draw)
        found = count(rule, surface([gates, target]))
        if not verify(table, gates, target, found) or verify(table, gates, target, found+1):
            raise ValueError(('count', seed, q, found))
        counts.append(found)
    return dict(seed=seed, prefix=n, rule=rule, fixed=certified(baseline, surface(triples)),
                bug=wrong is not None and m < 49, counts=counts)


if __name__ == '__main__':
    rows = []
    for seed, (a, b) in enumerate(product(range(1, 7), repeat=2), 8100):
        row = trial(seed, a, b)
        print(json.dumps(row), flush=True)
        rows.append(row)
    values = [v for r in rows for v in r['counts']]
    if min(values) != 0 or max(values) <= 0:
        raise ValueError('missing count control')
    print(json.dumps(dict(unique={n: sum(r['prefix'] <= n for r in rows) for n in (4, 8, 12, 16, 24, 49)},
                          fixed=sum(r['fixed'] for r in rows), bug=sum(r['bug'] for r in rows),
                          counts={v: values.count(v) for v in sorted(set(values))})))
