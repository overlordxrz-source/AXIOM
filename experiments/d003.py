"""D003 diagnostics on a busy host. Use python -m experiments.d003."""
import json
import resource
from itertools import product
from random import Random
from time import perf_counter_ns, process_time_ns

from axiom.transformations.reuse7 import ALPHABET, compile_fold
from experiments.d001 import surface


def generate(seed):
    rng = Random(seed)
    key = list(ALPHABET)
    rng.shuffle(key)
    rows = []
    for a, b in product(ALPHABET, repeat=2):
        x, y = key.index(a), key.index(b)
        rows.append((a, b, key[(x*y+x+y) % 7]))
    rng.shuffle(rows)
    word = [j for j in range(8) for _ in range(28+j)]
    rng.shuffle(word)
    assignments = [[x]*8 for x in range(7)] + [rng.choices(range(7), k=8) for _ in range(249)]
    return rows, word, assignments


def oracle(rows, word, values):
    table = {(x, y): z for x, y, z in rows}
    answer = []
    for assignment in values:
        letters = [ALPHABET[assignment[k]] for k in word]
        out = letters[0]
        for letter in letters[1:]:
            out = table[out, letter]
        answer.append(ALPHABET.index(out))
    return answer


def timed(fn, *args):
    start, wall = process_time_ns(), perf_counter_ns()
    result = fn(*args)
    return result, [process_time_ns()-start, perf_counter_ns()-wall]


def batch(fn, plan, assignments):
    return [fn(plan, x) for x in assignments]


def check(actual, expected):
    if actual != expected:
        raise ValueError('incorrect output')


def trial(seed):
    rows, word, values = generate(seed)
    data = surface([rows, word])
    truth = oracle(rows, word, values)
    arms = 'STLDN'
    times = {k: [] for k in arms}
    for rep in range(3):
        plans = {}
        offset = (seed+rep) % len(arms)
        for arm in arms[offset:]+arms[:offset]:
            (fn, plan), setup = timed(compile_fold, data, arm)
            one, t1 = timed(batch, fn, plan, values[:1])
            many, t256 = timed(batch, fn, plan, values)
            check(one, truth[:1])
            check(many, truth)
            times[arm].append([setup, t1, t256])
            plans[arm] = fn, plan
        check(plans['L'], plans['D'])
        decode, powers = plans['N'][1]
        check(tuple(tuple(decode[v] for v in row) for row in powers), plans['L'][1][1])
    try:
        check([(truth[0]+1) % 7]+truth[1:], truth)
    except ValueError:
        pass
    else:
        raise ValueError('output mutation accepted')
    bad = rows.copy()
    i = next(i for i, (x, y, _) in enumerate(rows) if i >= 16 and x != y)
    x, y, z = bad[i]
    bad[i] = x, y, ALPHABET[(ALPHABET.index(z)+1) % 7]
    for arm, msg in [('L', 'laws failed'), ('D', 'multiplication certificate failed')]:
        try:
            compile_fold(surface([bad, word]), arm)
        except ValueError as e:
            if str(e) != msg:
                raise
        else:
            raise ValueError('table mutation accepted')
    return dict(seed=seed, gates=len(word)-1, identical=True, controls=3,
                histogram=[truth.count(i) for i in range(7)], times=times)


if __name__ == '__main__':
    for seed in range(10300, 10312):
        print(json.dumps(trial(seed)), flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
            raise MemoryError('RSS exceeded on macOS')
