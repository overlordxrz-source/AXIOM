"""ask.py OUT.jsonl FIRST N KIND... [--states DIR]    /usr/bin/python3 (mlx, local 3B model). One run per question, nothing is written by the model: log chances of the ten digits (last layer in full precision: in the model's own half precision they jump by up to .3) and of the twenty likeliest words, and with --states the inner state at the last word after some steps.
(LOST1's pilot was made by the version of commit 958aa01a, which also asked after round one.)
FIRST 900000 and up: pilot. Counted questions start at 0 and leave out every text of the pilot"""
import json, os, sys, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, p) for p in ("../inner", "../solver", ".")]
import numpy as np, nb, room, tasks, gen, mlx.core as mx, mlx.nn as nn
BATCH = 16; KEEP = (8, 22, 29, 33, 36, 39, 41, 43, 44)
def main(out, first, n, kinds, sdir):
    room.rest(start=True); m, t, c = nb.load(); mx.set_cache_limit(10 ** 9); E = [t.encode(str(d), add_special_tokens=False) for d in range(10)]; assert all(e.tokens == ["\u2581", str(d)] for d, e in enumerate(E)); D = [e.ids[1] for e in E]; sg = E[0].ids[0]
    have = {(d["kind"], d["seed"]) for d in map(json.loads, open(out))} if os.path.exists(out) else set(); f = open(out, "a")
    for kind in kinds:
        S = []; Q = tasks.several(kind, first, n, () if first >= 900000 else [x["q"] for x in tasks.several(kind, 900000, 200)])
        def put():
            """answers and inner states go out together, so that a stop loses both or none"""
            if sdir: np.savez(f"{sdir}/{kind}_{L[0]['seed']}.npz", X=np.stack(S), seed=np.array([d["seed"] for d in L]))
            f.write("".join(json.dumps(d) + "\n" for d in L)); f.flush(); L.clear(); S.clear()
        L = []; todo = [d for d in Q if (kind, d["seed"]) not in have]
        for c in range(0, len(todo), 250):
            part = todo[c:c + 250]; I = [t.encode(gen.chat(d.pop("q"), False), add_special_tokens=False).ids for d in part]; res = {}; size = {}
            for i, x in enumerate(I): size.setdefault(len(x), []).append(i)
            for w in [v[i:i + BATCH] for v in size.values() for i in range(0, len(v), BATCH)]:      # questions of exactly equal length together: no filling, same numbers up to rounding
                room.rest(); h = m.model.embed_tokens(mx.array([I[i] for i in w])); mask = nn.MultiHeadAttention.create_additive_causal_mask(h.shape[1]).astype(h.dtype); st, i = [], 0
                for r in range(2):
                    for l in m.model.layers:
                        h = l(h, mask, None); i += 1
                        if i in KEEP: st.append(h[:, -1].astype(mx.float32))
                    h = m.model.norm(h)
                z = m.lm_head(m.model.norm(st[-1][:, None]))[:, 0]; assert z.dtype == mx.float32; z = z - mx.logsumexp(z, axis=1, keepdims=True); o = mx.argsort(-z, axis=1)[:, :20]; st = mx.stack(st, 1); mx.eval(z, o, st); z, o, st = np.array(z), np.array(o), np.array(st); assert np.isfinite(st).all() and np.abs(st).max() < 6e4, "state too large for half precision"
                for j, i in enumerate(w): res[i] = (dict(z2=[round(float(v), 4) for v in z[j, D]], top=[[t.id_to_token(int(x)), round(float(z[j, x]), 3)] for x in o[j]]), st[j].astype(np.float16))
            for i, d in enumerate(part): d.update(res[i][0]); L.append(d); S.append(res[i][1])
            put()
        print(time.strftime("%H:%M"), kind, "done", flush=True)
if __name__ == "__main__":
    a = sys.argv[1:]; sdir = a.pop(a.index("--states") + 1) if "--states" in a else None; a = [x for x in a if x != "--states"]; main(a[0], int(a[1]), int(a[2]), a[3:], sdir)
