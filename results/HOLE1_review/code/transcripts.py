"""compare raw.json / raw_void.json / code2.json with the transcripts, own reader"""
import json, glob, os, re, collections
B = os.path.expanduser("~/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/")
R = "/Users/overlord/Projects/AXIOM/results/HOLE1/"
J = lambda n: json.load(open(R + n + ".json"))
flat = lambda t: " ".join(t.split())
def readall(ws):
    out = []
    for w in ws:
        for f in sorted(glob.glob(B + w + "/agent-*.jsonl")):
            U, tools, txt, so, hb, model, ts = [], [], [], [], [], set(), []
            for l in open(f):
                d = json.loads(l); m = d.get("message") or {}; c = m.get("content")
                if d.get("timestamp"): ts.append(d["timestamp"])
                if d.get("type") == "user":
                    if isinstance(c, str): U.append(c)
                    else: U += [x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text"]
                if d.get("type") == "assistant":
                    model.add(m.get("model"))
                    for x in c:
                        if x["type"] == "tool_use":
                            if x["name"] == "StructuredOutput": so.append(x["input"])
                            elif x["name"] == "SubagentHandback": hb.append(x["input"].get("message"))
                            else: tools.append(x["name"])
                        if x["type"] == "text" and x["text"].strip(): txt.append(x["text"])
            out.append(dict(wf=w, file=os.path.basename(f), user=flat(" ".join(U)), tools=tools, ans=(so or hb or txt or [None])[-1], nans=(len(so), len(hb), len(txt)), model=model, start=min(ts), end=max(ts)))
    return out
if __name__ == "__main__":
    N = "wf_c807c467-58e wf_b30cc360-8d1 wf_ce65623e-d19 wf_df80c8de-7a6 wf_1954989c-2d6 wf_6cc32573-be3".split()
    T = readall(N); P = J("calls"); raw = {x["id"]: x for x in J("raw")}; void = J("raw_void")
    print("transcripts", len(T), "models", collections.Counter(tuple(sorted(map(str, t["model"]))) for t in T), "start", min(t["start"] for t in T), "end", max(t["end"] for t in T))
    by = collections.defaultdict(list)
    for t in T:
        m = [p for p in P if flat(p["prompt"]) in t["user"]]; assert len(m) == 1, (t["file"], len(m)); by[m[0]["id"]].append(t); extra = t["user"].replace(flat(m[0]["prompt"]), ""); t["extra"] = extra
    print("calls with transcripts", len(by), "with more than one", [(k, [(x["wf"], x["tools"], x["ans"] is not None) for x in v]) for k, v in by.items() if len(v) > 1])
    print("tool uses", [(k, x["tools"]) for k, v in by.items() for x in v if x["tools"]])
    same = sum(any(x["ans"] == raw[k]["answer"] and not x["tools"] for x in v) for k, v in by.items()); print("raw answers equal to a tool-free transcript", same, "of", len(raw)); print("void", [(v["id"], v["tools"]) for v in void])
    ex = collections.Counter(t["extra"][:300] for t in T); print("text around the prompt, kinds", len(ex)); [print("  ", n, repr(e[:700])) for e, n in ex.most_common(5)]
    print("answer channel", collections.Counter(t["nans"] for t in T))
    # coder
    N2 = "wf_709426c1-b20 wf_7819f9cc-2ef wf_750a7c2e-bf3".split(); T2 = readall(N2); PC = J("code2_calls"); key = J("code2_key"); D = J("code2"); print("coder transcripts", len(T2), collections.Counter(tuple(sorted(map(str, t["model"]))) for t in T2), "calls", len(PC), "tools", [t["tools"] for t in T2 if t["tools"]])
    o = {}; leak = 0
    for t in T2:
        p = [p for p in PC if flat(p["prompt"]) in t["user"]]; assert len(p) == 1; p = p[0]
        for x in t["ans"]["rules"]: o[key["key"][p["id"]][x["description"]-1][x["rule"]-1]] = x
    print("rules coded in transcripts", len(o), "in code2", len(D), "status equal", sum(D[k]["status"] == o[k]["status"] for k in D), "arm names in coder prompts", sum(any(w in p["prompt"] for w in ("inner_", "again_", "lot_", "observed result", "NUMBER")) for p in PC))
