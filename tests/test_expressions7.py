from itertools import product

from axiom.transformations.affine7 import ALPHABET, certified
from axiom.transformations.expressions7 import Program, Search
from experiments.d001 import surface


def test_all_compiled_vectors():
    search = Search()
    assert [len(f) for f, _ in search.levels] == [3, 18, 108, 759]
    for cost, (functions, names) in enumerate(search.levels):
        for vector, text in zip(functions, names):
            p = Program(ALPHABET, text, cost)
            assert sum(t in '+-*I' for t in text) == cost
            assert list(vector) == [ALPHABET.index(p.predict(x, y))
                                    for x, y in product(ALPHABET, repeat=2)]


def test_unseen_and_ambiguity():
    search = Search()
    assert search.fit(surface([('a', 'a', 'a')])) == (None, 'ambiguous')
    rows = [(x, y, ALPHABET[(i*j) % 7]) for i, x in enumerate(ALPHABET)
            for j, y in enumerate(ALPHABET)]
    p, _ = search.fit(surface(rows))
    assert certified(p, surface(rows))
    assert not certified(p, surface(rows[:-1]+[('g', 'g', 'a')]))
