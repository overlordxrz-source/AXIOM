"""F020 follow-up after REVIEW_F020: remainder under OPTIONAL skipping (post hoc; not preregistered).
Reader: one fixed priority list pi; at each node it may read any unread coordinate c such that every unread
coordinate before c in pi is skippable (rule {a,a',b}); it chooses the best such c. Contains every forced-rule
reader and every fixed set. Also prints the witness trees for the cited instances.
Usage: python f020_optional.py r2 SEED COUNT   |   python f020_optional.py witness MASK FM K LOSS"""
import sys, json, random
from itertools import permutations, product
sys.path.insert(0, 'experiments')
from f020_mechanisms import skip_type, leaf_loss, split, combine, make_solvers, has_b, cube

ALL = {'a', 'a2', 'b'}


def opt_value(n, X, f, K, loss, rule=ALL):
    def V(Xh, unread, K, pi):
        best = leaf_loss(Xh, f, loss)
        if K == 0 or best == 0:
            return best
        for c in pi:
            if not unread >> c & 1:
                continue
            best = min(best, combine([V(ch, unread & ~(1 << c), K - 1, pi) for ch in split(Xh, c)], loss))
            if skip_type(Xh, f, c) not in rule:
                break
        return best
    return min(V(tuple(X), (1 << n) - 1, K, pi) for pi in permutations(range(n)))


def instance(mask, fm, n=4):
    C = cube(n); X = [C[j] for j in range(2 ** n) if mask >> j & 1]
    return X, {x: (fm >> j) & 1 for j, x in enumerate(X)}


def r2(seed, count):
    rng = random.Random(seed); C = cube(4)
    for i in range(count):
        mask = rng.randrange(1, 1 << 16); X = [C[j] for j in range(16) if mask >> j & 1]
        f = {x: rng.randrange(2) for x in X}
        for K in (2, 3):
            for loss in ('WC', 'BY'):
                A, _ = make_solvers(4, f, loss); a = A(tuple(X), 15, K)
                o = opt_value(4, X, f, K, loss); oa = opt_value(4, X, f, K, loss, {'a', 'a2'})
                print(json.dumps(dict(i=i, mask=mask, K=K, loss=loss, A=a, opt_all=o, opt_aa=oa, has_b=has_b(4, X, f))), flush=True)


def witness(mask, fm, K, loss):
    X, f = instance(mask, fm); A, _ = make_solvers(4, f, loss)
    print('A', A(tuple(X), 15, K), 'opt_all', opt_value(4, X, f, K, loss), 'opt_aa', opt_value(4, X, f, K, loss, {'a', 'a2'}), 'has_b', has_b(4, X, f))
    for x in X: print(''.join(map(str, x)), f[x])
    for r in range(4):
        for v in (0, 1):
            Xh = tuple(x for x in X if x[r] == v)
            if Xh:
                print(f'after x{r+1}={v}:', {f'x{k+1}': (A(tuple(c for c in Xh if c[k] == 0), 15 & ~(1 << r) & ~(1 << k), K - 2) if any(c[k] == 0 for c in Xh) else 0) +
                                          (A(tuple(c for c in Xh if c[k] == 1), 15 & ~(1 << r) & ~(1 << k), K - 2) if any(c[k] == 1 for c in Xh) else 0) if loss == 'BY' else None
                                          for k in range(4) if k != r}, 'kinds', {f'x{k+1}': skip_type(Xh, f, k) for k in range(4) if k != r})


if __name__ == '__main__':
    if sys.argv[1] == 'r2':
        r2(int(sys.argv[2]), int(sys.argv[3]))
    else:
        witness(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
