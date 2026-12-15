from axiom.transformations.rewrite7 import TERMS, PAIRS, mine, cache_all, probes


def test_repeated_cancellation():
    table = {(x, y): (x-y) % 7 for x, y in PAIRS}
    plan, reads, _ = mine(table)
    assert len(plan) == len(TERMS) == 16
    assert plan[0, (0, 1)] == probes(table)[0][0, (0, 1)] == 1
    assert cache_all(table)[1] == 980 and reads <= 980


def test_false_shortcut():
    table = {(x, y): (x-y) % 7 for x, y in PAIRS}
    table[6, 6] = 3
    plan, _, bad = mine(table)
    assert plan[0, (0, 1)] != 1
    assert any(t == '(x*(x*y))' and u == 'y' for t, u, _ in bad)
