"""score.py KEY.json OUTPUT_OF_WORKFLOW TRANSCRIPT_DIR [SAVE.json]: right = the presses lead to the goal within the limit. Tokens and commands from the transcripts."""
import collections, glob, json, re, statistics as st, sys
K = {x["id"]: x for x in json.load(open(sys.argv[1]))}; o = json.load(open(sys.argv[2])); o = o["result"] if isinstance(o, dict) and "result" in o else o; o = json.loads(o) if isinstance(o, str) else o; X = {}
for f in glob.glob(sys.argv[3] + "/agent-*.jsonl"):
    t = {}; cmds = []; i = None; relay = ""
    for l in open(f):
        d = json.loads(l); m = d.get("message") or {}; c = m.get("content")
        if d.get("type") == "user" and isinstance(c, str):
            if "user request" in c[:70]: relay = re.sub(r"\s+", " ", c.split("this request wins:")[-1])[:60]
            i = i or (re.search(r"/([A-Z]{6})\.txt", c) or [None, None])[1]
        if m.get("usage") and m.get("id"): t[m["id"]] = m["usage"].get("output_tokens", 0)
        for b in c if isinstance(c, list) else []:
            if b.get("type") in ("tool_use", "server_tool_use"): cmds.append(b["name"] + ":" + str(b["input"].get("command", ""))[:90])
    X[i] = dict(tokens=sum(t.values()), other=[c for c in cmds if not c.startswith("StructuredOutput") and not re.fullmatch(r"Bash:cat \S*%s\.txt" % i, c)], relay=relay)
def right(k, s):
    p, a, b = k["p"], *k["start"]; s = re.sub(r"[^A-D]", "", s.upper()); d = pow(k["m"] - k["k"], -1, p)
    for c in s:
        x, y = (a + k["k"]*b) % p, (a + k["m"]*b) % p
        if k["part"][c] == "x": x = k["T"][c][x]
        else: y = k["T"][c][y]
        b = (y - x)*d % p; a = (x - k["k"]*b) % p
    return bool(s) and len(s) <= k["limit"] and [a, b] == list(k["goal"]), len(s)
R = []
for q in o:
    k, a, x = K[q["id"]], q["r"], X.get(q["id"], {}); ok, n = right(k, a["presses"]) if a else (False, 0); R.append(dict(id=q["id"], world=k["world"], arm=k["arm"], right=ok, given=bool(n), presses=a and a["presses"], how=a and a["how"], **x))
for y in sorted(R, key=lambda y: (y["arm"], y["world"])): print(y["arm"], y["world"], "right" if y["right"] else "WRONG" if y["given"] else "none", y["presses"], y["tokens"], "VOID? " + str(y["other"]) if y["other"] else "", ("relay: " + y["relay"]) if y["relay"] else "", "|", (y["how"] or "")[:230].replace("\n", " "))
for a in sorted({y["arm"] for y in R}):
    z = [y for y in R if y["arm"] == a]; print(f"== {a}: right {sum(y['right'] for y in z)} of {len(z)}, wrong {sum(y['given'] and not y['right'] for y in z)}, none {sum(not y['given'] for y in z)}; written tokens median {st.median(y['tokens'] for y in z):.0f}, all {sum(y['tokens'] for y in z)}")
if len(sys.argv) > 4: json.dump(R, open(sys.argv[4], "w"), ensure_ascii=False)
