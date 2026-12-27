"""RATE1: how often do two notes from different fields tell the same rule, when nobody wrote them for each other?  Registration: research/preregistrations/RATE1.md
python3 -B rate1.py fields | write | read | judge  > script for the Workflow tool        take NAME OUTPUT_FILE        /usr/bin/python3 rate1.py states        python3 -B rate1.py pool | score"""
import json, os, re, sys, random, itertools as it
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", d) for d in ("reader", "hole", "inner", "known")]; R = os.path.join(H, "..", "..", "results", ""); O = R + "RATE1/"; ST = "/private/tmp/claude-501/s/723110316957/scratchpad/blind1/rate1.npy"
J = lambda f: json.load(open(O + f + ".json")); BAN = re.compile("time|clock|calendar|game|chess|puzzle|geometr|record|archiv|text|symmetr|matri|algebra", re.I)
def dump(x, f): json.dump(x, open(O + f + ".json", "w"), ensure_ascii=False, indent=0)
FIELDS = "List 330 very different fields of human activity, nature and technique: trades, crafts, sports, kinds of cooking, medicine, farming, law, animals, plants, machines, music, transport, customs, money, building, science and so on, as mixed as possible, no two alike. Two to five words each, no explanation, one a line, no numbers, nothing else. Do not use any tool; think for yourself."
KIND = {"free": "that tells ONE exact rule by which something in that field really runs: what is done, or what happens, in which case.",
        "mechanism": "that tells ONE exact rule by which something in that field really works or is decided: what happens to whom or to what, in which case, and what does not happen instead. Not a recipe and not a piece of handiwork, but the rule behind something."}
WRITE = """Below are 60 fields. For each write one short note of 50 to 80 words %s Tell it so exactly that somebody could act on it without deciding anything himself. Take rules that are really in use, and choose freely; the 60 rules should differ as much as possible in what is done. Plain words, no headline, no names of persons. Do not use any tool; think for yourself.

FIELDS
%s

Answer with one line for each field and nothing else, in this form: number | note
"""
SAME = """- SAME: with the actors and things exchanged, the same thing is done or happens in the corresponding case. Somebody who knew only one of the two notes, and the other field with a gap at this place, could write down the deciding clause of the other rule.
- PART: a piece is the same, but the deciding clause is missing or different.
- NONE: neither. A shared word, a shared topic or a vague likeness (both are careful, both wait, both go step by step) is NONE."""
READ = """Below are short notes from very different fields. Find all pairs of notes that work by the same rule although they speak of different things. Be strict:
""" + SAME + """
There may be hardly any such pairs or a good many; no number is expected. Read every note against all others, not only against its neighbours. If three notes share a rule, give all three pairs. Do not use any tool; think for yourself.

NOTES
%s

Answer with one line for each pair that is SAME and nothing else, in this form: note number | note number | the shared rule in at most 15 words that belong to neither field
"""
JUDGE = """Below are pairs of short notes, each pair from two fields. For each pair say whether the two notes work by the same rule, only with other actors. Be strict:
""" + SAME + """
Most pairs may be NONE; no number is expected. Do not use any tool; think for yourself.

%s

Answer with one line for each pair and nothing else, in this form: pair number | SAME or PART or NONE | at most 12 words why
"""
def wf(name, desc, P):
    """P: (label, model, prompt)"""
    print("export const meta = " + json.dumps(dict(name=name, description=desc, phases=[dict(title="Ask")])) + "\nconst P = " + json.dumps(P, ensure_ascii=False) + "\nconst out = []; let next = 0\nawait parallel(Array.from({ length: 4 }, () => async () => { while (next < P.length) { const [l, m, p] = P[next++]; let a = null; try { a = await agent(p, { label: l, phase: 'Ask', model: m, agentType: 'Explore' }) } catch (e) { a = null } out.push({ id: l, answer: a }) } }))\nreturn out")
def fields(): wf("name-fields", "A small model lists fields of activity", [("fields", "haiku", FIELDS)])
def take(name, f):
    d = json.JSONDecoder(); t = open(f).read()
    for m in re.finditer(r"[\[{]", t):
        try: x, _ = d.raw_decode(t[m.start():])
        except ValueError: continue
        x = x["result"] if isinstance(x, dict) and "result" in x else x
        if isinstance(x, list) and x and isinstance(x[0], dict) and "answer" in x[0]: dump(x, name); print(name, [(y["id"], len(y["answer"] or "")) for y in x]); return
    raise SystemExit("nothing found")
def lots():
    F = list(dict.fromkeys(q for q in (re.sub(r"^[-*\d.\s]+", "", x).strip().lower() for x in J("fields")[0]["answer"].split("\n")) if q and len(q) < 60 and not BAN.search(q))); r = random.Random("rate1 fields"); assert len(F) >= 240, len(F); r.shuffle(F); return {c: F[60*i:60*i + 60] for i, c in enumerate(it.product(KIND, ("sonnet", "opus")))}
def write(): wf("short-notes", "Four writers write short notes on fields drawn by lot", [("%s %s" % c, c[1], WRITE % (KIND[c[0]], "\n".join(f"{i}. {f}" for i, f in enumerate(L, 1)))) for c, L in lots().items()])
def notes():
    """240 blind notes, 8 planted pairs of the same rule and 4 sisters of them (HOLE1), in an order by lot"""
    L = lots(); A = {x["id"]: x["answer"] for x in J("written")}; I = []
    for c, F in L.items():
        for m in re.finditer(r"^\W*(\d+)\W*\|\s*(.+)$", A["%s %s" % c], re.M):
            if 1 <= int(m[1]) <= 60: I.append(dict(sort="blind", arm=c[0], writer=c[1], field=F[int(m[1]) - 1], text=m[2].strip()))
    far, near = ([x for x in json.load(open(R + f"HOLE1/{f}.json"))] for f in ("far", "notes")); r = random.Random("rate1 plants"); K = r.sample(sorted({x["kind"] for x in far}), 8)
    for n, k in enumerate(K):
        V = [x for x in far if x["kind"] == k]; r.shuffle(V); I.append(dict(sort="plant", kind=k, version=V[0]["version"], side="far", field="p", text=V[0]["text"])); I.append(dict(sort="plant", kind=k, version=V[0]["version"], side="near", field="q", text=next(x["text"] for x in near if (x["kind"], x["version"]) == (k, V[0]["version"]))))
        if n < 4: I.append(dict(sort="sister", kind=k, version=V[1]["version"], side="far", field="s", text=V[1]["text"]))
    r.shuffle(I); return I
def read():
    I = notes(); dump(I, "notes"); t = "\n".join(f"[{i}] {x['text']}" for i, x in enumerate(I)); sys.stderr.write(f"notes {len(I)} blind {sum(x['sort'] == 'blind' for x in I)}\n"); wf("same-rule-pairs", "Two readers look for notes that work by the same rule", [("reader sonnet", "sonnet", READ % t), ("reader opus", "opus", READ % t)])
def states():
    import inner2 as Q; from nb import load; import numpy as np; m, t, c = load(); T = [x["text"] for x in J("notes")]; ids = [[c["bos_token_id"]] + t.encode(s, add_special_tokens=False).ids for s in T]; A = np.zeros((len(T), 2, c["hidden_size"]), np.float32); o = sorted(range(len(T)), key=lambda i: len(ids[i]))
    for g in (o[i:i + 6] for i in range(0, len(o), 6)): A[g] = Q.batch(m, [ids[j] for j in g], (0, 29))
    assert np.isfinite(A).all() and (np.abs(A).sum((1, 2)) > 0).all(); np.save(ST, A); print(A.shape, "tokens", sum(map(len, ids)))
def sims():
    import numpy as np; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer; I = J("notes"); A = np.load(ST).astype(float); n = lambda a: a/np.linalg.norm(a, axis=1, keepdims=True)
    def sq(a): M = n(a) @ n(a).T; np.fill_diagonal(M, np.nan); g = np.nanmean(M, 1); return M - g[:, None] - g[None] + np.nanmean(M)
    z = lambda a: (a - a.mean(0))/(a.std(0) + 1e-6); return {"step 29": sq(z(A[:, 1])), "words": sq(TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit_transform([x["text"] for x in I]).toarray()), "step 0": sq(z(A[:, 0]))}
def blind(): I = J("notes"); return [(a, b) for a, b in it.combinations([i for i, x in enumerate(I) if x["sort"] == "blind"], 2)]
def found():
    o = {}
    for x in J("read"): o[x["id"]] = {tuple(sorted((int(m[1]), int(m[2])))) for m in re.finditer(r"^\W*(\d+)\W*\|\W*(\d+)\W*\|", x["answer"], re.M) if m[1] != m[2]}
    return o
def controls():
    I = J("notes"); g = lambda s: [i for i, x in enumerate(I) if x["sort"] in s]; P = [(a, b) for a, b in it.combinations(g(("plant", "sister")), 2) if I[a]["kind"] == I[b]["kind"]]; return [p for p in P if I[p[0]]["version"] == I[p[1]]["version"]], [p for p in P if I[p[0]]["version"] != I[p[1]]["version"]]
def pool():
    B = blind(); S = sims(); F = found(); r = random.Random("rate1 pool"); G = {f: sorted(B, key=lambda p: -M[p])[:40] for f, M in S.items()}; G["lot"] = r.sample(B, 40); bs = set(B); G["readers"] = sorted(p for p in set().union(*F.values()) if p in bs); same, half = controls(); G["planted"], G["sisters"] = same, half
    P = sorted({p for v in G.values() for p in v}); r.shuffle(P); dump(dict(groups=G, pairs=P), "pool"); print({k: len(v) for k, v in G.items()}, "pairs to judge", len(P), "| readers", {k: len(v) for k, v in F.items()}, "planted found by readers", {k: sum(p in v for p in same) for k, v in F.items()})
def judge():
    I, P = J("notes"), J("pool")["pairs"]; h = [range(0, len(P), 2), range(1, len(P), 2)]; wf("judge-pairs", "Two judges say whether pairs of notes work by the same rule", [(f"{m} {i}", m, JUDGE % "\n\n".join(f"PAIR {q}\nA: {I[P[q][0]]['text']}\nB: {I[P[q][1]]['text']}" for q in h[i])) for m in ("sonnet", "opus") for i in (0, 1)])
def score():
    import numpy as np; I = J("notes"); D = J("pool"); P = [tuple(p) for p in D["pairs"]]; G = {k: [tuple(p) for p in v] for k, v in D["groups"].items()}; V = {m: {P[int(q[1])]: q[2] for x in J("judged") if x["id"].startswith(m) for q in re.finditer(r"^\W*(?:PAIR\s*)?(\d+)\W*\|\W*(SAME|PART|NONE)\b", x["answer"], re.M)} for m in ("sonnet", "opus")}; both = lambda p: all(V[m].get(p) == "SAME" for m in V)
    print("judged", {m: len(v) for m, v in V.items()}, "of", len(P), "| the judges agree on SAME or not in", sum((V["sonnet"].get(p) == "SAME") == (V["opus"].get(p) == "SAME") for p in P)); 
    for k, v in G.items(): print(f"  {k:9s} {len(v):4d} pairs: SAME by both {sum(map(both, v))}, by sonnet {sum(V['sonnet'].get(p) == 'SAME' for p in v)}, by opus {sum(V['opus'].get(p) == 'SAME' for p in v)}, PART or more by both {sum(all(V[m].get(p) in ('SAME', 'PART') for m in V) for p in v)}")
    ok = sum(map(both, G["planted"])) >= 6 and sum(map(both, G["lot"])) <= 1; print("controls", "hold" if ok else "DO NOT HOLD: nothing is read")
    B = blind(); bs = set(B); C = [p for p in P if p in bs and both(p)]; k = len(C); F = found(); same = G["planted"]; rec = np.mean([any(p in v for v in F.values()) for p in same]); print(f"\nSAME by both among {len(B)} pairs of blind notes: {k}, one in {len(B)/k if k else float('inf'):.0f}; planted pairs found by a reader {rec:.2f}; notes with a partner {len({i for p in C for i in p})} of {len(B) and len({i for p in B for i in p})}")
    if ok: print("LABEL rate:", "THICK" if k >= 24 else "THIN" if k >= 6 else "NEARLY EMPTY")
    for a in KIND: print(f"   both notes of the arm {a}: {sum(I[x]['arm'] == I[y]['arm'] == a for x, y in C)}", end="")
    print("  mixed", sum(I[x]["arm"] != I[y]["arm"] for x, y in C)); [print("  ", p, I[p[0]]["field"], "/", I[p[1]]["field"], "| groups", [g for g, v in G.items() if p in v]) for p in C]
    S = sims(); E = {f: {p: np.mean([M[p] > M[q] for q in B if q != p]) for p in C if p in set(G["readers"])} for f, M in S.items()}; n = len(E["words"]); print(f"\npairs found by readers, SAME by both: {n}; share of other pairs behind them:", {f: round(float(np.mean(list(v.values()))), 3) if n else None for f, v in E.items()}); T = {f: [np.mean([M[p] > M[q] for q in B]) for p in same] for f, M in S.items()}; print("   planted pairs:", {f: round(float(np.mean(v)), 3) for f, v in T.items()})
    if n >= 10:
        d = {p: E["step 29"][p] - E["words"][p] for p in E["words"]}; g = np.random.default_rng(1); N = sorted({i for p in d for i in p}); o = []
        for _ in range(10000): w = np.bincount(g.integers(0, len(N), len(N)), minlength=len(N)); c = {i: w[j] for j, i in enumerate(N)}; q = np.array([c[a]*c[b] for a, b in d]); o.append((q*np.array(list(d.values()))).sum()/q.sum() if q.sum() else np.nan)
        lo, hi = np.nanquantile(o, [.025, .975]); m = np.mean(list(d.values())); print(f"LABEL finder: step 29 less words {m:+.3f} [{lo:+.3f}, {hi:+.3f}] ->", "BEYOND WORDS" if lo > 0 and m >= .05 else "NOT BETTER" if hi < .05 else "NOT SETTLED")
    else: print("LABEL finder: none, fewer than 10 pairs")
if __name__ == "__main__": a = sys.argv[1:]; dict(fields=fields, write=write, read=read, states=states, pool=pool, judge=judge, score=score, take=take)[a[0]](*a[1:])
