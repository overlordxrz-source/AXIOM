"""DEVELOPMENT on the twelve spent fields, third look; decides nothing. For each sort: train on two fields, play two others. The field 'turns' has no group of three that settles anything and is left out. python develop3.py M SORT"""
import sys, time, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "OWNPROP"))
import numpy as np, torch
from fields import *; from play import play, knower, pairs, alone; import threes
sys.stdout.reconfigure(line_buffering=True); torch.set_num_threads(5); t0 = time.time()
M, i = int(sys.argv[1]), int(sys.argv[2]); L = [[(river, kinds), (scales, skills)], [(colours, boxes), (jobs, slots)], [(lamps, borders), (code,)]][i]
n = threes.train([(f, i) for f in L[0]], "none", M, 3, 1200)
for f in L[1]:
    r = np.random.default_rng(900 + i); X = [threes.draw(f, r, 2000 + M) for _ in range(150)]; EX, Y = np.stack([x[1:M + 1] for x in X]), np.stack([x[0] for x in X])
    print(f"M {M} {f.__name__:8} " + " | ".join(f"{a} {play(q, EX, Y)[0].mean():.2f}" for a, q in [("one look", threes.ask(n)), ("looks again", threes.ask_on(n)), ("pairs", pairs), ("alone", alone), ("knows", knower([x[M + 1:] for x in X]))]) + f"   {time.time() - t0:.0f} s")
