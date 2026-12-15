"""D002 exploratory pilot. Run as a module, redirect stdout to a fresh file."""
import json
import random
import resource
from itertools import product
from time import process_time_ns as cpu

from axiom.transformations.affine7 import ALPHABET, certified, learn
from axiom.transformations.expressions7 import Search
from experiments.d001 import surface


def generate(seed):
    group = (seed-9200)//12
    rng = random.Random(seed)
    key = list(ALPHABET)
    rng.shuffle(key)
    if group == 1:
        a, b, c = rng.randrange(1, 7), rng.randrange(1, 7), rng.randrange(7)
    if group == 5:
        perm = list(range(7))
        rng.shuffle(perm)

    def output(x, y):
        if group == 0:
            return x+y+1
        if group == 1:
            return a*x+b*y+c
        if group == 2:
            return pow(x, 5, 7)+y
        if group == 3:
            return pow(x+y, 5, 7)
        if group == 4:
            return x*y+x+y
        return perm[(x+y) % 7]

    rows = [(x, y, key[output(key.index(x), key.index(y)) % 7])
            for x, y in product(ALPHABET, repeat=2)]
    rng.shuffle(rows)
    return rows


def score(fit, rows):
    prefix = surface(rows[:16])
    start = cpu()
    p, reason = fit(prefix)
    elapsed = cpu()-start
    start = cpu()
    hits = sum(p.predict(x, y) == z for x, y, z in rows[16:]) if p else 0
    exact = hits == 33
    accepted = certified(p, surface(rows))
    if accepted != exact:
        raise ValueError('certificate mismatch')
    if exact:
        x, y, z = rows[-1]
        mutant = rows[:-1]+[(x, y, ALPHABET[(ALPHABET.index(z)+1) % 7])]
        if certified(p, surface(mutant)):
            raise ValueError('mutant accepted')
    return dict(program=p, reason=reason, hits=hits, status='exact' if exact else
                ('wrong' if p else 'abstain'), fit_ns=elapsed, check_ns=cpu()-start)


def main():
    start = cpu()
    search = Search()
    setup = cpu()-start
    sizes = [len(f) for f, _ in search.levels]
    if sizes != [3, 18, 108, 759]:
        raise ValueError(sizes)
    print(json.dumps(dict(setup_ns=setup, sizes=sizes)), flush=True)
    for seed in range(9200, 9272):
        rows = generate(seed)
        row = dict(seed=seed, group=(seed-9200)//12, d001=score(learn, rows), d002=score(search.fit, rows))
        print(json.dumps(row), flush=True)
        # macOS reports ru_maxrss in bytes.
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
            raise MemoryError('RSS limit')


if __name__ == '__main__':
    main()
