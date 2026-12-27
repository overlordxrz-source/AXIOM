"""SHELF1: the full loop in a made-up world.  Rules: research/preregistrations/SHELF1.md.  Processes: world.py
python3 shelf1.py assign | sheets DIR | kept DIR PARTS | states OUT (/usr/bin/python3) | finder OUT | calls STEP | read STEP | fake
STEP: alone, card, loop1 (five, without), loop2 (words, everything, alone)"""
import json, os, random, re, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import world as W; R = os.path.join(H, "..", "..", "results", "SHELF1") + "/"
FIELDS = ["a harbour", "a hospital", "beekeeping", "a theatre", "a mine", "a bakery", "an observatory", "forestry", "the post", "a football club", "a museum", "a chemical works", "a bank", "a school", "a railway", "sea fishing", "a weaving mill", "a radio station", "a vineyard", "a dairy", "a restaurant kitchen", "a swimming pool", "a colony of sea birds", "a computer centre"]
PLAIN = {"time": [6, 7, 8, 9, 11, 12, 13, 14, 16, 18, 21, 22, 24, 26, 27, 28, 32, 35, 36, 38, 42, 45, 48], "count": [840, 960, 1080, 1320, 1560, 1680, 1920, 2040, 2280, 2640, 2760, 3120, 3360, 3480, 3720, 4080, 4440, 4680, 5160, 5880, 6360, 7080]}
for k in ("length", "money", "amount"): PLAIN[k] = [12, 14, 16, 18, 22, 24, 26, 28, 32, 34, 36, 38, 42, 44, 46, 48, 52, 54, 56, 58, 62, 64, 66, 68, 72, 74, 76, 78, 84, 86, 88, 92, 94, 96]
def assign():
    """192 tellings: every build four times, in four fields, with four scales; telling t of all builds goes to writer t"""
    r = random.Random(20261227); o = []
    for k in W.W:
        F = r.sample(range(24), 16)          # inside one kind no field comes twice: a neighbour in the same field is always of another kind
        for v in range(4):
            Z = r.sample(PLAIN[W.W[k][0]], 4)
            for t in range(4): o.append(dict(kind=k, build=v, telling=t, field=FIELDS[F[4*v + t]], S=Z[t], unit=W.W[k][0]))
    r.shuffle(o)
    for i, x in enumerate(o): x["id"] = i
    json.dump(o, open(R + "assigned.json", "w"), indent=0); print(len(o), "tellings; stories per field", sorted(sum(x["field"] == f for x in o) for f in FIELDS))
WRITE = """Read the file SHEET. It holds 48 short programs, each with a number and a field of life. Tell every one of them as a situation in its field: somebody from that field describes how something goes there. The story must behave EXACTLY like the program: a careful reader who has only your story must be able to write a program that gives the same result.
Rules for each story:
- 60 to 130 words, plain sentences, in the ordinary words of that field. S and every other number of the program appear with their values, S with a fitting unit (the sheet says what kind of quantity it is). Choose things that fit that field and those sizes; the situation may be a little odd, but it must be clear.
- Say every rule that matters: what is random and how (each equally likely, anywhere in between, one of four cases ...), in what order things happen, what happens at the same moment, when it ends, what is lost. Leave out what is only bookkeeping of the program (such as over how many days it averages; say "on average over a very long time").
- No word of programming or mathematics such as variable, list, index, simulation, algorithm, uniform distribution, expected value. No hint what the result might be. Do not mention that there is a program, or that other stories exist.
- Two stories of similar programs must each be told from the start, in words of their own; never refer to another story.
- End with one question that asks for exactly the number the program returns, and name its unit.
Do not run any program and do not work out any result. Write the file OUT: a JSON list of 48 objects {"id": number, "story": text without the question, "question": the question, "unit": unit of the answer}. Write it in four parts of 12 as you go (save after each part). Your last message: only the number of stories written."""
def sheets(d):
    A = json.load(open(R + "assigned.json")); os.makedirs(d, exist_ok=True)
    for t in range(4):
        with open(f"{d}/writer{t}.txt", "w") as f:
            for x in sorted((x for x in A if x["telling"] == t), key=lambda x: x["id"]): f.write(f"### id {x['id']}\nfield: {x['field']}\nS = {x['S']} ({x['unit']})\n{W.text(x['kind'], x['build'])}\n\n")
    print("four sheets", [os.path.getsize(f"{d}/writer{t}.txt") for t in range(4)])
C = lambda: {(x["kind"], x["build"]): x["c"] for x in json.load(open(R + "world.json"))}
NOISY = {"news", "land"}
def kept(d, parts):
    """joins stories and blind readers' numbers; a story stays if the reader's number lies within 3% (4% where a run is noisy)"""
    A = {x["id"]: x for x in json.load(open(R + "assigned.json"))}; c = C(); o = []
    for t in range(4):
        for p in parts:
            V = {x["id"]: x for x in json.load(open(f"{d}/read{t}_{p}.json"))}
            for x in json.load(open(f"{d}/stories{t}_{p}.json")):
                a = A[x["id"]]; assert a["telling"] == t, x["id"]; true = c[a["kind"], a["build"]]*a["S"]; v = V.get(x["id"], {}).get("value"); off = None if v is None else v/true - 1
                o.append(dict(a, story=x["story"].strip(), question=x["question"].strip(), answer_unit=x["unit"], true=true, read=v, off=off, open=V.get(x["id"], {}).get("open", ""), kept=off is not None and abs(off) <= (.04 if a["kind"] in NOISY else .03)))
    json.dump(o, open(R + "stories.json", "w"), ensure_ascii=False, indent=0); k = [x for x in o if x["kept"]]; b = {}
    for x in k: b.setdefault((x["kind"], x["build"]), []).append(x)
    print("stories", len(o), "kept", len(k), "| builds with two or more", sum(len(v) > 1 for v in b.values()), "| kept per kind", {q: sum(x["kind"] == q for x in k) for q in W.W}, "| words, median", sorted(len(x["story"].split()) for x in o)[len(o)//2])
    for x in o:
        if not x["kept"]: print("out:", x["id"], x["kind"], x["build"], x["field"], "read", x["read"], "true %.4g" % x["true"], "| open:", str(x["open"])[:150])
def shelf():
    """kept stories of builds with at least two left"""
    k = [x for x in json.load(open(R + "stories.json")) if x["kept"]]; n = {}
    for x in k: n[x["kind"], x["build"]] = n.get((x["kind"], x["build"]), 0) + 1
    return [x for x in k if n[x["kind"], x["build"]] > 1]
def states(out):
    import numpy as np; sys.path.insert(0, os.path.join(H, "..", "inner")); import inner2 as I; from nb import load
    m, t, c = load(); T = [x["story"] + " " + x["question"] for x in shelf()]; ids = [[c["bos_token_id"]] + t.encode(s, add_special_tokens=False).ids for s in T]; A = np.zeros((len(T), len(I.KEEP), c["hidden_size"]), np.float32); o = sorted(range(len(T)), key=lambda i: len(ids[i]))
    import mlx.core as mx; mx.set_cache_limit(10 ** 9)
    for i in range(0, len(o), 4): mx.clear_cache(); g = o[i:i + 4]; A[g] = I.batch(m, [ids[j] for j in g], I.KEEP)
    assert np.isfinite(A).all(); np.save(out + "/shelf.npy", A); json.dump(T, open(out + "/shelf_texts.json", "w")); print(A.shape, I.KEEP)
def sims(out):
    import numpy as np; sys.path[:0] = [os.path.join(H, "..", d) for d in ("inner", "known")]; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer; import inner2 as I
    X = shelf(); T = [x["story"] + " " + x["question"] for x in X]; assert T == json.load(open(out + "/shelf_texts.json")); A = np.load(out + "/shelf.npy").astype(float); f = lambda a: (lambda z: z @ z.T)((lambda z: z/np.linalg.norm(z, axis=1, keepdims=True))((a - a.mean(0))/(a.std(0) + 1e-6)))
    V = TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit_transform(T); M = {"words": (V @ V.T).toarray(), **{f"step {k}": f(A[:, i]) for i, k in enumerate(I.KEEP)}}
    if os.path.exists(out + "/mac.json"): M["macOS"] = f(np.array(json.load(open(out + "/mac.json"))))
    return X, M
def order(X, m, i, r): return sorted((j for j in range(len(X)) if j != i), key=lambda j: (-m[i][j], r.random()))
def finder(out):
    import numpy as np; from math import comb; X, M = sims(out); r = random.Random(4); b = [(x["kind"], x["build"]) for x in X]; k = [x["kind"] for x in X]; n = len(X); B = sorted(set(b))
    per = lambda h: np.array([np.mean([h[i] for i in range(n) if b[i] == q]) for q in B]); true = [sum(b[j] == b[i] for j in range(n)) - 1 for i in range(n)]; kin = [sum(k[j] == k[i] for j in range(n)) - 1 for i in range(n)]
    k1 = per([t/q for t, q in zip(true, kin)]); k5 = per([1 - comb(q - t, 5)/comb(q, 5) for t, q in zip(true, kin)]); b5 = per([1 - comb(n - 1 - t, 5)/comb(n - 1, 5) for t in true]); O = {}
    print(f"stories {n}, builds {len(B)} | blind: first {np.mean(per(true))/(n-1):.3f}, among five {b5.mean():.3f} | kind only: first {k1.mean():.3f}, among five {k5.mean():.3f}")
    ci = lambda d: f"{d.mean():+.3f} [{d.mean()-1.96*d.std(ddof=1)/len(d)**.5:+.3f}, {d.mean()+1.96*d.std(ddof=1)/len(d)**.5:+.3f}]"
    for q, m in M.items():
        o = [order(X, m, i, r) for i in range(n)]; f1 = per([b[o[i][0]] == b[i] for i in range(n)]); f5 = per([any(b[j] == b[i] for j in o[i][:5]) for i in range(n)]); s5 = per([np.mean([k[j] == k[i] for j in o[i][:5]]) for i in range(n)]); O[q] = (f1, f5)
        w = [[j for j in o[i] if X[j]["telling"] != X[i]["telling"]] for i in range(n)]; g1 = per([b[w[i][0]] == b[i] for i in range(n)]); print(f"{q:9s} first {f1.mean():.3f} | among five {f5.mean():.3f} | same kind in the five {s5.mean():.3f} | without own writer: first {g1.mean():.3f} | first minus kind only {ci(f1 - k1)}")
    f1, f5 = O["step 29"]; d = f1 - k1; e = f5 - O["words"][1]; low = lambda d: d.mean() - 1.96*d.std(ddof=1)/len(d)**.5; see = "SEES THE BUILD" if d.mean() >= .15 and low(d) > 0 else "SEES THE KIND" if f5.mean() >= .5 else "NOT USABLE"
    print("step 29:", see, "| among five, against words", ci(e), "->", "NEEDED" if e.mean() >= .10 and low(e) > 0 else "not needed"); return see
SAME = "Do not use any tool, program, file or adviser; work it out yourself. For each question write at most 60 words of working."
HEAD = {0: "Below are COUNT separate questions. They have nothing to do with each other. " + SAME, 1: "Below are COUNT separate questions. They have nothing to do with each other. With each question come notes about other things, from other fields, each with a number that was observed there. A note may tell of something that works in exactly the same way, rule for rule, or it may only look alike: one changed rule changes the number. Compare rule by rule. If one note works in exactly the same way, use its number and convert it to the sizes of the question. If none does, write NONE and give your own best estimate. " + SAME, 2: "Below are first many notes about things from different fields, each with a number that was observed there, and then COUNT separate questions. For a question there may be a note that tells of something that works in exactly the same way, rule for rule, or there may only be notes that look alike: one changed rule changes the number. Compare rule by rule. If one note works in exactly the same way, use its number and convert it to the sizes of the question. If none does, write NONE and give your own best estimate. " + SAME}
FORM = "\n\nAnswer every question in exactly this form, nothing else:\nQ<number of the question>\nWORKING: <at most 60 words>\nCARD: <number of the note that works in exactly the same way, or NONE>\nANSWER: <one plain number in the unit asked for>\n\n"
def note(x, n): return f"NOTE {n}: {x['story']} {x['question']} Observed over a very long time: {x['true']:.4g} ({x['answer_unit']})."
def prompt(X, L, arm, r):
    """L: [(question, [cards])]; -> text and the cards in the order shown"""
    show = [r.sample(c, len(c)) for _, c in L]
    if arm == "everything": c = r.sample(L[0][1], len(L[0][1])); show = [c]*len(L); t = "\n\n".join(note(X[j], n) for n, j in enumerate(c, 1)) + "\n\n" + "\n\n".join(f"QUESTION {i}: {X[q]['story']} {X[q]['question']}" for i, (q, _) in enumerate(L, 1))
    else: t = "\n\n".join(f"QUESTION {i}: {X[q]['story']} {X[q]['question']}" + "".join("\n" + note(X[j], n) for n, j in enumerate(c, 1)) for i, ((q, _), c) in enumerate(zip(L, show), 1))
    return HEAD[0 if arm == "alone" else 2 if arm == "everything" else 1].replace("COUNT", str(len(L))) + FORM + t, show
def clean(X, L):
    """no card shown may be the story, or a true relative, of ANOTHER question of the call, nor the own story; and no kind twice among the questions"""
    b = lambda i: (X[i]["kind"], X[i]["build"]); return len({X[q]["kind"] for q, _ in L}) == len(L) and all(j != q and (b(j) != b(q2) or q2 == q) for q, c in L for j in c for q2, _ in L)
def deal(X, Q, cards, r, tries=20000):
    """questions Q into calls, no kind twice, no leak between the questions of a call"""
    K = {}
    for q in Q: K.setdefault(X[q]["kind"], []).append(q)
    for n in range(max(map(len, K.values())), 9):
        for _ in range(tries):
            G = [[] for _ in range(n)]
            for k in K:
                for g, q in zip(r.sample(G, len(K[k])), K[k]): g.append((q, cards(q)))
            if all(clean(X, g) for g in G if g): return [r.sample(g, len(g)) for g in G if g]
    raise SystemExit("no clean deal")
def questions(X):
    """one story of every build, by lot"""
    r = random.Random(77); B = {}
    for i, x in enumerate(X): B.setdefault((x["kind"], x["build"]), []).append(i)
    return {b: r.choice(v) for b, v in sorted(B.items())}
def plan(step, out=None, X=None, M=None):
    if X is None: X = shelf()
    Q = questions(X); r = random.Random("plan " + step); b = lambda i: (X[i]["kind"], X[i]["build"]); P = []; first = [Q[random.Random("first " + k).choice([q for q in Q if q[0] == k])] for k in W.W if any(q[0] == k for q in Q)]
    def add(arm, d, G):
        for j, L in enumerate(G): t, show = prompt(X, L, arm, r); P.append(dict(id=f"{arm}_{d}_{j}", arm=arm, draw=d, qs=[q for q, _ in L], show=show, prompt=t))
    if step == "alone":
        for d in range(4): add("alone", d, [[(q, []) for q in r.sample(first, len(first))]])
    if step == "card":
        true = {q: r.sample([j for j in range(len(X)) if b(j) == b(q) and j != q], 1) for q in first}; near = {q: r.sample([j for j in range(len(X)) if X[j]["kind"] == X[q]["kind"] and b(j) != b(q)], 1) for q in first}; h = r.sample(first, len(first))
        for d in range(2):
            for u in range(2): L = [(q, true[q] if (h.index(q) + u) % 2 else near[q]) for q in r.sample(first, len(first))]; assert clean(X, L); add("card", f"{d}{u}", [L])
    if step in ("loop1", "loop2"):
        if M is None: X, M = sims(out)
        rr = random.Random(5); o = {q: order(X, M["step 29"], q, rr) for q in Q.values()}; w = {q: order(X, M["words"], q, rr) for q in Q.values()}
        arms = {"loop1": {"five": lambda q: o[q][:5], "without": lambda q: [j for j in o[q] if b(j) != b(q)][:5]}, "loop2": {"words": lambda q: w[q][:5], "alone": lambda q: []}}[step]
        for d in range(2):
            for a, f in arms.items(): add(a, d, deal(X, list(Q.values()), f, r))
            if step == "loop2":
                G = deal(X, list(Q.values()), lambda q: [], r)
                for j, L in enumerate(G): own = {q for q, _ in L}; c = [i for i in range(len(X)) if i not in own]; t, show = prompt(X, [(q, c) for q, _ in L], "everything", r); P.append(dict(id=f"everything_{d}_{j}", arm="everything", draw=d, qs=[q for q, _ in L], show=[show[0]]*len(L), prompt=t))
    return X, P
def calls(step, out=None):
    X, P = plan(step, out); json.dump(P, open(R + f"calls_{step}.json", "w"), ensure_ascii=False); print(len(P), "calls;", {a: (sum(p["arm"] == a for p in P), round(sum(len(p["prompt"].split()) for p in P if p["arm"] == a)/sum(len(p["qs"]) for p in P if p["arm"] == a))) for a in dict.fromkeys(p["arm"] for p in P)}, "(calls, words to read per question)")
    open(R + f"ask_{step}.js", "w").write("""export const meta = {
  name: 'shelf1-ask-""" + step + """',
  description: 'A small model answers short lists of questions without tools',
  phases: [{ title: 'Ask' }],
}
const P = """ + json.dumps([dict(id=p["id"], prompt=p["prompt"]) for p in P], ensure_ascii=False) + """
const out = []; let next = 0
await parallel(Array.from({ length: 4 }, () => async () => { while (next < P.length) { const p = P[next++]; let t = null; try { t = await agent(p.prompt, { label: p.id, phase: 'Ask', model: 'haiku', effort: 'medium' }) } catch (e) { t = null } out.push({ id: p.id, text: t }) } }))
return out
""")
def number(t):
    t = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", (t or "").replace("−", "-")); m = re.findall(r"-?\d+(?:\.\d+)?|-?\.\d+", t); return float(m[0]) if m else None
def rows(X, P, raw):
    """one row per question and draw. taken: a card named, or a number within 4% of what a card gives after conversion"""
    raw = {x["id"]: x["text"] for x in raw}; T = []; b = lambda i: (X[i]["kind"], X[i]["build"])
    for p in P:
        g = {int(m[1]): m[2] for m in re.finditer(r"(?ms)^\W*Q(?:UESTION)?\s*<?(\d+)>?\W*?$(.*?)(?=^\W*Q(?:UESTION)?\s*<?\d+>?\W*?$|\Z)", raw.get(p["id"]) or "")}
        for i, (q, c) in enumerate(zip(p["qs"], p["show"]), 1):
            z = g.get(i, ""); a = re.search(r"ANSWER\W*?:(.*)", z); k = re.search(r"CARD\W*?:\s*\W*(?:NOTE\s*)?(\d+|NONE)", z, re.I); v = number(a[1]) if a else None; w = re.search(r"(?s)WORKING\W*?:(.*?)CARD", z); S = X[q]["S"]; near = lambda x: v is not None and abs(v - x) <= .04*abs(x)
            named = c[int(k[1]) - 1] if k and k[1].isdigit() and 0 < int(k[1]) <= len(c) else None; right = near(X[q]["true"]); kin = [j for j in c if X[j]["kind"] == X[q]["kind"] and b(j) != b(q)]; borrowed = [j for j in c if X[j]["unit"] == X[q]["unit"] and near(X[j]["true"]/X[j]["S"]*S)]
            T.append(dict(arm=p["arm"], draw=p["draw"], q=q, kind=b(q)[0], build=b(q)[1], value=v, right=right, named=named, named_true=named is not None and b(named) == b(q), has=any(b(j) == b(q) for j in c), kin=len(kin), taken=named is not None or bool(borrowed), silent=named is None and bool(borrowed), read=bool(k) and v is not None, words=len(w[1].split()) if w else 0))
    return T
def verdict(T, say=print):
    """step 5"""
    import numpy as np; D = {}
    for t in T: D.setdefault((t["arm"], t["kind"], t["build"]), []).append(t)
    B = sorted({k[1:] for k in D}); solved = {b for b in B if ("alone",) + b in D and all(t["right"] for t in D[("alone",) + b])}; B = [b for b in B if b not in solved]; f = lambda a, g: np.array([np.mean([g(t) for t in D[(a,) + b]]) for b in B if (a,) + b in D]); chain = lambda t: t["right"] and t["named_true"] and t["kin"] > 0
    say(f"builds {len(B)}; left out because solved alone in every draw: {len(solved)}")
    for a in dict.fromkeys(t["arm"] for t in T): say(f"{a:10s} right {f(a, lambda t: t['right']).mean():.2f} | true card there {f(a, lambda t: t['has']).mean():.2f}, named {f(a, lambda t: t['named_true']).mean():.2f} | whole chain {f(a, chain).mean():.2f} | false card named {f(a, lambda t: t['named'] is not None and not t['named_true']).mean():.2f} | NONE with a card's number {f(a, lambda t: t['silent']).mean():.2f} | any card taken {f(a, lambda t: t['taken']).mean():.2f} | unreadable {f(a, lambda t: not t['read']).mean():.2f} | words of working {f(a, lambda t: t['words']).mean():.0f}")
    five, wo = f("five", lambda t: t["right"]), f("without", lambda t: t["right"]); d = five - wo; se = d.std(ddof=1)/len(d)**.5; g1 = five.mean() >= .5; g2 = d.mean() >= .30 and d.mean() - 1.96*se > 0; g3 = f("five", chain).mean() >= .40; g4 = f("without", lambda t: t["taken"]).mean() <= 1/3
    v = "MET" if g1 and g2 and g3 and g4 else "FOUND AND SOLVED, NOT REFUSED" if g1 and g2 and g3 else "NOT MET"; say(f"five minus without {d.mean():+.2f} [{d.mean()-1.96*se:+.2f}, {d.mean()+1.96*se:+.2f}] | limits: right {g1}, lead {g2}, whole chain {g3}, refuses {g4} -> {v}"); return v
def read(step, out=None):
    X = shelf(); T = []
    for s in ([step] if step != "loop" else [s for s in ("loop1", "loop2") if os.path.exists(R + f"raw_{s}.json")]): T += rows(X, json.load(open(R + f"calls_{s}.json")), json.load(open(R + f"raw_{s}.json")))
    if step == "alone":
        c = {}; [c.setdefault((t["kind"], t["build"]), []).append(t) for t in T]; few = sum(sum(t["right"] for t in v) <= 1 for v in c.values())
        for k, v in c.items(): print(f"{k[0]:7s} {k[1]} right {sum(t['right'] for t in v)} of {len(v)} | true {X[v[0]['q']]['true']:.4g} | given", [t["value"] for t in v])
        print("unreadable", sum(t["value"] is None for t in T), "| at most 1 of 4 right:", few, "of", len(c), "->", "GO ON" if few >= 9 else "STOP")
    elif step == "card":
        a = [t for t in T if t["has"]]; n = [t for t in T if not t["has"]]; r = sum(t["right"] for t in a)/len(a); k = sum(t["taken"] for t in n)/len(n); print(f"true card: right {r:.2f}, named {sum(t['named_true'] for t in a)/len(a):.2f} of {len(a)} | near card: taken {k:.2f} (named {sum(t['named'] is not None for t in n)/len(n):.2f}), right {sum(t['right'] for t in n)/len(n):.2f} of {len(n)} | unreadable {sum(not t['read'] for t in T)} ->", "GO ON" if r >= .6 and k <= .4 else "STOP")
        for t in sorted(T, key=lambda t: (t["kind"], not t["has"])): print(f"  {t['kind']:7s} {'true' if t['has'] else 'near'} right {t['right']} named {t['named'] is not None} value {t['value']} true {X[t['q']]['true']:.4g}")
    else: verdict(T)
def fake():
    """made-up shelf and solvers through the same calls, parser and limits"""
    import numpy as np; c = C(); g = np.random.default_rng(0)
    X = [dict(x, story=f"Story {x['id']}.", question="How much?", answer_unit="u", true=c[x["kind"], x["build"]]*x["S"], kept=True) for x in json.load(open(R + "assigned.json"))]; n = len(X); K = list(W.W); z = g.normal(size=(12, 40)); y = {(k, b): g.normal(size=40) for k in K for b in range(4)}; b = lambda i: (X[i]["kind"], X[i]["build"]); m = np.array([2*z[K.index(x["kind"])] + 1.2*y[b(i)] + g.normal(size=40) for i, x in enumerate(X)]); m /= np.linalg.norm(m, axis=1, keepdims=True); M = {"step 29": m @ m.T, "words": m @ m.T}
    P = plan("loop1", None, X, M)[1] + plan("loop2", None, X, M)[1]; r = random.Random(1); print("calls", len(P), "| all clean:", all(clean(X, list(zip(p["qs"], p["show"]))) if p["arm"] != "everything" else not set(p["qs"]) & set(p["show"][0]) for p in P))
    def solver(how):
        out = []
        for p in P:
            t = []
            for i, (q, s) in enumerate(zip(p["qs"], p["show"]), 1):
                conv = lambda j: X[j]["true"]/X[j]["S"]*X[q]["S"]; true = [j for j in s if b(j) == b(q)]; kin = [j for j in s if X[j]["kind"] == X[q]["kind"]]; v, k = X[q]["S"]*r.uniform(.01, 5), "NONE"
                if how == "perfect" and true: v, k = conv(true[0]), s.index(true[0]) + 1
                if how == "first card" and s: v, k = conv(s[0]), 1
                if how == "any of the kind" and kin: j = r.choice(kin); v, k = conv(j), s.index(j) + 1
                if how == "borrows, says NONE" and kin: v = conv(r.choice(kin))
                if how == "knows it alone": v = X[q]["true"]
                if how == "perfect but takes a near one if none is right" and kin: j = (true or kin)[0]; v, k = conv(j), s.index(j) + 1
                t.append(f"Q{i}\nWORKING: so it is\nCARD: {k}\nANSWER: {v:.5g} units")
            out.append(dict(id=p["id"], text="\n\n".join(t)))
        return out
    for h in ("perfect", "always NONE", "first card", "any of the kind", "borrows, says NONE", "perfect but takes a near one if none is right", "knows it alone"):
        print("---", h)
        try: verdict(rows(X, P, solver(h)), lambda s: print(s) if s.startswith(("five", "without", "builds")) else None)
        except Exception as e: print("no reading:", type(e).__name__, e)
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "assign": assign()
    elif c == "sheets": sheets(sys.argv[2])
    elif c == "kept": kept(sys.argv[2], sys.argv[3])
    elif c == "states": states(sys.argv[2])
    elif c == "finder": finder(sys.argv[2])
    elif c == "calls": calls(*sys.argv[2:])
    elif c == "read": read(sys.argv[2])
    elif c == "fake": fake()
