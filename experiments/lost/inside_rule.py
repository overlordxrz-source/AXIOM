"""inside_rule.py READ.npz [READ.npz ...] [--brief]     applies the rules of research/preregistrations/LOST2.md to what inside.py wrote"""
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np, read
from inside import STEPS, CAND, LAST
hit = lambda p, y: (p.argmax(1) == y) * 1.
def kind(z, k):
    v = {n.split("/")[1]: z[n] for n in z.files if n.startswith(k + "/")}; y, g, F, A, P, W = [v[x] for x in ("y", "g", "F", "A", "P", "W")]; I = np.arange(len(y)); pick = [CAND[int(np.argmin(v["inner"][f][CAND]))] for f in range(5)]; IN = P[[pick[f] for f in F], I]; G = IN.argmax(1); d = G != W; CG = v["c_in"].argmax(1); l = lambda p: read.nll(p, y); m = lambda x: read.mean(x, g)
    r = dict(n=len(y), asked=int(v["asked"]), pick=[STEPS[p] for p in pick], out=(W == y).mean(), A=hit(A, y).mean(), IN=hit(IN, y).mean(), LAST=hit(P[LAST], y).mean(), wrong=(W != y).mean(), lost=((G == y) & d).mean(), foretold=(A[I, G] * d).mean(), r2=v["r2"].mean(), c_steps=v["c_steps"].tolist(), c_raw=v["c_raw"].round(3).tolist(),
             loss=m(l(A) - l(IN)), right=m(hit(IN, y) - hit(A, y)), last=m(l(P[LAST]) - l(IN)), back=m(l(v["back"]) - l(v["real"])), E=m(d * ((G == y) - A[I, G])), lastA=m(l(A) - l(P[LAST])), halfA=m(l(A) - l(v["half"])), c_in=m(l(A) - l(v["c_in"])), c_right=m(hit(v["c_in"], y) - hit(A, y)), c_last=m(l(v["c_last"]) - l(v["c_in"])), c_early=m(l(v["c_early"]) - l(v["c_in"])), c_back=m(l(v["c_back"]) - l(v["c_in"])), c_E=m((CG != W) * ((CG == y) - A[I, CG])), c_lastA=m(l(A) - l(v["c_last"])))
    for j, s in enumerate(STEPS): r[f"s{s}"] = m(l(A) - l(P[j])); r[f"h{s}"] = m(hit(P[j], y) - hit(A, y))
    return r
W = dict(c_in="reader carried over from other kinds, inside: log loss gained over the output", c_right="  right answers gained over the output", c_early="  over step 8", c_last="  over the last state", c_back="  over its own scores guessed back from the last state", c_lastA="  last state over the output", c_E="  excess of answers right inside and wrong outside", loss="reader fitted on the same kind, inside: log loss gained over the output", right="  right answers gained over the output", last="  over the last state", back="  over its own scores guessed back from the last state", lastA="  last state over the output", halfA="  last state over the output, half the questions", E="  excess of answers right inside and wrong outside")
def verdict(R):
    Q = list(R.values()); q = {x: read.pool(Q, x) for x in Q[0] if isinstance(Q[0][x], tuple)}; lo, hi = (lambda x: q[x][0] - 1.96 * q[x][1]), (lambda x: q[x][0] + 1.96 * q[x][1]); own = lambda x: sum(r[x][0] - 1.96 * r[x][1] > 0 for r in Q) >= min(2, len(Q))
    use = lambda a, b: lo(a) > 0 and lo(b) > 0 and q[b][0] >= .01 and own(a)
    if use("c_in", "c_right") and lo("c_early") > 0: t = "REACHED INSIDE AND LOST" if lo("c_last") > 0 and lo("c_back") > 0 else "REACHED INSIDE, NOT SAID; not shown to be lost before the end"
    elif use("loss", "right"): t = "THE INSIDE HELPS, PERHAPS ONLY WITH INGREDIENTS; not shown that the answer was reached"
    elif max(hi(x) for x in ["c_right", "right"] + [f"h{s}" for s in STEPS]) < .02: t = "NOTHING USEFUL BEYOND THE OUTPUT FOUND, AT ANY STEP"
    else: t = "UNDECIDED"
    return q, t
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--brief"]; R = {}; [R.update({k: kind(z, k) for k in dict.fromkeys(n.split("/")[0] for n in z.files)}) for z in map(np.load, a)]
    if "--brief" not in sys.argv:
        for k, r in R.items(): print(f"{k}: {r['n']} of {r['asked']} wrote a digit | right: output {r['out']:.3f}, output set right {r['A']:.3f}, inside {r['IN']:.3f} (steps {r['pick']}), last state {r['LAST']:.3f} | right inside, wrong written {r['lost']:.4f} of all, {r['lost'] / max(r['wrong'], 1e-9):.2f} of the wrong ones; foretold {r['foretold']:.4f}\n   " + "\n   ".join(f"{w}: {read.rng(r[x])}" for x, w in W.items()) + f"\n   share of the inner reader's scores that can be guessed back from the last state {r['r2']:.2f} | carried reader: steps {r['c_steps']}, right by itself at steps {[STEPS[j] for j in (0, *CAND, LAST)]}: {r['c_raw']}\n   by step, log loss gained over the output " + str({s: round(r[f's{s}'][0], 4) for s in STEPS}) + ", right answers " + str({s: round(r[f'h{s}'][0], 4) for s in STEPS}))
    q, t = verdict(R)
    for x, w in W.items(): print("ALL KINDS, equal weight,", w + ":", read.rng(q[x]))
    print("READING:", t)
