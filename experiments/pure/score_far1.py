"""score_far1.py KEY.json TRANSCRIPT_DIRS(comma) OUT_PREFIX [BLIND_READING.json]
Reads every try from the transcripts. right: the presses lead to the goal within the limit. named: a hidden mixture stands in the solver's statement or account, by pattern.
Writes OUT_PREFIX.blind.txt (statement and account, shuffled, no arm) for reading by hand; BLIND_READING.json {id: true/false} then decides: is a mixture *asserted* for a button that really keeps it?"""
import collections, glob, json, random, re, statistics as st, sys
from math import comb
sys.path.insert(0, __file__.rsplit("/", 1)[0]); from named import mixtures
K = {x["id"]: x for x in json.load(open(sys.argv[1]))}; R = {}
def right(k, s):
    p, a, b = k["p"], *k["start"]; s = re.sub(r"[^A-D]", "", s.upper()); d = pow(k["m"] - k["k"], -1, p)
    for c in s:
        x, y = (a + k["k"]*b) % p, (a + k["m"]*b) % p
        if k["part"][c] == "x": x = k["T"][c][x]
        else: y = k["T"][c][y]
        b = (y - x)*d % p; a = (x - k["k"]*b) % p
    return bool(s) and len(s) <= k["limit"] and [a, b] == list(k["goal"])
for f in sorted(g for d in sys.argv[2].split(",") for g in glob.glob(d + "/agent-*.jsonl")):
    t = {}; other = []; i = None; relay = False; hand = None
    for l in open(f):
        d = json.loads(l); m = d.get("message") or {}; c = m.get("content")
        if d.get("type") == "user" and isinstance(c, str): relay |= "user request]" in c[:70]; i = i or (re.search(r"/([A-Z]{6})\.txt", c) or [None, None])[1]
        if m.get("usage") and m.get("id"): t[m["id"]] = m["usage"].get("output_tokens", 0)
        for b in c if isinstance(c, list) and d.get("type") == "assistant" else []:
            if b.get("type") in ("tool_use", "server_tool_use"):
                if b["name"] == "StructuredOutput": hand = b["input"]
                elif not (b["name"] == "Bash" and re.fullmatch(r"cat \S*%s\.txt" % i, b["input"].get("command", ""))): other.append(b["name"] + ":" + str(b["input"])[:80])
    if i not in K: continue
    k = K[i]; h = hand or {}; text = h.get("statement", "") + " || " + h.get("how", ""); M = mixtures(text, k["p"]); x = dict(id=i, world=k["world"], writer=k.get("writer", 0), arm=k["arm"], right=right(k, h.get("presses", "")), given=bool(re.sub(r"[^A-D]", "", h.get("presses", "").upper())), named=bool(M & {k["k"], k["m"]}), both={k["k"], k["m"]} <= M, tokens=sum(t.values()), void=other or hand is None, relay=relay, text=text)
    if i not in R or R[i]["void"]: R[i] = x
R = list(R.values()); random.Random(5).shuffle(R)
with open(sys.argv[3] + ".blind.txt", "w") as o:
    for x in R: k = K[x["id"]]; keep = {c: k["m"] if k["part"][c] == "x" else k["k"] for c in "ABCD"}; print(f"{x['id']}  truly kept, as a + n b: {keep}  pattern: {x['named']}\n   {x['text']}\n", file=o)
if len(sys.argv) > 4:
    H = json.load(open(sys.argv[4]))
    for x in R: x["pattern"] = x["named"]; x["named"] = H[x["id"]]
def p2(a, b): n = a + b; return min(1, 2*sum(comb(n, i) for i in range(min(a, b) + 1))/2**n)
if len(sys.argv) > 4 or "--show" in sys.argv[3]:
    A = collections.defaultdict(dict)
    for x in R: A[x["arm"]][x["world"]] = x
    for a, d in sorted(A.items()):
        w = collections.Counter(x["writer"] for x in d.values() if x["named"]); print(f"{a:11} named {sum(x['named'] for x in d.values()):2} (both {sum(x['both'] for x in d.values())}), right {sum(x['right'] for x in d.values()):2} of {len(d)}; wrong hand-ins {sum(x['given'] and not x['right'] for x in d.values())}; void {sum(bool(x['void']) for x in d.values())}; relay {sum(x['relay'] for x in d.values())}; written tokens median {st.median(x['tokens'] for x in d.values()):.0f}, all {sum(x['tokens'] for x in d.values())}; named by writer {dict(sorted(w.items()))}; worlds " + " ".join(f"{v}:{'R' if d[v]['right'] else 'n' if d[v]['named'] else '-'}" for v in sorted(d)))
    for a, b in (("laboratory", "other"), ("student", "other"), ("general", "other"), ("laboratory", "general"), ("laboratory", "student"), ("student", "general"), ("own", "laboratory"), ("own", "student")):
        if a in A and b in A:
            for w in ("named", "right"): u = sum(A[a][v][w] and not A[b][v][w] for v in A[a] if v in A[b]); z = sum(A[b][v][w] and not A[a][v][w] for v in A[a] if v in A[b]); print(f"{w:5} {a} against {b}: {u} to {z}, p = {p2(u, z):.3f}")
json.dump(R, open(sys.argv[3] + ".json", "w"), ensure_ascii=False, indent=0); print(len(R), "tries read;", "void:", [x["id"] for x in R if x["void"]])
