"""D002. Exhaustive small-tree synthesis under simultaneous label permutations."""
import json
from itertools import permutations, product
from operator import add, mul, sub
from typing import NamedTuple

import numpy as np

from .affine7 import ALPHABET

OPS = {'+': add, '-': sub, '*': mul}
PAIRS = tuple(product(range(7), repeat=2))


def grammar():
    """Map truth vectors to one shortest postfix expression. Pointwise composition
    makes equivalent subtrees interchangeable in every larger expression.
    """
    x, y = zip(*PAIRS)
    levels = [{x: 'x', y: 'y', (1,)*49: '1'}]
    known = set(levels[0])
    for size in range(1, 4):
        level = {}
        for v, name in levels[-1].items():
            level[tuple(pow(t, 5, 7) for t in v)] = name + 'I'
        for j in range(size):
            for (a, sa), (b, sb), (op, fn) in product(
                    levels[j].items(), levels[size-1-j].items(), OPS.items()):
                level[tuple(fn(u, v) % 7 for u, v in zip(a, b))] = sa + sb + op
        levels.append({k: v for k, v in level.items() if k not in known})
        known.update(level)
    return levels


class Program(NamedTuple):
    key: str
    postfix: str
    cost: int

    def predict(self, x, y):
        """Execute the expression independently of the synthesis truth vectors."""
        stack = []
        for token in self.postfix:
            if token == 'I':
                t = stack.pop()
                stack.append(pow(t, -1, 7) if t else 0)
            elif token in OPS:
                right, left = stack.pop(), stack.pop()
                stack.append(OPS[token](left, right) % 7)
            else:
                stack.append({'x': self.key.index(x), 'y': self.key.index(y), '1': 1}[token])
        if len(stack) != 1:
            raise ValueError('malformed program')
        return self.key[stack[0]]


class Search:
    def __init__(self):
        self.maps = np.array(list(permutations(range(7))), dtype=np.uint8)
        self.inverse = self.maps.argsort(axis=1)
        self.levels = [(np.array(list(d), dtype=np.uint8), list(d.values())) for d in grammar()]

    def fit(self, blind):
        examples = json.loads(blind.text)
        if not examples:
            return None, 'empty'
        x, y, z = np.array([[ALPHABET.index(t) for t in row] for row in examples]).T
        indices = (7*self.maps[:, x] + self.maps[:, y]).T
        targets = self.maps[:, z].T
        for cost, (functions, names) in enumerate(self.levels):
            # One broadcast at the first example. Later filters shrink the live set.
            mask = functions[:, indices[0]] == targets[0]
            for cells, outputs in zip(indices[1:3], targets[1:3]):
                mask &= functions[:, cells] == outputs
            f, m = np.nonzero(mask)
            del mask
            for cells, outputs in zip(indices[3:], targets[3:]):
                keep = functions[f, cells[m]] == outputs[m]
                f, m = f[keep], m[keep]
                if not len(f):
                    break
            if not len(f):
                continue
            first = None
            for fi, mi in zip(f, m):
                coords = self.maps[mi]
                grid = (7*coords[:, None] + coords).ravel()
                table = self.inverse[mi, functions[fi, grid]]
                if first is None:
                    first = table
                elif not np.array_equal(first, table):
                    return None, 'ambiguous'
            key = ''.join(ALPHABET[i] for i in self.inverse[m[0]])
            return Program(key, names[f[0]], cost), 'proposal'
        return None, 'no fit'
