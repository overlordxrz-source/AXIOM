"""WAY1: does a worked METHOD from a near relative save work, or give more right answers, where its number cannot?
Rules: research/preregistrations/WAY1.md.  Stories and parser: shelf1.py (unchanged).  Near relatives: results/SHELF2/near_first.json.  Ways: results/WAY1/ways.json
python3 way1.py judges FILE FILE | calls | probe TRANSCRIPT... | take TASKOUTPUT WFDIR | state | again | read | fake | power"""
import json, os, random, re, sys, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import shelf1 as A; import numpy as np
RES = os.path.join(H, "..", "..", "results") + "/"; R = RES + "WAY1/"; from scipy.stats import t as T_; ARMS = ("alone", "number", "method", "placebo"); DRAWS, READ = 6, .2        # high half in every draw, low half in every other one
HEAD = "Below are COUNT separate questions. They have nothing to do with each other. "
WITH = "With each question comes one note about another thing, from another field, and what is known about it. The other thing is never quite the same as the one in the question: at least one rule differs, so its number is not the answer. Use whatever in the note helps you, and leave the rest. "
FORM = "\n\nAnswer every question in exactly this form, nothing else:\nQ<number of the question>\nWORKING: <at most 60 words>\nNOTE HELPED: <YES, PARTLY or NO>\nANSWER: <one plain number in the unit asked for>\n\n"
def material():
    """questions (place in the shelf) -> near relative; way of each near relative; both by place in the shelf"""
    X = A.shelf(); at = {x["id"]: i for i, x in enumerate(X)}; W = {at[m["id"]]: m["way"] for m in json.load(open(R + "ways.json")) if not m.get("out")}
    N = {at[int(q)]: at[j] for q, j in json.load(open(RES + "SHELF2/near_first.json")).items()}; return X, {q: j for q, j in N.items() if j in W}, W
def judges(f, g):
    """two blind judgements (0 to 3) how much of the way carries over; weighted agreement; halves"""
    X, N, W = material(); a, b = ({x["id"]: x["score"] for x in json.load(open(p))} for p in (f, g)); I = sorted(N, key=lambda q: X[q]["id"]); u, v = (np.array([d[X[q]["id"]] for q in I], float) for d in (a, b)); m = (u + v)/2
    chance = np.mean((u[:, None] - v[None])**2); k = 1 - np.mean((u - v)**2)/chance; r = random.Random(11); o = sorted(range(len(I)), key=lambda i: (-m[i], r.random())); high = set(o[:len(I)//2])
    json.dump([dict(id=X[q]["id"], kind=X[q]["kind"], build=X[q]["build"], near=X[N[q]]["id"], judge=[u[i], v[i]], high=i in high) for i, q in enumerate(I)], open(R + "carry.json", "w"), indent=0)
    print("questions", len(I), "| judge 1", np.bincount(u.astype(int), minlength=4), "| judge 2", np.bincount(v.astype(int), minlength=4), f"(scores 0 1 2 3) | weighted agreement {k:.2f} | mean 2 or more: {(m >= 2).sum()} | mean of the halves {m[sorted(high)].mean():.2f} {np.delete(m, sorted(high)).mean():.2f}")
def note(X, W, j, way): return f"NOTE: {X[j]['story']} {X[j]['question']} Observed over a very long time: {X[j]['true']:.4g} ({X[j]['answer_unit']})." + (f" How that number can be worked out: {' '.join(W[j].split())}" if way else "")
def prompt(X, W, qs, cards, arm):
    t = "\n\n".join(f"QUESTION {i}: {X[q]['story']} {X[q]['question']}" + ("" if arm == "alone" else "\n" + note(X, W, j, arm != "number")) for i, (q, j) in enumerate(zip(qs, cards), 1)); form = FORM.replace("NOTE HELPED: <YES, PARTLY or NO>\n", "") if arm == "alone" else FORM
    return (HEAD + (WITH if arm != "alone" else "") + A.SAME).replace("COUNT", str(len(qs))) + form + t
def split(X, Q, r, n):
    """questions into n calls, no kind twice in a call, sizes as even as can be"""
    K = {}
    for q in Q: K.setdefault(X[q]["kind"], []).append(q)
    for _ in range(100000):
        G = [[] for _ in range(n)]
        for k in r.sample(sorted(K), len(K)):
            for g, q in zip(sorted(G, key=lambda g: (len(g), r.random()))[:len(K[k])] if r.random() < .7 else r.sample(G, len(K[k])), K[k]): g.append(q)
        if max(map(len, G)) - min(map(len, G)) <= (len(Q) % n > 0): return [r.sample(g, len(g)) for g in G]
    raise SystemExit("no even split")
def plan(X, N, W, high):
    r = random.Random("way1"); P = []; kinds = sorted({X[q]["kind"] for q in N}); pool = {k: sorted(j for j in W if X[j]["kind"] == k) for k in kinds}
    for d in range(DRAWS):
        for half, Q in (("high", [q for q in sorted(N) if q in high]), ("low", [q for q in sorted(N) if q not in high]))[:1 + (d % 2 == 0)]:
            for g, qs in enumerate(split(X, Q, r, 4)):
                g += 4*(half == "low"); own = {X[q]["kind"] for q in qs}; other = r.sample([k for k in kinds if k not in own], len(qs)); cards = {"alone": [None]*len(qs), "number": [N[q] for q in qs], "method": [N[q] for q in qs], "placebo": [r.choice(pool[k]) for k in other]}
                for a in (ARMS[(d + g + i) % 4] for i in range(4)): P.append(dict(id=f"{a}_{d}_{g}", arm=a, draw=d, group=g, half=half, qs=qs, cards=cards[a], prompt=prompt(X, W, qs, cards[a], a)))
    return P
def calls():
    X, N, W = material(); high = {q for q in N for c in json.load(open(R + "carry.json")) if c["id"] == X[q]["id"] and c["high"]}; P = plan(X, N, W, high); json.dump(P, open(R + "calls.json", "w"), ensure_ascii=False); print(len(P), "calls; words to read per question", {a: round(np.mean([len(p["prompt"].split())/len(p["qs"]) for p in P if p["arm"] == a])) for a in ARMS})
    for d in range(DRAWS):
        t = """export const meta = {
  name: 'ask-short-questions-""" + str(d) + """',
  description: 'A small model answers short lists of questions without tools',
  phases: [{ title: 'Ask' }],
}
const P = """ + json.dumps([dict(id=p["id"], prompt=p["prompt"]) for p in P if p["draw"] == d], ensure_ascii=False) + """
const out = []; let next = 0
await parallel(Array.from({ length: 4 }, () => async () => { while (next < P.length) { const p = P[next++]; let t = null; try { t = await agent(p.prompt, { label: p.id, phase: 'Ask', model: 'haiku', effort: 'medium', agentType: 'Explore' }) } catch (e) { t = null } out.push({ id: p.id, text: t }) } }))
return out
"""
        assert len(t.encode()) < 524288; open(R + f"ask_{d}.js", "w").write(t); print(f"ask_{d}.js", len(t.encode())//1024, "KB")
FRAME = ("HRLR", "SHELF1", "SHELF2", "WAY1", "METHOD1", "Recent commits", "AXIOM: rules for whoever works here", "Working rules for every project")
def frame(L):
    """project text that came along with a call: rules attached, or project words in what the solver was shown (not in its own messages: signatures there are random letters)"""
    s = " ".join(json.dumps(d, ensure_ascii=False) for d in L if d.get("type") in ("user", "attachment", "system")); return [w for w in FRAME if w in s] + ["rules attached" for d in L if (d.get("attachment") or {}).get("type") == "instructions"]
def probe(*files):
    for f in files: print(os.path.basename(f), "project text:", frame([json.loads(l) for l in open(f)]) or "none")
usable = lambda x: bool(x["text"]) and not x["tools"] and not x["frame"]
def texts(wf):
    """answers out of the transcripts (what was handed back, else the last text), so that the runner need not print them"""
    P = json.load(open(R + "calls.json")); flat = lambda t: " ".join(t.split()); o = []
    for t in glob.glob(wf + "/agent-*.jsonl"):
        L = [json.loads(l) for l in open(t)]; u = flat(" ".join(c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict)) for c in (d["message"].get("content") or "" for d in L if d.get("type") == "user"))); C = [c for d in L if d.get("type") == "assistant" for c in d["message"]["content"]]; h = [c["input"].get("message") for c in C if c["type"] == "tool_use" and c["name"] == "SubagentHandback"]; z = [c["text"] for c in C if c["type"] == "text"]
        o.append(dict(id=next(p["id"] for p in P if flat(p["prompt"]) in u), text=(h or z or [None])[-1]))
    return o
def quiet(name, *draws):
    """one script for several draws; it reports only which calls came back"""
    s = open(R + "ask_0.js").read(); a, b = s.index("const P = "), s.index("\nconst out = "); P = [dict(id=p["id"], prompt=p["prompt"]) for d in draws for p in json.load(open(R + "calls.json")) if p["draw"] == int(d)]; t = s[:a].replace("questions-0", "questions-" + name) + "const P = " + json.dumps(P, ensure_ascii=False) + s[b:].replace("return out", "return out.map(o => [o.id, (o.text || '').length])"); assert len(t.encode()) < 524288; open(R + f"ask_{name}.js", "w").write(t); print(name, len(P), "calls", len(t.encode())//1024, "KB")
def take(taskout, wf):
    """answers, written and read tokens of every call, matched by the whole prompt; project words in a transcript make the call void"""
    if taskout == "-": z = texts(wf)
    else: z = json.load(open(taskout)); z = z["result"] if isinstance(z, dict) else z
    P = {p["id"]: p for p in json.load(open(R + "calls.json"))}; f = R + "raw.json"; old = {x["id"]: x for x in json.load(open(f))} if os.path.exists(f) else {}; c = {}; flat = lambda t: " ".join(t.split())
    for t in glob.glob(wf + "/agent-*.jsonl"):
        s = open(t).read(); L = [json.loads(l) for l in s.splitlines()]; u = flat(" ".join(c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict)) for c in (d["message"].get("content") or "" for d in L if d.get("type") == "user"))); m = {}; inn = []; tools = []
        for d in L:
            if d.get("type") == "assistant": g = d["message"]; v = g["usage"]; m[g["id"]] = max(m.get(g["id"], 0), v["output_tokens"]); inn.append(v["input_tokens"] + v.get("cache_read_input_tokens", 0) + v.get("cache_creation_input_tokens", 0)); tools += [q["name"] for q in g["content"] if q["type"] == "tool_use"]
        who = [i for i, p in P.items() if flat(p["prompt"]) in u]; assert len(who) == 1, (t, who); assert who[0] not in c, ("asked twice", who); c[who[0]] = dict(tokens=sum(m.values()), read=inn[0], rounds=len(m), tools=[q for q in tools if q not in ("SubagentHandback", "StructuredOutput")], frame=frame(L))
    for x in z:
        o = old.get(x["id"])
        if o: assert not usable(o), "a good answer is never replaced"; assert not o.get("again"), "asked twice already"; h = R + "raw_void.json"; json.dump((json.load(open(h)) if os.path.exists(h) else []) + [o], open(h, "w"), ensure_ascii=False, indent=0); x = dict(x, again=True)
        old[x["id"]] = dict(x, **c.get(x["id"], dict(tokens=0, read=0, rounds=0, tools=[], frame=[])))
    json.dump(list(old.values()), open(f, "w"), ensure_ascii=False, indent=0); V = old.values(); print(len(old), "of", len(P), "calls taken; empty", sum(not x["text"] for x in V), "| more than one round", sum(x["rounds"] > 1 for x in V), "| other tools", {x["id"]: x["tools"] for x in V if x["tools"]}, "| project words seen", {x["id"]: x["frame"] for x in V if x["frame"]})
def state():
    """only what may be looked at between draws: nothing about the arms"""
    X, N, W = material(); P = json.load(open(R + "calls.json")); raw = json.load(open(R + "raw.json")); T = rows(X, N, P, raw); have = {x["id"] for x in raw}; T = [t for t in T if t["id"] in have]; print("calls", len(raw), "| void or lost", [x["id"] for x in raw if not usable(x)], "| answers that cannot be read", sum(t["value"] is None for t in T), "of", len(T), "| written in all", sum(x["tokens"] for x in raw))
def again():
    """script that asks void or lost calls once more"""
    P = {p["id"]: p for p in json.load(open(R + "calls.json"))}; V = [x["id"] for x in json.load(open(R + "raw.json")) if not usable(x) and not x.get("again")]; s = open(R + "ask_0.js").read(); a, b = s.index("const P = "), s.index("\nconst out = "); open(R + "ask_again.js", "w").write(s[:a] + "const P = " + json.dumps([dict(id=i, prompt=P[i]["prompt"]) for i in V], ensure_ascii=False) + s[b:]); print("asked once more:", V)
def rows(X, N, P, raw):
    T = []; raw = {x["id"]: (x["text"] or "").split("message: \"", 1)[-1].replace("\\n", "\n") for x in raw}
    for p in P:
        g = {int(m[1]): m[2] for m in re.finditer(r"(?ms)^\W*Q(?:UESTION)?\s*<?(\d+)>?\W*?$(.*?)(?=^\W*Q(?:UESTION)?\s*<?\d+>?\W*?$|\Z)", raw.get(p["id"], ""))}
        for i, q in enumerate(p["qs"], 1):
            z = g.get(i, ""); a = re.search(r"ANSWER\W*?:(.*)", z); h = re.search(r"NOTE HELPED\W*?:\W*(YES|PARTLY|NO)", z); v = A.number(a[1]) if a else None; near = lambda x: v is not None and abs(v - x) <= .04*abs(x); j = N[q]; T.append(dict({k: p[k] for k in ("id", "arm", "draw", "group", "half")}, q=q, value=v, right=near(X[q]["true"]), fell=not near(X[q]["true"]) and near(X[j]["true"]/X[j]["S"]*X[q]["S"]), helped=h[1] if h else None))
    return T
def ci(d): s = T_.ppf(.975, len(d) - 1)*d.std(ddof=1)/len(d)**.5; return d.mean(), d.mean() - s, d.mean() + s
def verdict(P, T, cost, say=print, only=None):
    """cost: id -> (written, read without the frame).  The call is the unit; every draw is shown by itself"""
    P = [p for p in P if (p["draw"], p["group"]) in {(q["draw"], q["group"]) for q in P if all(f"{a}_{q['draw']}_{q['group']}" in cost for a in ARMS)} and (only is None or p["half"] == only)]; K = sorted({(p["draw"], p["group"]) for p in P}); D = np.array([k[0] for k in K]); n = {(p["draw"], p["group"]): len(p["qs"]) for p in P}; S = {}
    for t in T: S.setdefault(t["id"], []).append(t["right"])
    pr = {a: np.array([(cost[f"{a}_{d}_{g}"][0] + READ*cost[f"{a}_{d}_{g}"][1])/n[d, g] for d, g in K]) for a in ARMS}; wr = {a: np.array([cost[f"{a}_{d}_{g}"][0]/n[d, g] for d, g in K]) for a in ARMS}; ok = {a: np.array([np.mean(S[f"{a}_{d}_{g}"]) for d, g in K]) for a in ARMS}
    for a in ARMS: say(f"{a:8s} written {wr[a].mean():6.0f} | price (written + a fifth of read) {pr[a].mean():6.0f} a question | right {ok[a].mean():.2f} | by draw: written {[int(wr[a][D == d].mean()) for d in sorted(set(D))]}, right {[round(float(ok[a][D == d].mean()), 2) for d in sorted(set(D))]}")
    save, better, out = [], [], []
    for b in ("alone", "number", "placebo"):
        l = np.log(pr["method"]/pr[b]); m, lo, hi = np.exp(ci(l)); e, el, eh = ci(ok["method"] - ok[b]); ld = [float(np.exp(l[D == d].mean())) for d in sorted(set(D))]; ed = [float((ok["method"] - ok[b])[D == d].mean()) for d in sorted(set(D))]
        fine = e >= -.05 and el > -.15 if b == "alone" else e >= -.10 and eh >= 0        # no loss of quality against going alone; not clearly worse than the other notes
        save.append(m <= .75 and hi < 1 and np.mean(np.array(ld) < 1) >= .8 and fine); better.append(e >= .10 and el > 0 and np.mean(np.array(ed) > 0) > .6 and m <= 1.10); out.append(lo > .75 and eh < .10)
        say(f"method against {b:8s} price {m:.2f} [{lo:.2f}, {hi:.2f}], by draw {[round(x, 2) for x in ld]} | right {e:+.2f} [{el:+.2f}, {eh:+.2f}], by draw {[round(x, 2) for x in ed]} | saves {bool(save[-1])}, better {bool(better[-1])}")
    v = "THE METHOD CARRIES OVER: SAVES WORK" if all(save) else "THE METHOD CARRIES OVER: MORE OFTEN RIGHT" if all(better) else "NO: NOTHING OF THAT SIZE" if any(out) else "NOT SETTLED"; say("-> " + v); return v
def harm(P, T, cost, say=print):
    """second question: a method that hardly fits, against going alone"""
    verdict(P, T, cost, lambda s: say(s) if not s.startswith("->") else None, "low"); K = sorted({(p["draw"], p["group"]) for p in P if p["half"] == "low" and all(f"{a}_{p['draw']}_{p['group']}" in cost for a in ARMS)}); S = {}
    for t in T: S.setdefault(t["id"], []).append(t["right"])
    f = lambda a, d, g: cost[f"{a}_{d}_{g}"][0] + READ*cost[f"{a}_{d}_{g}"][1]; m, lo, hi = np.exp(ci(np.array([np.log(f("method", *k)/f("alone", *k)) for k in K]))); e, el, eh = ci(np.array([np.mean(S["method_%d_%d" % k]) - np.mean(S["alone_%d_%d" % k]) for k in K]))
    v = "MISLEADS" if e <= -.10 and eh < 0 else "DEAR" if m >= 1.25 and lo > 1 else "HARMLESS" if el > -.10 and hi < 1.25 else "NOT SETTLED"; say("-> where little carries over: " + v); return v
def read():
    X, N, W = material(); P = json.load(open(R + "calls.json")); raw = [x for x in json.load(open(R + "raw.json")) if usable(x)]; T = rows(X, N, P, raw); at = {p["id"]: p for p in P}
    k = np.polyfit([len(at[x["id"]]["prompt"].split()) for x in raw], [x["read"] for x in raw], 1); print(f"calls read {len(raw)} of {len(P)}; tokens read = {k[0]:.2f} x words + {k[1]:.0f} (frame, equal for all, left out)"); cost = {x["id"]: (x["tokens"], x["read"] - k[1]) for x in raw}
    print("=== high half: most steps carry over, by the judges (DECIDES)"); verdict(P, T, cost, only="high"); print("=== low half: little carries over (what a method costs that does not fit)"); harm(P, T, cost)
    have = {x["id"] for x in raw}; U = [t for t in T if t["id"] in have]
    for a in ARMS: V = [t for t in U if t["arm"] == a]; print(f"{a:8s} unreadable {sum(t['value'] is None for t in V)} | wrong with the near relative's number {sum(t['fell'] for t in V)} of {len(V)} | note helped", {h: sum(t["helped"] == h for t in V) for h in ("YES", "PARTLY", "NO", None)})
def world(seed=1):
    """the real questions, relatives and calls; made-up halves and, if none are written yet, made-up ways"""
    X = A.shelf(); at = {x["id"]: i for i, x in enumerate(X)}; N = {at[int(q)]: at[j] for q, j in json.load(open(RES + "SHELF2/near_first.json")).items()}; W = {j: "way " * 150 for j in N.values()}; high = set(random.Random(seed).sample(sorted(N), len(N)//2)); return X, N, W, high, plan(X, N, W, high)
def solver(X, P, g, price, right, within=.2, bydraw=.3):
    """price, right: arm -> factor and chance; noise per call and, as seen in SHELF2, per arm and draw"""
    e = {(a, d): g.normal(0, bydraw) if a != "alone" else 0 for a in ARMS for d in range(DRAWS)}; cost, raw = {}, []
    for p in P:
        cost[p["id"]] = (len(p["qs"])*6000*price[p["arm"]]*np.exp(e[p["arm"], p["draw"]] + g.normal(0, within)), 1.4*len(p["prompt"].split())); raw.append(dict(id=p["id"], text="\n\n".join(f"Q{i}\nWORKING: so\nNOTE HELPED: NO\nANSWER: {X[q]['true']*(1 if g.random() < right[p['arm']] else 3):.5g} u" for i, q in enumerate(p["qs"], 1))))
    return raw, cost
CASES = {"nothing helps": ((1, 1, 1, 1), (.8, .8, .8, .8)), "method halves the work": ((1, 1, .5, 1), (.8,)*4), "method saves four tenths": ((1, 1, .6, 1), (.8,)*4), "any worked example shortens": ((1, 1, .5, .5), (.8,)*4), "number helps as much": ((1, .5, .5, 1), (.8,)*4), "method saves but misleads": ((1, 1, .5, 1), (.8, .8, .6, .8)), "method: more often right, same work": ((1, 1, .9, 1), (.75, .75, .95, .75))}
def fake():
    X, N, W, high, P = world(); g = np.random.default_rng(0); print(len(P), "calls; same questions in every arm:", all(p["qs"] == q["qs"] for p in P for q in P if (p["draw"], p["group"]) == (q["draw"], q["group"])), "| no kind twice:", all(len({X[q]["kind"] for q in p["qs"]}) == len(p["qs"]) for p in P), "| near card: same kind, other build:", all(X[j]["kind"] == X[q]["kind"] and X[j]["build"] != X[q]["build"] for p in P if p["arm"] in ("number", "method") for q, j in zip(p["qs"], p["cards"])), "| placebo kinds foreign to the whole call:", all(not {X[j]["kind"] for j in p["cards"]} & {X[q]["kind"] for q in p["qs"]} for p in P if p["arm"] == "placebo"), "| each question once per arm and draw:", all(sorted(q for p in P if p["arm"] == a and p["draw"] == d for q in p["qs"]) == sorted(q for q in N if d % 2 == 0 or q in high) for a in ARMS for d in range(DRAWS)))
    for name, (p, r) in CASES.items(): raw, cost = solver(X, P, g, dict(zip(ARMS, p)), dict(zip(ARMS, r)), .1, .05); T = rows(X, N, P, raw); print(f"{name:36s} ->", verdict(P, T, cost, lambda s: None, "high"), "| low half:", harm(P, T, cost, lambda s: None))
    raw, cost = solver(X, P, g, dict(zip(ARMS, (1, 1, .5, 1))), dict.fromkeys(ARMS, .8), .1, .05); verdict(P, rows(X, N, P, raw), cost, only="high")
def power(n=300):
    X, N, W, high, P = world(); g = np.random.default_rng(1)
    for w, b in ((.2, .15), (.25, .3)):
        for name, (p, r) in CASES.items():
            v = [verdict(P, rows(X, N, P, raw), cost, lambda s: None, "high") for raw, cost in (solver(X, P, g, dict(zip(ARMS, p)), dict(zip(ARMS, r)), w, b) for _ in range(n))]; print(f"noise per call {w}, per arm and draw {b} | {name:36s} saves {np.mean(['SAVES' in x for x in v]):.2f}, more often right {np.mean(['OFTEN' in x for x in v]):.2f}, no {np.mean(['NO:' in x for x in v]):.2f}, not settled {np.mean(['SETTLED' in x for x in v]):.2f}")
if __name__ == "__main__": c = sys.argv[1]; dict(judges=judges, calls=calls, again=again, probe=probe, state=state, quiet=quiet, take=take, read=read, fake=fake, power=power)[c](*sys.argv[2:])
