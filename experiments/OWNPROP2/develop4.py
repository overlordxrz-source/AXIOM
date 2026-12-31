"""DEVELOPMENT on spent fields; decides nothing except M. One stock (two fields of each sort), five other fields to play; which code z helps? python develop4.py M"""
import sys, time, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "OWNPROP"))
import numpy as np, torch
from fields import *; from play import play, knower, pairs, alone; import threes
sys.stdout.reconfigure(line_buffering=True); torch.set_num_threads(5); t0 = time.time(); M = int(sys.argv[1])
stock = [(river, 0), (kinds, 0), (colours, 1), (boxes, 1), (lamps, 2), (borders, 2)]; far = [(scales, 0), (skills, 0), (jobs, 1), (slots, 1), (code, 2)]; D = []
for k, (f, i) in enumerate(far):
    r = np.random.default_rng(950 + k); X = [threes.draw(f, r, 2000 + M) for _ in range(200)]; EX, Y = np.stack([x[1:M + 1] for x in X]), np.stack([x[0] for x in X]); D.append((i, EX, Y))
    print(f"M {M} {f.__name__:8} pairs {play(pairs, EX, Y)[0].mean():.2f} alone {play(alone, EX, Y)[0].mean():.2f} knows {play(knower([x[M + 1:] for x in X]), EX, Y)[0].mean():.2f}")
for arm in ("none", "told", "own", "plain"):
    n = threes.train(stock, arm, M, 4, 2400); q = [play(threes.ask_on(n, i if arm == "told" else None), EX, Y)[0].mean() for i, EX, Y in D]
    w = "" if arm != "told" else " | told a wrong sort " + " ".join(f"{play(threes.ask_on(n, (i + 1) % 3), EX, Y)[0].mean():.2f}" for i, EX, Y in D)
    print(f"M {M} {arm:6}" + " ".join(f"{f.__name__} {v:.2f} " for (f, _), v in zip(far, q)) + f" mean {np.mean(q):.2f}{w}   {time.time() - t0:.0f} s")
