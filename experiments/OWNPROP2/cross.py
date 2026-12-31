"""FOLLOW-UP to OWNPROP2, exploratory, on the same twelve fields after the result; opens nothing again. python cross.py SEED | read
Train on ONE sort alone, play all twelve fields. Are 'implies' and 'one of' near each other because one way of reading fits everything, or because they share a structure (after swapping yes and no,
'exactly one of' also says 'if this, then not that')?
FORECAST before running: shared structure. 'one of' alone on the implies fields about 10.5 (own sort 9.35), 'implies' alone on the one-of fields about 15.5 (own 14.04), but 'even sums' alone clearly worse on both:
above 13 and above 17 (70%). If even sums alone comes within 15% of the own sort on both, a general way of reading is the better explanation. Same programs, steps, problems and seeds + 50 as the registered run."""
import sys, json, time, numpy as np, torch, threes
from test import problems, STOCK, SORTS, STEPS, M, OUT
from play import play
from fields_new import NEW
if sys.argv[1] != "read":
    seed = int(sys.argv[1]); sys.stdout.reconfigure(line_buffering=True); torch.set_num_threads(5); t0 = time.time(); R = {}; D = list(problems())
    for j in (2, 0, 1):
        N = threes.train([(f, 0) for f in STOCK[j]], "none", M, 1000 * (seed + 50) + j, STEPS); print(f"{SORTS[j]} trained, {time.time() - t0:.0f} s")
        for i, n, EX, Y, L in D: R.setdefault(n, {})[SORTS[j]] = play(threes.ask_on(N), EX, Y)[0].tolist()
        print(f"  played, {time.time() - t0:.0f} s"); json.dump(R, open(OUT / f"cross_{seed}.json", "w"))
else:
    S = [json.load(open(OUT / f"cross_{s}.json")) for s in (1, 2)]; A = json.load(open(OUT / "test_1.json")); T = {}
    print("trained on one sort alone:  " + " | ".join(SORTS) + " | best without stock")
    for s in SORTS:
        for f in NEW[s]: n = f.__name__; T[n] = [np.mean([np.mean(x[n][j]) for x in S]) for j in SORTS] + [min(np.mean(A[n]["pairs"]), np.mean(A[n]["alone"]), 20)]; print(f"{s:10}{n:8} " + " | ".join(f"{v:6.2f}" for v in T[n]))
        print(f"{s:10}mean     " + " | ".join(f"{v:6.2f}" for v in np.mean([T[f.__name__] for f in NEW[s]], 0)) + "   by seed " + " / ".join(" ".join(f"{np.mean([np.mean(x[f.__name__][j]) for f in NEW[s]]):.2f}" for j in SORTS) for x in S))
