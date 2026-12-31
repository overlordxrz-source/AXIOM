"""STOPWORTH: exact2 stopped after 6,000 tries; at price 1e-59 that is too early (control 1.4143 instead of 1). Same calculation, longer horizon."""
import numpy as np, time, exact2
from exact import REL
R = ['nothing', 'one free try', 'leader, k = 0', 'leader, k = 1/2', 'leader, k = 1', 'leader, k = 2', 'size, 9 in 10', 'size, 7 in 10', 'size, certain']; PLAN = ((40, 9000), (59, 10000), (59, 13000), (120, 20000))
def job(r, j, N): return sum(g * exact2.gapbill(j, p, N) for g, p in REL[r])
if __name__ == '__main__':
    from multiprocessing import Pool
    import repair
    t0 = time.time(); todo = [(r, j + i / 5, N) for j, N in PLAN[::-1] for r in R for i in range(5) if j < 100 or i in (0, 2)]
    with Pool(6) as P: got = dict(zip(todo, P.starmap(repair.job, todo, 1)))
    print('tries saved; price 1e-j, horizon N:', PLAN)
    for r in R[1:]: print(f'  {r:<18}', *(f"{np.mean([got['nothing', j + i / 5, N] - got[r, j + i / 5, N] for i in ((0, 2) if j > 99 else range(5))]):9.4f}" for j, N in PLAN))
    print(f'{time.time() - t0:.0f} s')
