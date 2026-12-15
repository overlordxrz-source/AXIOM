from axiom.transformations.reuse_terms import compile_tree, execute
from axiom.transformations.rewrite7 import PAIRS
from axiom.universe.core import BlindInstance
import json


def toy():
    return BlindInstance('', json.dumps([[chr(x+97), chr(y+97), chr((x-y)%7+97)] for x,y in PAIRS]))


def test_cancel_and_survive():
    for arm in 'MHC':
        p, _, _ = compile_tree(toy(), (0, (0, 1)), arm)
        assert p == ([], [], 1)
        q, _, _ = compile_tree(toy(), (0, (1, 2)), arm)
        assert q == compile_tree(toy(), (0, (1, 2)), 'B')[0]
        assert len(q[0]) == 2


def test_share():
    p, _, _ = compile_tree(toy(), ((0, 1), (0, 1)), 'B')
    assert len(p[0]) == 2
    assert execute(p, [range(12)]) == [0]
