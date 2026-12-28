"""Reviewer's own recomputation of LOST2 numbers from scratch/lost2/read/real_*.npz (and controls). Written independently of inside_rule.py.
usage: python3 -I recompute.py MODE   (MODE real | null | lost | said)"""
import sys
import numpy as np

MODE = sys.argv[1] if len(sys.argv) > 1 else "real"
ROOT = "/Users/overlord/Projects/AXIOM/scratch/lost2/read"
STEPS = [8, 22, 29, 33, 36, 39, 41, 43, 44]
CANDIDX = [1, 2, 3, 4, 5]          # steps 22..39
LASTIDX = 8
KINDS = ["ratio", "rest", "digit", "count"]


def right(p, y):
    return (np.argmax(p, axis=1) == y).astype(float)


def logl(p, y):
    return -np.log(np.take_along_axis(p, y[:, None], 1)[:, 0] + 1e-12)


def ms(v):
    """mean and plain standard error (each question is its own group: checked below)"""
    return v.mean(), v.std(ddof=1) / np.sqrt(len(v))


def fmt(m, s):
    return f"{m:+.4f} [{m - 1.96 * s:+.4f}, {m + 1.96 * s:+.4f}]"


rows = {}
for k in KINDS:
    z = np.load(f"{ROOT}/{MODE}_{k}.npz")
    g = lambda n: z[f"{k}/{n}"]
    y, A, P, F, W, inner, grp = g("y"), g("A"), g("P"), g("F"), g("W"), g("inner"), g("g")
    assert len(np.unique(grp)) == len(grp), "a group holds more than one question"
    # my own step pick: per fold, the candidate step with the least fitting loss
    pick = np.array([CANDIDX[int(np.argmin(inner[f, CANDIDX]))] for f in range(5)])
    IN = P[pick[F], np.arange(len(y))]
    d = dict(n=len(y), out=(W == y).mean(), A=right(A, y).mean(), IN=right(IN, y).mean(), LAST=right(P[LASTIDX], y).mean(),
             c_in_acc=right(g("c_in"), y).mean(), pick=[STEPS[p] for p in pick])
    d["c_right"] = ms(right(g("c_in"), y) - right(A, y))
    d["c_loss"] = ms(logl(A, y) - logl(g("c_in"), y))
    d["c_last"] = ms(logl(g("c_last"), y) - logl(g("c_in"), y))
    d["c_last_right"] = ms(right(g("c_in"), y) - right(g("c_last"), y))
    d["c_back"] = ms(logl(g("c_back"), y) - logl(g("c_in"), y))
    d["c_early"] = ms(logl(g("c_early"), y) - logl(g("c_in"), y))
    d["s_right"] = ms(right(IN, y) - right(A, y))
    d["s_loss"] = ms(logl(A, y) - logl(IN, y))
    d["s_last_right"] = ms(right(P[LASTIDX], y) - right(A, y))
    d["s_last_loss"] = ms(logl(A, y) - logl(P[LASTIDX], y))
    d["in_vs_last_loss"] = ms(logl(P[LASTIDX], y) - logl(IN, y))
    d["in_vs_last_right"] = ms(right(IN, y) - right(P[LASTIDX], y))
    d["in_vs_8_loss"] = ms(logl(P[0], y) - logl(IN, y))
    d["in_vs_8_right"] = ms(right(IN, y) - right(P[0], y))
    d["half_right"] = ms(right(g("half"), y) - right(A, y))
    d["half_loss"] = ms(logl(A, y) - logl(g("half"), y))
    d["s_back"] = ms(logl(g("back"), y) - logl(g("real"), y))
    d["A_vs_back_loss"] = ms(logl(A, y) - logl(g("back"), y))
    # best single step against the last state, every step
    d["steps_vs_last_loss"] = {STEPS[j]: ms(logl(P[LASTIDX], y) - logl(P[j], y)) for j in range(8)}
    d["steps_vs_last_right"] = {STEPS[j]: ms(right(P[j], y) - right(P[LASTIDX], y)) for j in range(8)}
    d["steps_right"] = {STEPS[j]: right(P[j], y).mean() for j in range(9)}
    rows[k] = d

print(f"MODE {MODE}")
print("kind | n | written | output set right A | same-kind inner (picked) | same-kind last | carried inner alone+A | picks")
for k, d in rows.items():
    print(f"{k} | {d['n']} | {d['out']:.3f} | {d['A']:.3f} | {d['IN']:.3f} | {d['LAST']:.3f} | {d['c_in_acc']:.3f} | {d['pick']}")
keys = ["c_loss", "c_right", "c_early", "c_last", "c_last_right", "c_back", "s_loss", "s_right", "s_last_loss", "s_last_right",
        "in_vs_last_loss", "in_vs_last_right", "in_vs_8_loss", "in_vs_8_right", "half_loss", "half_right", "s_back", "A_vs_back_loss"]
for x in keys:
    per = " ".join(f"{k}:{fmt(*rows[k][x])}" for k in KINDS)
    m = np.mean([rows[k][x][0] for k in KINDS]); s = np.sqrt(sum(rows[k][x][1] ** 2 for k in KINDS)) / 4
    print(f"{x:18s} POOLED {fmt(m, s)} | {per}")
print("per step (same-kind), step minus last, log loss | right answers:")
for k in KINDS:
    print(" ", k, " ".join(f"{s}:{rows[k]['steps_vs_last_loss'][s][0]:+.4f}({rows[k]['steps_vs_last_loss'][s][1]:.4f})" for s in STEPS[:8]))
    print(" ", k, " ".join(f"{s}:{rows[k]['steps_vs_last_right'][s][0]:+.4f}({rows[k]['steps_vs_last_right'][s][1]:.4f})" for s in STEPS[:8]))
# share of the distance from written to best reader that the output set right closes
for k, d in rows.items():
    gap = d["LAST"] - d["out"]
    print(f"{k}: A closes {(d['A'] - d['out']) / gap if gap else float('nan'):.2f} of written->same-kind-last")
w = np.mean([d["out"] for d in rows.values()]); a = np.mean([d["A"] for d in rows.values()]); l = np.mean([d["LAST"] for d in rows.values()])
print(f"pooled: written {w:.3f}, A {a:.3f}, same-kind last {l:.3f}, A closes {(a - w) / (l - w):.2f}")
