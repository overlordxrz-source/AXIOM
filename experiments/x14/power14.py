"""What X14 can detect: the registered verdict functions on simulated seeds. python power14.py"""
import sys; sys.path.insert(0, 'experiments/x14'); from score14 import *
r = np.random.default_rng(1418); N = 2000
print('Part A (matching margin 5, rule transfer margin 2), working control, gains over same and untrained equal to the gain over none; family spread SD 5 points')
for mg, gains in ((MA, (0, 2.5, 5, 7.5, 10)), (MR, (0, 1, 2, 3, 4, 6))):
    for g in gains:
        for sd in (1., 2., 4.):
            c = {}
            for _ in range(N):
                f = r.normal(0, 5) / 12 ** .5; d = [r.normal(g + f, sd, 6) for _ in range(3)]; se = (d[0].var(ddof=1) / 6 + 25 / 12) ** .5; v = verdict(ci(d[0]), [ci(d[1])[1], ci(d[2])[1]], d[0].mean() - 1.96 * se, (3 * mg, mg, 5 * mg), mg, True, -9e9); c[v] = c.get(v, 0) + 1
            print(f'  margin {mg} true gain {g:4} seed SD {sd}:', {k: round(v / N, 2) for k, v in sorted(c.items())})
print('Part B (matching margin 5, rule transfer margin 2); each chain network has its own noise; cut and the middle-only networks centred on 0, own level 50 plus the gain, all with the same noise')
for mg, gains in ((MB, (0, 2.5, 5, 10, 20)), (MC, (0, 1, 2, 4, 8))):
    for g in gains:
        for sd in (1., 3., 6., 12., 18.):
            c = {}
            for _ in range(N): a, b, u, m1, m2, l1, l2 = (r.normal(m, sd, 6) for m in (g, g, 0, 0, 0, g, g)); v = composed(ci((a + b) / 2), [ci(a)[1], ci(b)[1]], 50 + ci((l1 + l2) / 2)[1], ci((a + b - m1 - m2) / 2)[1], (8 * mg, 4 * mg, 12 * mg), ci(u, .995), mg); c[v] = c.get(v, 0) + 1
            print(f'  margin {mg} true gain {g:4} seed SD {sd}:', {k: round(v / N, 2) for k, v in sorted(c.items())})
