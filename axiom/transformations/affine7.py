"""Infer coordinates from ordered examples. Only surface triples enter the learner."""
import json
from itertools import permutations, product
from typing import NamedTuple

ALPHABET = 'abcdefg'


class Rule(NamedTuple):
    key: str  # key[i] is the symbol with coordinate i
    a: int
    b: int
    c: int

    def predict(self, x, y):
        return self.key[(self.a*self.key.index(x) + self.b*self.key.index(y) + self.c) % 7]


def learn(blind, fixed=False):
    """Return the frozen candidate and prefix length, or abstain."""
    examples = json.loads(blind.text)
    if not examples:
        return None, None
    x, y, z = examples[0]
    keys = [ALPHABET] if fixed else ('ab' + ''.join(t) for t in permutations('cdefg'))
    pool = [Rule(k, a, b, (k.index(z)-a*k.index(x)-b*k.index(y)) % 7)
            for k in keys for a, b in product(range(1, 7), repeat=2)]
    for n, (x, y, z) in enumerate(examples[1:], 2):
        pool = [r for r in pool if r.predict(x, y) == z]
        if not pool:
            break
        if len(pool) == 1:
            return pool[0], n
    return None, None


def certified(rule, blind):
    triples = json.loads(blind.text)
    return (rule is not None and len(triples) == 49
            and {(x, y) for x, y, _ in triples} == set(product(ALPHABET, repeat=2))
            and all(rule.predict(x, y) == z for x, y, z in triples))


def count(rule, query):
    """Represent wires by three coefficients and an intercept. Count by rank."""
    gates, target = json.loads(query.text)
    wires = [[int(i == j) for j in range(4)] for i in range(3)]
    for u, v in gates:
        wires.append([(rule.a*x + rule.b*y + (rule.c if j == 3 else 0)) % 7
                      for j, (x, y) in enumerate(zip(wires[u], wires[v]))])
    rows = [w[:3] + [(rule.key.index(t)-w[3]) % 7] for w, t in zip(wires[-3:], target, strict=True)]
    rank = 0
    for j in range(3):
        pivot = next((i for i in range(rank, 3) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][j], -1, 7)
        basis = [x*inv % 7 for x in rows[rank]]
        for i in range(rank+1, 3):
            rows[i] = [(x-rows[i][j]*y) % 7 for x, y in zip(rows[i], basis)]
        rank += 1
    return 0 if any(r[-1] for r in rows[rank:]) else 7**(3-rank)
