"""DEVELOPMENT on the twelve spent fields of OWNPROP; decides nothing. Can this learner use every sort when trained on that sort? How many examples M? python develop.py M SEED"""
import sys, time, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "OWNPROP"))
import numpy as np, torch
from fields import SORTS; from play import play, knower, pairs, alone; import threes
sys.stdout.reconfigure(line_buffering=True); torch.set_num_threads(5); t0 = time.time()
M, seed = int(sys.argv[1]), int(sys.argv[2]); S = list(SORTS); T = {}
for i, s in enumerate(S):
    for g in (0, 1):
        f = SORTS[s][g]; r = np.random.default_rng(500 + 10 * i + g); X = [threes.draw(f, r, 2000 + M) for _ in range(150)]; T[s, g] = f.__name__, np.stack([x[1:M + 1] for x in X]), np.stack([x[0] for x in X]), [x[M + 1:] for x in X]
for i, s in list(enumerate(S))[::-1]:
    n = threes.train([(f, i) for f in SORTS[s][2:]], "none", M, seed, 1200)
    for g in (0, 1):
        name, EX, Y, L = T[s, g]; print(f"M {M} {s:10}{name:8} same sort (2 fields) {play(threes.ask(n), EX, Y)[0].mean():.2f} pairs {play(pairs, EX, Y)[0].mean():.2f} alone {play(alone, EX, Y)[0].mean():.2f} knows {play(knower(L), EX, Y)[0].mean():.2f}   {time.time() - t0:.0f} s")
