"""D005, frozen local rewrites on fresh trees. Use python -m experiments.d005."""
import json
import resource
from random import Random
from time import process_time_ns as cpu

from axiom.transformations.reuse_terms import compile_tree, execute, rules
from axiom.transformations.rewrite7 import PAIRS, parse
from experiments.d004 import generate, oracle


def query(seed, regime):
    rng = Random(100000+2*seed+regime)
    leaves = list(range(12))
    rng.shuffle(leaves)
    root = leaves[0]
    for leaf in leaves[1:]:
        root = root, leaf
    repeats = 0
    for _ in range(48):
        k = rng.randrange(4)
        a = rng.randrange(12)
        b = rng.randrange(12) if regime else a
        repeats += a == b
        root = (((root, a), b), ((a, root), b), (a, (root, b)), (a, (b, root)))[k]
    return root, [[rng.randrange(7) for _ in range(12)] for _ in range(256)], repeats


def audit(blind):
    truth = oracle(blind)
    for arm in 'HMC':
        plans, _, vectors = rules(parse(blind), arm)
        for t, rhs in plans.items():
            if isinstance(rhs, int):
                actual = truth[rhs]
            else:
                op, a, b = rhs
                actual = [vectors[op][7*p[a]+p[b]] for p in PAIRS]
            if actual != truth[t]:
                raise ValueError((arm, t, rhs))


def check(actual, expected):
    if actual != expected:
        raise ValueError('output')


def trial(seed, regime):
    blind = generate(seed)
    audit(blind)
    tree, assignments, repeats = query(seed, regime)
    table = parse(blind)

    def evaluate(t, v):
        if isinstance(t, int):
            return v[t]
        return table[evaluate(t[0], v), evaluate(t[1], v)]
    expected = [evaluate(tree, v) for v in assignments]
    try:
        check([(expected[0]+1) % 7]+expected[1:], expected)
    except ValueError:
        pass
    else:
        raise ValueError('mutant')
    arms = 'BHMC'
    results = {}
    for rep in range(3):
        offset = (2*seed+regime+rep) % 4
        for arm in arms[offset:]+arms[:offset]:
            start = cpu()
            program, setup, attempts = compile_tree(blind, tree, arm)
            built = cpu()
            one = execute(program, assignments[:1])
            mid = cpu()
            full = execute(program, assignments)
            end = cpu()
            check(one, expected[:1])
            check(full, expected)
            code, tables, _ = program
            size = 49*len(tables)+6*len(code)+2
            if size > 2048:
                raise ValueError('budget')
            results.setdefault(arm, dict(setup=setup, gates=len(code), attempts=attempts,
                                         payload=size, times=[]))['times'].append(
                                             [built-start, mid-built, end-mid])
    return dict(seed=seed, regime=regime, repeats=repeats, results=results)


if __name__ == '__main__':
    for seed in range(11400, 11448):
        for regime in (0, 1):
            print(json.dumps(trial(seed, regime)), flush=True)
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
                raise MemoryError('macOS RSS')
