import pytest
from itertools import product

from axiom.transformations.reuse7 import compile_fold, laws, power
from experiments.d001 import surface


class Probe(list):
    reads = 0

    def __getitem__(self, k):
        self.reads += 1
        return super().__getitem__(k)


def test_counts_and_laws():
    t = Probe((x+y) % 7 for x, y in product(range(7), repeat=2))
    assert laws(t) and t.reads == 1470
    assert power(t, 2, 5) == 3 and t.reads == 1474
    t[0] = 1
    assert not laws(t)  # symmetric yet nonassociative


def test_fold():
    rows = [(chr(97+x), chr(97+y), chr(97+(x+y) % 7)) for x, y in product(range(7), repeat=2)]
    instance = surface([rows, list(range(8))*2])
    for arm in 'STL':
        f, plan = compile_fold(instance, arm)
        assert f(plan, [1]*8) == 2
    with pytest.raises(ValueError, match='certificate'):
        compile_fold(instance, 'D')
