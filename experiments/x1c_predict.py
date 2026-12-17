"""X1c: structural transfer when verifying an answer costs as much as solving (prediction, not search).

Same black box as X1 (experiments/x1_transfer.py, imported unchanged). Task: given the presented start s and a
random action word w of length L, output the presented state after applying w. Every action application is a
query. DIRECT simulates w (L queries, exact). No cheap check of a transferred answer exists: checking = DIRECT.

Routes
  DIRECT        simulate w.
  TRY           read d_i = act_i(s) XOR s (k queries); answer s XOR sum of d_i over actions used an odd number of
                times. Exact iff every action is a translation of the observed bits on the states w visits.
  REDUCE        apply once each action used an odd number of times (<= k queries). Exact iff actions commute and
                are involutions along the way.
  DET(gen, t)   TRANS test on t question states; pass -> TRY. Else INVC test on t states; pass -> REDUCE.
                Else DIRECT. Question generators: WALK (next state of a random walk from s, 1 query each,
                correlated) and FRESH (s with a random subset of actions applied, about k/2 queries each).
Truth is computed from the hidden dynamics without counting queries.
"""
import json
import random
import sys

from experiments import x1_transfer as X


def hidden_run(box, x, w):
    for i in w:
        nx = x ^ box.cols[i]
        if box.decoy and i == box.decoy[0] and x & box.decoy[1] == 0:
            nx ^= box.decoy[2]
        x = nx
    return x


def odd(w, k):
    c = [0]*k
    for i in w:
        c[i] ^= 1
    return [i for i in range(k) if c[i]]


def questions(box, gen, t, rng):
    if gen == 'WALK':
        return X.walk_states(box, t, rng)
    out = []
    for _ in range(t):
        out.append(box.run(box.s, [i for i in range(box.k) if rng.random() < .5]))
    return out


def trans_ok(box, ys, d):
    return all(box.apply(y, i) ^ y == d[i] for y in ys for i in range(box.k))


def invc_ok(box, ys, rng, pairs=4):
    for y in ys:
        for i in range(box.k):
            if box.apply(box.apply(y, i), i) != y:
                return False
        for _ in range(pairs):
            i, j = rng.sample(range(box.k), 2)
            if box.run(y, [i, j]) != box.run(y, [j, i]):
                return False
    return True


def route(box, name, w, rng):
    k = box.k
    if name == 'DIRECT':
        return box.run(box.s, w), 'DIRECT'
    if name == 'TRY':
        d = [box.apply(box.s, i) ^ box.s for i in range(k)]
        y = box.s
        for i in odd(w, k):
            y ^= d[i]
        return y, 'TRY'
    if name == 'REDUCE':
        return box.run(box.s, odd(w, k)), 'REDUCE'
    _, gen, t = name.split('-')
    ys = questions(box, gen, int(t), rng)
    d = [box.apply(box.s, i) ^ box.s for i in range(k)]
    if trans_ok(box, [box.s]+ys, d):
        y = box.s
        for i in odd(w, k):
            y ^= d[i]
        return y, 'TRY'
    if invc_ok(box, ys, rng):
        return box.run(box.s, odd(w, k)), 'REDUCE'
    return box.run(box.s, w), 'DIRECT'


ROUTES = ('DIRECT', 'TRY', 'REDUCE', 'DET-WALK-8', 'DET-WALK-32', 'DET-FRESH-8', 'DET-FRESH-32')


def cells(full):
    for k in ((8, 12, 16, 20) if full else (6,)):
        for pres in ('E0', 'E1', 'E2'):
            yield k, pres, 0
        for m in ((2, 4, 6) if full else (1, 2)):
            yield k, 'E1', m


def main(full, n, L, seed):
    for k, pres, m in cells(full):
        for idx in range(n):
            for name in ROUTES:
                rng = random.Random(f'{seed}-{k}-{pres}-{m}-{idx}')
                box = X.Box(k, pres, rng, m)
                w = [rng.randrange(k) for _ in range(L)]
                truth = box.enc(hidden_run(box, box.s_hidden, w))
                y, used = route(box, name, w, random.Random(f'{seed}-route-{name}-{k}-{pres}-{m}-{idx}'))
                print(json.dumps(dict(k=k, pres=pres, m=m, idx=idx, L=L, route=name, used=used, queries=box.q,
                                      correct=y == truth)), flush=True)


def selftest():
    for pres in ('E0', 'E1'):
        box = X.Box(8, pres, random.Random(1))
        r2 = random.Random(2)
        w = [r2.randrange(8) for _ in range(300)]
        assert len(odd(w, 8)) >= 2
        truth = box.enc(hidden_run(box, box.s_hidden, w))
        assert route(box, 'DIRECT', w, random.Random(3))[0] == truth          # truth matches simulation
        assert route(box, 'TRY', w, random.Random(3))[0] == truth             # positive control
        assert route(box, 'REDUCE', w, random.Random(3))[0] == truth
    box = X.Box(8, 'E2', random.Random(1))
    r2 = random.Random(2)
    w = [r2.randrange(8) for _ in range(300)]
    truth = box.enc(hidden_run(box, box.s_hidden, w))
    assert route(box, 'REDUCE', w, random.Random(3))[0] == truth              # group structure survives E2
    assert route(box, 'TRY', w, random.Random(3))[0] != truth                 # negative control: no translation
    assert route(box, 'DET-FRESH-8', w, random.Random(3))[1] == 'REDUCE'
    wrong = 0
    for s in range(20):                                                       # decoy m=1 breaks TRY on long words
        box = X.Box(8, 'E1', random.Random(s), 1)
        r2 = random.Random(s+99)
        w = [r2.randrange(8) for _ in range(500)]
        truth = box.enc(hidden_run(box, box.s_hidden, w))
        wrong += route(box, 'TRY', w, random.Random(3))[0] != truth
        assert route(box, 'DIRECT', w, random.Random(3))[0] == truth
    assert wrong >= 15, wrong
    return 'x1c self-test passed'


if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        print(selftest())
    else:
        main(sys.argv[1] == 'full', int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
