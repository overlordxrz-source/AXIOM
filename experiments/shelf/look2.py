"""SHELF2, looked at afterwards: what is READ counted too.  python3 look2.py WFDIR...   (input tokens of each call from its transcript, less the smallest overhead common to all calls)"""
import json, glob, sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..", "..", "results", "SHELF2") + "/"
P = {p["id"]: p for p in json.load(open(R + "calls_loop.json"))["calls"]}; flat = lambda t: " ".join(t.split()); inn, out = {}, {}
for d in sys.argv[1:]:
    for f in glob.glob(d + "/agent-*.jsonl"):
        L = [json.loads(l) for l in open(f)]; u = flat(" ".join(c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict)) for c in (d["message"].get("content") or "" for d in L if d.get("type") == "user"))); w = [i for i, p in P.items() if flat(p["prompt"]) in u]; assert len(w) == 1
        g = [d["message"]["usage"] for d in L if d.get("type") == "assistant"]; inn[w[0]] = max(x["input_tokens"] + x.get("cache_read_input_tokens", 0) + x.get("cache_creation_input_tokens", 0) for x in g); out[w[0]] = max(x["output_tokens"] for x in g)
al = [i for i in inn if P[i]["arm"] == "alone"]; per = np.mean([inn[i] - 0 for i in al]); words = lambda i: len(P[i]["prompt"].split()); k = np.polyfit([words(i) for i in inn], [inn[i] for i in inn], 1); print(f"{len(inn)} calls; tokens read = {k[0]:.2f} x words + {k[1]:.0f} (the frame around every call, equal for all, left out below)")
base = None
for a in ("alone", "five", "words", "without", "everything"):
    I = [i for i in inn if P[i]["arm"] == a]; r = np.mean([inn[i] - k[1] for i in I])/12; w = np.mean([out[i] for i in I])/12; s = [r + w, r/5 + w]; base = base or s
    print(f"{a:10s} read {r:6.0f} written {w:6.0f} a question | all tokens alike {s[0]:6.0f} ({s[0]/base[0]:.2f} of alone) | a read token at a fifth of a written one {s[1]:6.0f} ({s[1]/base[1]:.2f})")
