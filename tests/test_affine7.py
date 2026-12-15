import json
from itertools import product

from axiom.transformations.affine7 import ALPHABET, Rule, certified, count, learn
from axiom.universe.core import BlindInstance


def blind(data):
    return BlindInstance('', json.dumps(data))


def test_toy_and_forgery():
    add = Rule(ALPHABET, 1, 1, 0)
    triples = [(x,y,add.predict(x,y)) for x,y in product(ALPHABET, repeat=2)]
    assert learn(blind(triples[:1])) == (None, None)
    assert learn(blind(triples))[0] == add
    assert certified(add, blind(triples))
    assert not certified(add, blind(triples[:-1]+triples[:1]))
    assert not certified(add._replace(c=1), blind(triples))
    for target, expected in [('aaa', 49), ('aab', 0)]:
        assert count(add, blind([[(0,1)]*3, target])) == expected
