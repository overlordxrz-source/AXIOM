"""Learn shorter equivalent binary terms. A leaf is 0 (x) or 1 (y)."""
import json
from functools import lru_cache
from itertools import product

from .affine7 import ALPHABET, certified

PAIRS = tuple(product(range(7), repeat=2))
SAMPLE = ((0, 1), (1, 2), (2, 3), (3, 0))
SHORT = (0, 1, *product(range(2), repeat=2))
TERMS = tuple(t for a, b, c in product(range(2), repeat=3)
              for t in (((a, b), c), (a, (b, c))))


def parse(blind):
    rows = json.loads(blind.text)
    table = {(ALPHABET.index(a), ALPHABET.index(b)): ALPHABET.index(c) for a, b, c in rows}
    if len(rows) != 49 or len(table) != 49:
        raise ValueError('incomplete operation')
    return table


def gates(t):
    return 0 if isinstance(t, int) else 1 + gates(t[0]) + gates(t[1])


def pretty(t):
    return 'xy'[t] if isinstance(t, int) else '('+pretty(t[0])+'*'+pretty(t[1])+')'


def evaluator(table):
    @lru_cache(None)
    def value(t, pair):
        if isinstance(t, int):
            return pair[t]
        value.reads += 1
        return table[value(t[0], pair), value(t[1], pair)]
    value.reads = 0
    return value


def mine(table):
    value = evaluator(table)
    rest = [p for p in PAIRS if p not in SAMPLE]
    signature = {t: tuple(value(t, p) for p in SAMPLE) for t in SHORT + TERMS}
    plan, rejected = {}, []
    for t in TERMS:
        plan[t] = t
        for u in SHORT:
            if signature[t] != signature[u]:
                continue
            witness = next((p for p in rest if value(t, p) != value(u, p)), None)
            if witness is None:
                plan[t] = u
                break
            rejected.append((pretty(t), pretty(u), witness))
    return plan, value.reads, rejected


def cache_all(table):
    value = evaluator(table)
    cache = {t: {p: value(t, p) for p in PAIRS} for t in TERMS}
    return cache, value.reads


def probes(table):
    reads = 0

    def op(a, b):
        nonlocal reads
        reads += 1
        return table[a, b]

    idem = all(op(x, x) == x for x in range(7))
    left = all(op(x, op(x, y)) == y for x, y in PAIRS)
    right = all(op(op(x, y), y) == x for x, y in PAIRS)

    def reduce(t):
        if isinstance(t, int):
            return t
        a, b = map(reduce, t)
        if idem and a == b:
            return a
        if left and isinstance(b, tuple) and b[0] == a:
            return b[1]
        if right and isinstance(a, tuple) and a[1] == b:
            return a[0]
        return a, b
    return {t: reduce(t) for t in TERMS}, reads


def via_d002(blind, search):
    rows = json.loads(blind.text)
    p, _ = search.fit(type(blind)('', json.dumps(rows[:16])))
    if not certified(p, blind):
        return {t: t for t in TERMS}, 0, None
    table = {(x, y): ALPHABET.index(p.predict(ALPHABET[x], ALPHABET[y])) for x, y in PAIRS}
    plan, reads, _ = mine(table)
    return plan, reads, p
