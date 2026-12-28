"""reviewer's checks of Theorem 15(a): worlds with several cheapest plans, plans whose readings touch unknowns outside q, and (outside the theorem) known facts"""
import random, itertools, sys
from lin import reduce_rows, in_span, rank, price
P = 1000003; r = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
def sparse(N, k): v = [0] * N; [v.__setitem__(j, r.randrange(1, P)) for j in r.sample(range(N), k)]; return v
def inv(B):
    n = len(B); A = [list(x) + [int(i == j) for j in range(n)] for i, x in enumerate(B)]
    for c in range(n):
        piv = next(i for i in range(c, n) if A[i][c]); A[c], A[piv] = A[piv], A[c]; v = pow(A[c][c], P - 2, P); A[c] = [x * v % P for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]: f = A[i][c]; A[i] = [(x - f * y) % P for x, y in zip(A[i], A[c])]
    return [x[n:] for x in A]
mul = lambda v, T: [sum(v[k] * T[k][j] for k in range(len(v))) % P for j in range(len(T[0]))]
sup = lambda v: frozenset(i for i, x in enumerate(v) if x % P)
c = dict(worlds=0, several_plans=0, plan_wider_than_q=0, axes=0, q_exact=0, prices_same=0, other_plans_singletons=0, other_plans_total=0,
         lookalike_sets=0, lookalike_not_plan=0, withK_worlds=0, withK_q_exact=0)
while c["worlds"] < 300:
    N = r.randint(4, 6); R = [sparse(N, r.choice([1, 2, 3])) for _ in range(r.randint(N, N + 3))]
    if r.random() < .5: R.append(list(R[r.randrange(len(R))]))  # a repeated reading makes several cheapest plans likelier
    q = sparse(N, r.choice([1, 2, 3])); f, plans = price(R, [q], [], P)
    if not f: continue
    c["worlds"] += 1; c["several_plans"] += len(plans) > 1; S = plans[r.randrange(len(plans))]
    c["plan_wider_than_q"] += bool(set().union(*[sup(R[i]) for i in S]) - sup(q))
    B = [R[i] for i in S]
    for j in range(N):
        e = [int(k == j) for k in range(N)]
        if rank(B + [e], P) > len(B): B.append(e)
    T = inv(B); R2 = [mul(v, T) for v in R]; q2 = mul(q, T)
    c["axes"] += all(sup(R2[i]) == {j} for j, i in enumerate(S)); c["q_exact"] += sup(q2) == set(range(f))
    f2, plans2 = price(R2, [q2], [], P); c["prices_same"] += f2 == f and sorted(plans2) == sorted(plans)
    for S2 in plans2:
        if S2 == S: continue
        c["other_plans_total"] += 1; c["other_plans_singletons"] += all(len(sup(R2[i])) == 1 for i in S2)
    # sets of f readings whose supports lie inside q2's support, look alike to the plan but are not plans
    inside = [i for i in range(len(R2)) if sup(R2[i]) <= sup(q2)]
    for S3 in itertools.combinations(inside, f):
        c["lookalike_sets"] += 1; c["lookalike_not_plan"] += not in_span(reduce_rows([R2[i] for i in S3], P), q2, P)
# with a known fact: the representation of 15(a) built from a plan S for f(q | K) need not leave q with exactly S's unknowns
while c["withK_worlds"] < 100:
    N = r.randint(4, 6); R = [sparse(N, r.choice([1, 2])) for _ in range(r.randint(N - 1, N + 1))]; K = [sparse(N, 2)]; q = sparse(N, 3)
    f, plans = price(R, [q], K, P)
    if not f or rank([R[i] for i in plans[0]] + K, P) < f + 1: continue
    c["withK_worlds"] += 1; S = plans[0]; B = [R[i] for i in S]
    for j in range(N):
        e = [int(k == j) for k in range(N)]
        if rank(B + [e], P) > len(B): B.append(e)
    T = inv(B); c["withK_q_exact"] += sup(mul(q, T)) == set(range(f))
print(c)
