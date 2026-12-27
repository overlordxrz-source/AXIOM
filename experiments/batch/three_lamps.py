"""Three problems in the lamp world, 3 tests, pairs, every possible world: common J against own J (paper: 6 readings and 6 plans; 7 and 27)"""
import itertools as I, check_batch as c
subs = [(0, 1), (0, 2), (1, 2), (0, 1, 2)]; J = list(I.combinations(range(3), 2)); K = [(0,), (1,), (2,)]
def ok(plan, common):
    seen = {}
    for b in (0, 1):
        for js in ([(j,)*3 for j in J] if common else I.product(J, repeat=3)):
            one = [{(tuple((None if t in k else v, b*(t == js[i][r])) for t in plan[i]), v + b) for k in K for v in (0, 1) for r in (0, 1)} for i in range(3)]
            for w in I.product(*one):
                a = tuple(x[1] for x in w)
                if seen.setdefault(tuple(x[0] for x in w), a) != a: return False
    return True
single = lambda common: {(tuple((None if t in k else v, b*(t == j[r])) for t in range(3)), v + b) for b in (0, 1) for j in J for k in K for v in (0, 1) for r in (0, 1)}
for common in (True, False):
    n = {}
    for p in I.product(subs, repeat=3):
        if ok(p, common): s = sum(map(len, p)); n[s] = n.get(s, 0) + 1
    print("common J" if common else "own J", "cheapest", min(n), "plans", n[min(n)])
print("records of one problem alone the same in both worlds:", single(True) == single(False), "(J is drawn in the same way for one problem, so this holds by construction)")
