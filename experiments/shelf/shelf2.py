"""SHELF2: does a link save work at the same quality?  Rules: research/preregistrations/SHELF2.md.  Stories, notes, parser: shelf1.py (unchanged)
python3 shelf2.py calls low|loop EFFORT STATES | scripts loop | take STEP TASKOUTPUT WFDIR | read low|loop | fake"""
import json, os, random, sys, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import shelf1 as A; import numpy as np
R2 = os.path.join(H, "..", "..", "results", "SHELF2") + "/"; b = lambda X, i: (X[i]["kind"], X[i]["build"])
def groups(X, Q, lists, r, tries=200000):
    """four groups of twelve, one question of each kind; clean for ALL short lists at once, so that every arm gets the same groups"""
    K = {}
    for q in Q: K.setdefault(X[q]["kind"], []).append(q)
    for _ in range(tries):
        G = [[] for _ in range(4)]
        for k in K:
            for g, q in zip(r.sample(G, len(K[k])), K[k]): g.append(q)
        if all(A.clean(X, [(q, f(q)) for q in g]) for g in G for f in lists): return G
    raise SystemExit("no clean groups")
def plan(step, X, M):
    Q = A.questions(X); r = random.Random("shelf2 " + step); P = []
    def add(arm, d, j, L): t, show = A.prompt(X, L, arm, r); P.append(dict(id=f"{arm}_{d}_{j}", arm=arm, draw=d, group=j, qs=[q for q, _ in L], show=show, prompt=t))
    if step == "low":       # the very questions of SHELF1's step 2
        first = [Q[random.Random("first " + k).choice([q for q in Q if q[0] == k])] for k in A.W.W]
        for d in range(4): add("alone", d, 0, [(q, []) for q in r.sample(first, len(first))])
        return P
    rr = random.Random(5); o = {q: A.order(X, M["step 29"], q, rr) for q in Q.values()}; w = {q: A.order(X, M["words"], q, rr) for q in Q.values()}
    F = {"five": lambda q: o[q][:5], "without": lambda q: [j for j in o[q] if b(X, j) != b(X, q)][:5], "words": lambda q: w[q][:5], "alone": lambda q: []}
    for d in range(2):
        for j, g in enumerate(groups(X, list(Q.values()), [F["five"], F["without"], F["words"]], r)):
            s = r.sample(g, len(g))
            for a, f in F.items(): add(a, d, j, [(q, f(q)) for q in s])
            c = [i for i in range(len(X)) if i not in s]; t, show = A.prompt(X, [(q, c) for q in s], "everything", r); P.append(dict(id=f"everything_{d}_{j}", arm="everything", draw=d, group=j, qs=s, show=[show[0]]*len(s), prompt=t))
    return P
def calls(step, effort, st):
    X, M = A.sims(st) if step == "loop" else (A.shelf(), None); P = plan(step, X, M); json.dump(dict(effort=effort, calls=P), open(R2 + f"calls_{step}.json", "w"), ensure_ascii=False); print(len(P), "calls, effort", effort, {a: round(np.mean([len(p["prompt"].split())/len(p["qs"]) for p in P if p["arm"] == a])) for a in dict.fromkeys(p["arm"] for p in P)}, "words to read per question")
    scripts(step)
def scripts(step):
    """workflow scripts from the written calls; one script may hold 512 KB at most, so the loop is split by draw (the calls stay as they are)"""
    J = json.load(open(R2 + f"calls_{step}.json")); P, effort = J["calls"], J["effort"]; main = ("five", "without", "alone")
    parts = {"": P} if step == "low" else {**{f"a{d}": [p for p in P if p["arm"] in main and p["draw"] == d] for d in (0, 1)}, "w": [p for p in P if p["arm"] == "words"], **{f"e{d}{h}": [p for p in P if p["arm"] == "everything" and p["draw"] == d and p["group"]//2 == h] for d in (0, 1) for h in (0, 1)}}
    for part, Q in parts.items():
        t = """export const meta = {
  name: 'shelf2-ask-""" + step + part + """',
  description: 'A small model answers short lists of questions without tools',
  phases: [{ title: 'Ask' }],
}
const P = """ + json.dumps([dict(id=p["id"], prompt=p["prompt"]) for p in Q], ensure_ascii=False) + """
const out = []; let next = 0
await parallel(Array.from({ length: 4 }, () => async () => { while (next < P.length) { const p = P[next++]; let t = null; try { t = await agent(p.prompt, { label: p.id, phase: 'Ask', model: 'haiku', effort: '""" + effort + """' }) } catch (e) { t = null } out.push({ id: p.id, text: t }) } }))
return out
"""
        assert len(t.encode()) < 524288, (part, len(t.encode())); open(R2 + f"ask_{step}{part}.js", "w").write(t); print(f"ask_{step}{part}.js", len(Q), "calls", len(t.encode())//1024, "KB")
def take(step, taskout, wf):
    """answers and written tokens (hidden thinking included) of every call; calls are matched by their whole prompt"""
    z = json.load(open(taskout)); z = z["result"] if isinstance(z, dict) else z; P = {p["id"]: p for p in json.load(open(R2 + f"calls_{step}.json"))["calls"]}; f = R2 + f"raw_{step}.json"; old = {x["id"]: x for x in json.load(open(f))} if os.path.exists(f) else {}; cost = {}
    for t in glob.glob(wf + "/agent-*.jsonl"):
        L = [json.loads(l) for l in open(t)]; flat = lambda t: " ".join(t.split()); u = flat(" ".join(c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict)) for c in (d["message"].get("content") or "" for d in L if d.get("type") == "user"))); m = {}; tools = []
        for d in L:
            if d.get("type") == "assistant": g = d["message"]; m[g["id"]] = max(m.get(g["id"], 0), g["usage"]["output_tokens"]); tools += [c["name"] for c in g["content"] if c["type"] == "tool_use"]
        who = [i for i, p in P.items() if flat(p["prompt"]) in u]; assert len(who) == 1, (t, who); cost[who[0]] = (sum(m.values()), [q for q in tools if q not in ("SubagentHandback", "StructuredOutput")])
    for x in z: old[x["id"]] = dict(x, tokens=cost[x["id"]][0], tools=cost[x["id"]][1])
    json.dump(list(old.values()), open(f, "w"), ensure_ascii=False, indent=0); print(len(old), "of", len(P), "calls taken; empty", sum(not x["text"] for x in old.values()), "; other tools used:", {x["id"]: x["tools"] for x in old.values() if x["tools"]})
CI = lambda d: (d.mean(), d.mean() - 1.96*d.std(ddof=1)/len(d)**.5, d.mean() + 1.96*d.std(ddof=1)/len(d)**.5)
def price(T, raw, P, say=print):
    """call by call: written tokens of an arm divided by those of ALONE for the same questions"""
    c = {x["id"]: x["tokens"] for x in raw}; D = {(p["arm"], p["draw"], p["group"]): c[p["id"]] for p in P if p["id"] in c}; k = sorted({x[1:] for x in D if x[0] == "alone"}); B = sorted({(t["kind"], t["build"]) for t in T}); out = {}
    share = lambda a, g: np.array([np.mean([g(t) for t in T if t["arm"] == a and (t["kind"], t["build"]) == q]) for q in B])
    for a in dict.fromkeys(p["arm"] for p in P):
        if not all((a,) + x in D for x in k): continue
        l = np.array([np.log(D[(a,) + x]/D[("alone",) + x]) for x in k]); m, lo, hi = CI(l) if a != "alone" else (0, 0, 0); r = share(a, lambda t: t["right"]); d = CI(r - share("alone", lambda t: t["right"])) if a != "alone" else (0, 0, 0); out[a] = (np.exp([m, lo, hi]), r.mean(), d)
        say(f"{a:10s} written tokens a question {np.mean([D[(a,) + x] for x in k])/12:7.0f} | against alone {np.exp(m):.2f} [{np.exp(lo):.2f}, {np.exp(hi):.2f}] | right {r.mean():.2f}, against alone {d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}] | tokens per right answer {np.mean([D[(a,) + x] for x in k])/12/max(r.mean(), 1e-9):.0f}")
    f, w = out["five"], out["without"]; l = np.exp(CI(np.array([np.log(D[("five",) + x]/D[("without",) + x]) for x in k]))); chain = share("five", lambda t: t["right"] and t["named_true"] and t["kin"] > 0).mean(); e = CI(share("five", lambda t: t["right"]) - share("without", lambda t: t["right"])); say(f"five right more often than without {e[0]:+.2f} [{e[1]:+.2f}, {e[2]:+.2f}] | written tokens, five against without {l[0]:.2f} [{l[1]:.2f}, {l[2]:.2f}] | whole chain in five {chain:.2f} | a card taken in without {share('without', lambda t: t['taken']).mean():.2f}")
    g = dict(saves=f[0][0] <= .5 and f[0][2] < .75, good=f[2][0] >= -.05 and f[2][1] > -.15, by_the_link=chain >= .4 and ((l[0] <= .67 and l[2] < 1) or (e[0] >= .15 and e[1] > 0)), unmisled=w[2][0] >= -.10, cheap=w[0][0] <= 1.25); g = {a: bool(x) for a, x in g.items()}
    v = "MET" if all(g.values()) else "SAVES WORK, BUT DEAR OR MISLEADING WHEN NOTHING FITS" if g["saves"] and g["good"] and g["by_the_link"] else "NOT MET"; say(f"limits {g} -> {v}"); return v
def rows(step):
    X = A.shelf(); J = json.load(open(R2 + f"calls_{step}.json")); raw = json.load(open(R2 + f"raw_{step}.json")); raw = [dict(x, text=x["text"].split("message: \"", 1)[-1].replace("\\n", "\n")) if (x["text"] or "").startswith("SubagentHandback(") else x for x in raw]; have = {x["id"] for x in raw if not x["tools"]}; P = [p for p in J["calls"] if p["id"] in have]; return X, P, raw, A.rows(X, P, raw), J["effort"]
def read(step):
    X, P, raw, T, effort = rows(step)
    if step == "low":
        c = {}; [c.setdefault((t["kind"], t["build"]), []).append(t) for t in T]; few = sum(sum(t["right"] for t in v) <= 1 for v in c.values())
        for k, v in sorted(c.items()): print(f"{k[0]:7s} {k[1]} right {sum(t['right'] for t in v)} of {len(v)} | true {X[v[0]['q']]['true']:.4g} | given", [t["value"] for t in v])
        print("written tokens a question", round(np.mean([x["tokens"] for x in raw])/12), "| right in all", sum(t["right"] for t in T), "of", len(T), "| at most 1 of 4 right:", few, "of", len(c), "->", "QUALITY, low effort" if few >= 9 else "PRICE, medium effort"); return
    print("effort", effort); print("--- quality (decides at low effort)"); A.verdict(T); print("--- price (decides at medium effort)"); price(T, raw, P)
def fake():
    g = np.random.default_rng(0); r = random.Random(1); c = A.C(); X = [dict(x, story=f"Story {x['id']}.", question="How much?", answer_unit="u", true=c[x["kind"], x["build"]]*x["S"], kept=True) for x in json.load(open(A.R + "assigned.json"))]; K = list(A.W.W); z = g.normal(size=(12, 40)); y = {(k, v): g.normal(size=40) for k in K for v in range(4)}; m = np.array([2*z[K.index(x["kind"])] + 1.2*y[b(X, i)] + g.normal(size=40) for i, x in enumerate(X)]); m /= np.linalg.norm(m, axis=1, keepdims=True); P = plan("loop", X, {"step 29": m @ m.T, "words": m @ m.T}); print(len(P), "calls; same questions in every arm:", all(p["qs"] == q["qs"] for p in P for q in P if (p["draw"], p["group"]) == (q["draw"], q["group"])), "| clean:", all(A.clean(X, list(zip(p["qs"], p["show"]))) if p["arm"] != "everything" else not set(p["qs"]) & set(p["show"][0]) for p in P))
    def solver(uses, checks, foot, cost):      # uses the true card; takes a near one if it does not check; else works it out: right in FOOT of the cases
        raw = []
        for p in P:
            t, n = [], 0
            for i, (q, s) in enumerate(zip(p["qs"], p["show"]), 1):
                true = [j for j in s if b(X, j) == b(X, q)]; kin = [j for j in s if X[j]["kind"] == X[q]["kind"]]; j = (true or ([] if checks else kin) or [None])[0] if uses == 1 else None
                if j is not None: v, k = X[j]["true"]/X[j]["S"]*X[q]["S"], s.index(j) + 1; n += 300
                elif uses == "lazy" and s: v, k = X[q]["true"] if r.random() < foot else X[q]["S"]*r.uniform(.01, 5), "NONE"; n += 300
                else: v, k = X[q]["true"] if r.random() < foot else X[q]["S"]*r.uniform(.01, 5), "NONE"; n += cost*r.uniform(.7, 1.4) + (200 if s else 0)
                t.append(f"Q{i}\nWORKING: so\nCARD: {k}\nANSWER: {v:.5g}")
            raw.append(dict(id=p["id"], text="\n\n".join(t), tokens=n, tools=[]))
        return raw
    for name, a in (("uses links, checks them, strong on foot", (1, 1, .7, 7000)), ("uses links, does not check, strong on foot", (1, 0, .7, 7000)), ("never uses a link", (0, 1, .7, 7000)), ("any notes make it stop earlier, link not used", ("lazy", 1, .7, 7000)), ("uses links, checks them, weak on foot", (1, 1, .05, 400))):
        raw = solver(*a); T = A.rows(X, P, raw); print("---", name, "| quality:", A.verdict(T, lambda s: None), "| price:", price(T, raw, P, lambda s: None))
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "calls": calls(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    elif c == "scripts": scripts(sys.argv[2])
    elif c == "take": take(*sys.argv[2:5])
    elif c == "read": read(sys.argv[2])
    elif c == "fake": fake()
