"""ask.py OUT.jsonl FIRST N KIND... [--states DIR]    /usr/bin/python3 (mlx, local 3B model). One run per question, nothing is written by the model: log chances of the ten digits after round one and after round two, each by the model's own last layer.
FIRST 900000 and up: pilot. Counted questions start at 0 and leave out every text of the pilot"""
import json, os, sys, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, p) for p in ("../inner", "../solver", ".")]
import numpy as np, nb, room, tasks, gen, mlx.core as mx, mlx.nn as nn
KEEP = (22, 33, 44)
def main(out, first, n, kinds, sdir):
    room.rest(start=True); m, t, c = nb.load(); mx.set_cache_limit(10 ** 9); E = [t.encode(str(d), add_special_tokens=False) for d in range(10)]; assert all(e.tokens == ["\u2581", str(d)] for d, e in enumerate(E)); D = mx.array([e.ids[1] for e in E]); sg = E[0].ids[0]
    have = {(d["kind"], d["seed"]) for d in map(json.loads, open(out))} if os.path.exists(out) else set(); f = open(out, "a")
    for kind in kinds:
        S, sd = [], []; Q = tasks.several(kind, first, n, () if first >= 900000 else [x["q"] for x in tasks.several(kind, 900000, 200)])
        for d in Q:
            if (kind, d["seed"]) in have: continue
            room.rest(); ids = t.encode(gen.chat(d["q"], False), add_special_tokens=False).ids; h = m.model.embed_tokens(mx.array([ids])); mask = nn.MultiHeadAttention.create_additive_causal_mask(len(ids)).astype(h.dtype); Z, top, st, i = [], [], [], 0
            for r in range(2):
                for l in m.model.layers:
                    h = l(h, mask, None); i += 1
                    if i in KEEP: st.append(h[0, -1].astype(mx.float16))
                h = m.model.norm(h); z = m.lm_head(h[:, -1:])[0, 0].astype(mx.float32); z = z - mx.logsumexp(z); Z.append([round(v, 4) for v in z[D].tolist()]); top.append(t.decode([int(mx.argmax(z).item())]))
            d.update(z1=Z[0], z2=Z[1], top1=top[0], top2=top[1]); f.write(json.dumps({k: v for k, v in d.items() if k != "q"}) + "\n"); f.flush()
            if sdir: S.append(np.stack([np.array(x) for x in st])); sd.append(d["seed"])
            if sdir and (len(S) == 500 or (d is Q[-1] and S)): np.savez(f"{sdir}/{kind}_{sd[0]}.npz", X=np.stack(S), seed=np.array(sd)); S, sd = [], []
        print(time.strftime("%H:%M"), kind, "done", flush=True)
if __name__ == "__main__":
    a = sys.argv[1:]; sdir = a.pop(a.index("--states") + 1) if "--states" in a else None; a = [x for x in a if x != "--states"]; main(a[0], int(a[1]), int(a[2]), a[3:], sdir)
