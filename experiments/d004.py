"""D004 finite rewrite trial. Emit one JSON object per seed."""
import json
import resource
from random import Random

from axiom.transformations.expressions7 import Search
from axiom.transformations.rewrite7 import (
    ALPHABET, PAIRS, SHORT, TERMS, cache_all, gates, mine, parse, pretty, probes, via_d002,
)
from experiments.d001 import surface


def generate(seed):
    group = (seed-11400)//8
    rng = Random(seed)
    key = list(ALPHABET)
    rng.shuffle(key)
    rows = []
    for a, b in PAIRS:
        x, y = key.index(ALPHABET[a]), key.index(ALPHABET[b])
        if group == 0:
            z = (x-y) % 7
        elif group == 1:
            z = (2*y-x) % 7
        elif group == 3:
            z = x if x == y else ((x+1) ^ (y+1))-1
        elif group == 5:
            z = rng.randrange(7)
        else:
            z = min(x, y)
        rows.append((ALPHABET[a], ALPHABET[b], 'a' if group == 4 and a == b == 6 else key[z]))
    rng.shuffle(rows)
    return surface(rows)


def oracle(blind):
    # Direct explicit expansions on letters, independent of memoized term evaluation.
    op = {(a, b): z for a, b, z in json.loads(blind.text)}
    truth = {t: [] for t in SHORT+TERMS}
    for i, j in PAIRS:
        v = ALPHABET[i], ALPHABET[j]
        answers = [*v]
        for x in v:
            for y in v:
                answers.append(op[x, y])
        for x in v:
            for y in v:
                for z in v:
                    answers.extend([op[op[x, y], z], op[x, op[y, z]]])
        for t, ans in zip(truth, answers, strict=True):
            truth[t].append(ALPHABET.index(ans))
    return truth


def audit(truth, cache, plans):
    for t in TERMS:
        if [cache[t][p] for p in PAIRS] != truth[t]:
            raise ValueError('cache')
        for name, plan in plans.items():
            if truth[plan[t]] != truth[t]:
                raise ValueError((name, t))
        best = min(gates(u) for u in SHORT+(t,) if truth[u] == truth[t])
        if gates(plans['mine'][t]) != best:
            raise ValueError(('not shortest', t))


def trial(seed, search):
    blind = generate(seed)
    table = parse(blind)
    learned, learn_cost, bad = mine(table)
    hand, hand_cost = probes(table)
    cache, cache_cost = cache_all(table)
    prior, extra, program = via_d002(blind, search)
    plans = dict(mine=learned, hand=hand, d002=prior)
    truth = oracle(blind)
    audit(truth, cache, plans)
    cache[TERMS[0]][0, 0] = (cache[TERMS[0]][0, 0]+1) % 7
    try:
        audit(truth, cache, plans)
    except ValueError as e:
        if str(e) != 'cache':
            raise
    else:
        raise ValueError('accepted mutant')
    costs = dict(raw=[0, 32], cache=[cache_cost, 16])
    for name, setup in [('mine', learn_cost), ('hand', hand_cost), ('d002', 45360+extra)]:
        costs[name] = [setup, sum(gates(t) for t in plans[name].values())]
    if cache_cost != 980 or learn_cost > cache_cost:
        raise ValueError('budget')
    return dict(seed=seed, group=(seed-11400)//8, costs=costs, d002=program, rejected=bad,
                rules={pretty(t): pretty(u) for t, u in learned.items() if t != u})


if __name__ == '__main__':
    search = Search()
    for seed in range(11400, 11448):
        print(json.dumps(trial(seed, search)), flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
            raise MemoryError('macOS RSS')
