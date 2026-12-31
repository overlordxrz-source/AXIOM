"""OWNPROP2, the registered run (research/preregistrations/OWNPROP2.md). python test.py SEED  trains 7 nets of one build on the old fields and plays all 12 new fields; python test.py read  applies the rules."""
import sys, time, json, pathlib; ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "experiments/OWNPROP"))
import numpy as np, torch
import fields as old, threes; from fields_new import NEW; from play import play, knower, pairs, alone
M, STEPS, TEST = 16, 1800, 150; SORTS = list(NEW); OUT = ROOT / "results/OWNPROP2"
STOCK = [[old.scales, old.skills, old.river, old.kinds], [old.jobs, old.slots, old.colours, old.boxes], [old.lamps, old.code, old.borders]]


def problems():
    for i, s in enumerate(SORTS):
        for g, f in enumerate(NEW[s]):
            r = np.random.default_rng(60000 + 10 * i + g); X = [threes.draw(f, r, 2000 + M) for _ in range(TEST)]
            yield i, f.__name__, np.stack([x[1:M + 1] for x in X]), np.stack([x[0] for x in X]), [x[M + 1:] for x in X]


def run(seed):
    sys.stdout.reconfigure(line_buffering=True); torch.set_num_threads(5); t0 = time.time(); D = list(problems()); R = {}; go = lambda F, k: threes.train([(f, 0) for f in F], "none", M, 1000 * seed + k, STEPS)
    if seed == 1:
        for i, n, EX, Y, L in D: R[n] = {a: play(q, EX, Y)[0].tolist() for a, q in [("pairs", pairs), ("alone", alone), ("knows", knower(L))]}
    else: R = {n: {} for _, n, *_ in D}
    nets = {"all": go(sum(STOCK, []), 0)}; print(f"seed {seed}: all, {time.time() - t0:.0f} s")
    for i in range(3): nets["same", i] = go(STOCK[i], 1 + i); nets["other", i] = go(sum([STOCK[j] for j in range(3) if j != i], []), 4 + i); print(f"  {SORTS[i]}, {time.time() - t0:.0f} s")
    for i, n, EX, Y, L in D:
        for a, N in (("same", nets["same", i]), ("all", nets["all"]), ("other", nets["other", i])): R[n][a] = play(threes.ask_on(N), EX, Y)[0].tolist()
    json.dump(R, open(OUT / f"test_{seed}.json", "w")); print(f"done, {time.time() - t0:.0f} s")


def read():
    A, B = (json.load(open(OUT / f"test_{s}.json")) for s in (1, 2)); names = [(i, f.__name__) for i, s in enumerate(SORTS) for f in NEW[s]]; T = {}
    print("price of a state      same sort | all, untold | other sorts | pairs | alone | knows | room?  share found")
    for i, n in names:
        v = {a: np.mean([np.mean(A[n][a]), np.mean(B[n][a])]) for a in ("same", "all", "other")} | {a: np.mean(A[n][a]) for a in ("pairs", "alone", "knows")}; T[n] = v
        v["room"] = v["same"] <= .85 * v["other"] and v["same"] <= .85 * min(v["pairs"], v["alone"], 20); v["got"] = (v["other"] - v["all"]) / (v["other"] - v["same"])
        print(f"{SORTS[i]:10}{n:8} " + " | ".join(f"{v[a]:6.2f}" for a in ("same", "all", "other", "pairs", "alone", "knows")) + f" | {'yes' if v['room'] else 'no '}  {v['got']:.2f}")
    k = sum(v["room"] for v in T.values()); m = {a: np.mean([v[a] for v in T.values()]) for a in ("same", "all", "other", "pairs", "alone", "knows")}; print("mean " + " ".join(f"{a} {x:.2f}" for a, x in m.items()))
    share = (m["other"] - m["all"]) / (m["other"] - m["same"]); r = np.random.default_rng(0); W = np.array([[v["same"], v["all"], v["other"]] for v in T.values()]); b = np.concatenate([4 * j + r.integers(4, size=(20000, 4)) for j in range(3)], 1); q = W[b].mean(1); s = (q[:, 2] - q[:, 1]) / (q[:, 2] - q[:, 0])
    near = sum(v["all"] <= 1.05 * v["same"] for v in T.values())
    print(f"R room: {k} of 12, needed 8: {'holds' if k >= 8 else 'FAILS, line rests'}\nF found: share {share:.2f} (needed .75; fields redrawn within sorts 95% {np.quantile(s, .025):.2f} to {np.quantile(s, .975):.2f}); untold within 5% of told in {near} of 12 (needed 8): {'holds' if share >= .75 and near >= 8 else 'fails'}{'' if k >= 8 else ' (does not count, no room)'}")
    for z, S in ((1, A), (2, B)): print(f"seed {z}: " + " ".join(f"{a} {np.mean([np.mean(S[n][a]) for _, n in names]):.2f}" for a in ("same", "all", "other")))


if __name__ == "__main__": read() if sys.argv[1] == "read" else run(int(sys.argv[1]))
