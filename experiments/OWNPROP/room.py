"""CHECK FOR ROOM, before anything is registered (31 December 2026). python room.py FOLD (0 to 3)
First start crashed before any price (field colours drew too few states in rare cases; mended, nothing else changed).
A new field, 8 example states of a new arrangement, then a state to find out: 1 for each question, 5 for each wrong guess.
Fold g holds out field g of each sort. Nets of one build, same steps, trained on: all 9 other fields (told nothing) | the 3 of the same sort (we tell which experience helps) | the 6 of the other sorts.
Without stock: pairs, alone, asking everything (20). Best thinkable: knows the arrangement.
RULE, fixed before training: there is room if the net told the sort pays at most .85 of the net from the other sorts AND at most .85 of the best way without stock, in at least 8 of 12 held-out fields
(with two folds: 4 of 6). Otherwise stop. FORECAST: told 13, all 14, other sorts 19, best without stock 18.5, knows 8.5; room 65%; weakest: even sums, where the told net may not beat 20 (50%)."""
import sys, time, numpy as np, torch
from fields import SORTS; from net import *; from play import *
sys.stdout.reconfigure(line_buffering=True); torch.set_num_threads(4)
STEPS, TEST = 2500, 300

if __name__ == "__main__":
    g = int(sys.argv[1]); t0 = time.time(); out = {s: L[g] for s, L in SORTS.items()}; ins = {s: [f for f in L if f is not out[s]] for s, L in SORTS.items()}
    nets = {"all": train(sum(ins.values(), []), 10 * g, STEPS)}; print(f"fold {g}: all, {time.time() - t0:.0f} s")
    for i, s in enumerate(SORTS):
        nets["same " + s] = train(ins[s], 10 * g + 1 + i, STEPS); nets["other " + s] = train(sum([ins[z] for z in SORTS if z != s], []), 10 * g + 4 + i, STEPS); print(f"  {s}, {time.time() - t0:.0f} s")
    print("price of a state (questions asked / guessed wrong)\n" + " " * 20 + "told the sort | told nothing | other sorts | pairs | alone | knows the arrangement")
    for i, (s, f) in enumerate(out.items()):
        r = np.random.default_rng(7000 + 10 * g + i); X = [f(r, 3009) for _ in range(TEST)]; EX = np.stack([x[1:9] for x in X]); Y = np.stack([x[0] for x in X])
        R = [play(q, EX, Y) for q in (by_net(nets["same " + s]), by_net(nets["all"]), by_net(nets["other " + s]), pairs, alone, knower([x[9:] for x in X]))]
        print(f"{s:10}{f.__name__:10}" + " | ".join(f"{a.mean():5.2f} ({b.mean():.1f}/{c.mean():.2f})" for a, b, c in R))
    print(f"{time.time() - t0:.0f} s")
