"""force.py ATTEMPTS.jsonl OUT.jsonl    /usr/bin/python3 (mlx). For every finished attempt: at up to MOMENTS sentence ends of its thinking, and at its own end, the thinking is cut off there and the model must answer at once; kept: log chances of the ten digits, by the model's own last layer"""
import json, os, re, sys, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, p) for p in ("../inner", "../solver", ".")]
MOMENTS = 24
def main(src, out):
    import room, gen, think, mlx.core as mx, mlx.nn as nn; from mlx_lm.models.cache import KVCache
    room.rest(start=True); m, t = gen.load(); mx.set_cache_limit(10 ** 9); D = mx.array([t.encode(str(d), add_special_tokens=False).ids[1] for d in range(10)]); STOP = t.encode("\n</think>\n\n", add_special_tokens=False).ids; f = open(out, "a"); have = {(d["kind"], d["seed"], d["copy"]) for d in map(json.loads, open(out))}
    def run(x, mem):
        h = m.model.embed_tokens(mx.array([x])); n = mem[0].offset; L = len(x); mask = nn.MultiHeadAttention.create_additive_causal_mask(L, n).astype(h.dtype) if L > 1 else None; i = 0
        for _ in range(2):
            for l in m.model.layers: h = l(h, mask, mem[i]); i += 1
            h = m.model.norm(h)
        return h
    for d in map(json.loads, open(src)):
        for c, x in enumerate(d["texts"]):
            if (d["kind"], d["seed"], c) in have or not d["ended"][c] or "</think>" not in x: continue
            room.rest(); pre = gen.chat(d["q"], True); th = x.split("</think>")[0].rstrip("\n"); E = t.encode(pre + th, add_special_tokens=False); P = len(t.encode(pre, add_special_tokens=False).ids)
            ends = [n + 1 for n, (s, e) in enumerate(E.offsets) if n >= P and e < len(pre + th) and re.search(r"[.!?:\n]\s*$", (pre + th)[s:e]) and not re.match(r"\S", (pre + th)[e:e + 1] or " ")]; ends = [P] + ends      # P: before any thinking
            if len(ends) > MOMENTS: ends = [ends[round(j * (len(ends) - 1) / (MOMENTS - 1))] for j in range(MOMENTS)]
            ends = sorted(set(ends + [len(E.ids)])); mem = [KVCache() for _ in range(2 * len(m.model.layers))]; mx.eval(run(E.ids, mem)); Z = []
            for n in reversed(ends):
                for k in mem: k.trim(k.offset - n)
                z = m.lm_head(run(STOP, mem)[:, -1:])[0, 0].astype(mx.float32); z = z - mx.logsumexp(z); Z.append([round(v, 3) for v in z[D].tolist()] + [int(mx.argmax(z).item())])
            f.write(json.dumps(dict(kind=d["kind"], seed=d["seed"], copy=c, y=d["y"], k=d["k"], s=d["s"], said=think.answer(x), start=P, at=ends, Z=[z[:10] for z in reversed(Z)], top=[t.decode([z[10]]) for z in reversed(Z)])) + "\n"); f.flush()
if __name__ == "__main__": main(*sys.argv[1:3])
