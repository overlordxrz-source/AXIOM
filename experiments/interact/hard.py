"""hard.py: is it hard to see whether two questions save anything together, even when the best plan of each is known?   (small exact check of the construction in INTERACTING_QUESTIONS.md)
3B things and some triples of them; each triple is a reading (sum of its three unknowns); t = sum of all 3B unknowns. t needs B readings exactly if some of the triples cover every thing once, else more.
n = B + 1. Bundle 1: n fresh readings for q1; bundle 2: n for q2; bundle 3: n readings mixing q1, q2, t and n - 2 private unknowns. Claim: each question alone costs n (known plan), both cost 2n - 1 if there is such a cover, else 2n."""
import itertools, random, sys
from realize import P, rank_basis
def test(B, T, r):
    n = B + 1; N = 3 * B; w = 2 + N + 2 * (n - 1) + (n - 2); at = 2 + N; R = []
    def row(d): x = [0] * w; [x.__setitem__(c, v) for c, v in d.items()]; return x
    g = lambda: r.randrange(1, P)
    for q in (0, 1): z = range(at, at + n - 1); at += n - 1; R += [row({q: g(), **{c: g() for c in z}}) for _ in range(n)]
    z = range(at, at + n - 2)
    for _ in range(n): a = g(); R.append(row({0: g(), 1: g(), **{2 + i: a for i in range(N)}, **{c: g() for c in z}}))
    R += [row({2 + i: 1 for i in t}) for t in T]; cover = any(len(set(sum(c, ()))) == N for c in itertools.combinations(T, B))
    def ans(S): D = rank_basis([R[i] for i in S]); return [q in D and not any(x for j, x in enumerate(D[q]) if j != q) for q in (0, 1)]
    f = [None, None, None]
    for s in range(1, 2 * n + 1):
        for S in itertools.combinations(range(len(R)), s):
            if s < n - 1: continue
            a = ans(S)
            for i, ok in enumerate((a[0], a[1], a[0] and a[1])):
                if ok and f[i] is None: f[i] = s
        if None not in f: break
    return n, cover, f
if __name__ == "__main__":
    r = random.Random(5); c = {}
    for _ in range(int(sys.argv[1])):
        T = r.sample(list(itertools.combinations(range(6), 3)), r.randint(3, 5)); n, cover, f = test(2, T, r); k = (("cover" if cover else "no cover"), tuple(f)); c[k] = c.get(k, 0) + 1
    print(f"B = 2, n = {n}: (cover?, cost of q1, of q2, of both): how often", c)
