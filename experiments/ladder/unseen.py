"""Does the ceiling of CARRIED_OVER.md, section 2, survive when a learner sees only the solutions it finds itself? (24 December 2026). World of section 4, smaller: 6 places in 3 groups (90 ways, 6.5 bits), 10 fresh signs per problem (720 candidates per way). Budget B tries per problem.
Fresh learner: exact Bayes over the 90 ways, learns from failures too, tries the most probable untested candidates. python experiments/ladder/unseen.py"""
import numpy as np
F, V, n = 90, 720, 400; r = np.random.default_rng(3)
def life(B, shown):
    true = r.integers(F); p = np.full(F, 1 / F); save = 0.; solved = with_M = 0; path = []
    for k in range(n):
        save += np.log2((1 / V) / (p[true] / V)); pos = r.integers(V); left = B; t = np.zeros(F, int)          # surprise(fresh) - surprise(M) on this problem, before it is tried
        for f in np.lexsort((r.random(F), -p)):                                                                 # equal chance per candidate inside a way: whole ways in order of probability
            t[f] = min(left, V); left -= t[f]
            if not left: break
        hit = pos < t[true]; solved += hit; with_M += pos < min(B, V)
        if hit or shown: p = np.eye(F)[true]                                                                    # a seen solution gives the way away
        else: p = p * (1 - t / V); p /= p.sum()
        path.append(save)
    return path[0], path[9], path[99], path[-1], solved, with_M
print(f'length of what is carried over: {np.log2(F):.2f} bits. Surprise saved after 1 / 10 / 100 / {n} problems, and problems solved (mean of 300 lives)')
for B in (72, 360, 720, 7200, F * V):
    for shown in (True, False): m = np.mean([life(B, shown) for _ in range(300)], 0); print(f'   budget {B:6d}, solutions {"shown afterwards" if shown else "seen only if found"}: ' + ' / '.join(f'{x:7.1f}' for x in m[:4]) + f' bits | solved: fresh {m[4]:6.1f}, with M {m[5]:6.1f} of {n}')
print('the same for longer ways, not simulated: problems a fresh learner needs on average before its first success at a budget of V tries per problem = half the number of ways:', {f'{b} bits': 2 ** b // 2 for b in (10, 20, 30)})
