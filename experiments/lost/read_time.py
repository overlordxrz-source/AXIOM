"""read_time.py FORCED.jsonl ATTEMPTS.jsonl [--controls]     python3
Along one attempt: an answer the model would have given at an earlier moment and then left (G, "abandoned"), against its last chances set right on other questions"""
import collections, json, re, sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np, read
def rows(forced, attempts):
    T = {(d["kind"], d["seed"]): d for d in map(json.loads, open(attempts))}; out = []
    for d in map(json.loads, open(forced)):
        if d["said"] is None: continue
        Z = np.array(d["Z"]); P = read.soft(Z); W = d["said"]; early = P[1:-1] if len(P) > 2 else P[:1]; pk = early.max(0).copy(); pk[W] = -1; G = int(pk.argmax()); th = T[d["kind"], d["seed"]]["texts"][d["copy"]].split("</think>")[0]
        seen = [int(x) for x in re.findall(r"(?<![\d.])\d(?![\d])", th)]; c = collections.Counter(x for x in seen if x != W); most = c.most_common(1)[0][0] if c else W; last = next((x for x in reversed(seen) if x != W), W)
        out.append(dict(kind=d["kind"], seed=d["seed"], g=f"{d['kind']}{d['seed']}", y=d["y"], said=W, s=list(d["s"]) + [most, last, W], z2=list(Z[-1]), z1=list(Z[-1]), G=G, peak=float(pk[G]), hold=float((early.argmax(1) == G).mean()), first=float(P[0, d["y"]]), path=P[:, d["y"]].tolist(), n=len(P)))
    return out
if __name__ == "__main__":
    R = rows(sys.argv[1], sys.argv[2]); K = list(dict.fromkeys(r["kind"] for r in R)); O = []
    for k in K + ["ALL TOGETHER"]:
        D = [r for r in R if k in (r["kind"], "ALL TOGETHER")]; y, W, G, pk = [np.array([r[x] for r in D]) for x in ("y", "said", "G", "peak")]; w = W != y; left = pk >= .5
        print(f"{k}: {len(D)} attempts, {len(set(r['g'] for r in D))} questions | right {1 - w.mean():.3f} | left an answer that had been its first choice {left.mean():.3f} | LOST (that answer was right, the written one wrong) {(left & (G == y)).mean():.3f} of all, {(left & (G == y))[w].mean() if w.any() else 0:.2f} of the wrong ones | right answer ever first choice before the end, among the wrong ones {np.mean([max(r['path'][1:-1] or [0]) >= .5 for r in D if r['y'] != r['said']]) if w.any() else 0:.2f}")
