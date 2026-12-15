"""D003. Compile an eight-input positive fold from its surface operation."""
import json
from collections import Counter
from itertools import product

from .affine7 import ALPHABET, certified
from .expressions7 import Search


def laws(t):
    for x, y in product(range(7), repeat=2):
        if t[7*x+y] != t[7*y+x]:
            return False
    for x, y, z in product(range(7), repeat=3):
        if t[7*t[7*x+y]+z] != t[7*x+t[7*y+z]]:
            return False
    return True


def power(t, x, n):
    v = x
    for _ in range(n-1):
        v = t[7*v+x]
    return v


def grouped(plan, values):
    t, powers = plan
    v = powers[0][values[0]]
    for j in range(1, 8):
        v = t[7*v+powers[j][values[j]]]
    return v


def native(plan, values):
    decode, powers = plan
    v = powers[0][values[0]]
    for j in range(1, 8):
        v = v*powers[j][values[j]] % 7
    return decode[v]


def dense(plan, values):
    t, word = plan
    indices = iter(word)
    v = values[next(indices)]
    for j in indices:
        v = t[7*v+values[j]]
    return v


def raw(plan, values):
    t, word = plan
    indices = iter(word)
    v = values[next(indices)]
    for j in indices:
        v = t[v, values[j]]
    return v


def compile_fold(blind, arm):
    rows, word = json.loads(blind.text)
    surface = {(ALPHABET.index(x), ALPHABET.index(y)): ALPHABET.index(z) for x, y, z in rows}
    if len(rows) != 49 or len(surface) != 49 or set(word) != set(range(8)):
        raise ValueError('incomplete table or input set')
    if arm == 'S':
        return raw, (surface, word)
    t = tuple(surface[p] for p in product(range(7), repeat=2))
    if arm == 'T':
        return dense, (t, word)
    counts = Counter(word)
    if arm == 'L':
        if not laws(t):
            raise ValueError('laws failed')
        powers = tuple(tuple(power(t, x, counts[j]) for x in range(7)) for j in range(8))
        return grouped, (t, powers)
    if arm not in ('D', 'N'):
        raise ValueError(arm)
    p, _ = Search().fit(type(blind)('', json.dumps(rows[:16])))
    if p is None or p.postfix not in ('xy*', 'yx*') or not certified(p, type(blind)('', json.dumps(rows))):
        raise ValueError('multiplication certificate failed')
    decode = tuple(ALPHABET.index(k) for k in p.key)
    powers = tuple(tuple(pow(p.key.index(k), counts[j], 7) for k in ALPHABET) for j in range(8))
    if arm == 'N':
        return native, (decode, powers)
    return grouped, (t, tuple(tuple(decode[v] for v in row) for row in powers))
