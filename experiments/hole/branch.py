"""HOLE1, the branches (research/preregistrations/HOLE1.md): cases where no rule of the first list fits, seven arms, coder, machine, verdict.
python3 branch.py morelists | keeplists WFDIR | code1 | cases | calls | take WFDIR.. | state | code2 | keepcode NAME WFDIR.. | read | fake      (programs are run by: loop.py run NAME)"""
import json, os, random, re, sys, glob, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "shelf")]; import hole1 as h, loop as L, power as W; from way1 import frame
R, S, F, V = h.R, h.S, h.F, h.V; J = lambda n: json.load(open(R + n + ".json")); ARMS = ("again", "own", "inner", "lot", "words", "near", "untrue"); flat = lambda t: " ".join(t.split())
def dump(o, n): json.dump(o, open(R + n + ".json", "w"), ensure_ascii=False, indent=0)
def quiet(js): return js.replace("return out\n", "return out.map(o => [o.id, o.answer ? 1 : 0])\n")
def back(*wf):
    """prompt, answer (text or structured), written and read tokens, other tools, project text, out of the transcripts"""
    o = []
    for t in sorted(q for w in wf for q in glob.glob(w + "/agent-*.jsonl")):
        D = [json.loads(l) for l in open(t)]; u = flat(" ".join(c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict)) for c in (d["message"].get("content") or "" for d in D if d.get("type") == "user"))); m, inn, use, txt = {}, [], [], []
        for d in D:
            if d.get("type") == "assistant": g = d["message"]; v = g["usage"]; m[g["id"]] = max(m.get(g["id"], 0), v["output_tokens"]); inn.append(v["input_tokens"] + v.get("cache_read_input_tokens", 0) + v.get("cache_creation_input_tokens", 0)); use += [q for q in g["content"] if q["type"] == "tool_use"]; txt += [q["text"] for q in g["content"] if q["type"] == "text" and q["text"].strip()]
        so = [q["input"] for q in use if q["name"] == "StructuredOutput"]; hb = [q["input"].get("message") for q in use if q["name"] == "SubagentHandback"]
        o.append(dict(user=u, answer=(so or hb or txt or [None])[-1], tokens=sum(m.values()), read=inn[0] if inn else 0, tools=[q["name"] for q in use if q["name"] not in ("SubagentHandback", "StructuredOutput")], frame=frame(D)))
    return o
def rules(t, n):
    t = re.sub(r"[`\"']\s*\}\)\s*$", "", re.sub(r"^\s*SubagentHandback\(\{message:\s*[`\"']", "", t or ""))
    g = {int(m[1]): m[2] for m in re.finditer(r"(?ms)^\W*(?:D(?:ESCRIPTION)?)?\s*(\d+)\W*?$(.*?)(?=^\W*(?:D(?:ESCRIPTION)?)?\s*\d+\W*?$|\Z)", t or "")}; return [[m[1].strip() for m in re.finditer(r"(?m)^\s*\**\d+[.)]\**\s*(.+)$", g.get(i, ""))][:6] for i in range(1, n + 1)], [(re.search(r"LINKS\W*?:(.*)", g.get(i, "")) or ["", ""])[1].strip() for i in range(1, n + 1)]
def morelists():
    r = random.Random("hole1 more lists"); P = []
    for d in (3, 4, 5):
        K = r.sample(sorted(F), 12)
        for g in (0, 1): ks = K[6*g:6*g+6]; P.append(dict(id=f"list_{d}_{g}", kinds=ks, prompt=h.LIST.replace("COUNT", "6") + "\n\n".join(f"DESCRIPTION {i}: {h.holed(k)}" for i, k in enumerate(ks, 1))))
    dump(P, "listing2_calls"); open(S + "listing2.js", "w").write(quiet(h.ask("name-possible-rules", "A small model names rules that might hold in short descriptions", [(p["id"], p["prompt"]) for p in P], "haiku", extra=", effort: 'medium'")))
def match(P, B): return [(next(p for p in P if flat(p["prompt"]) in b["user"]), b) for b in B]
def keeplists(*wf):
    o = [];
    for p, b in match(J("listing2_calls"), back(*wf)): assert not b["tools"] and not b["frame"]; o += [dict(id=p["id"], draw=int(p["id"].split("_")[1]), kind=k, rules=q, tokens=b["tokens"]/6) for k, q in zip(p["kinds"], rules(b["answer"], 6)[0])]
    dump(o, "lists2"); print(len(o), "lists, rules", sorted(len(x["rules"]) for x in o))
def coders(name, items, seed, size=24):
    """as loop.coder, but any number of rules: chunks of one story, two chunks a call, an exact sentence in each and a vague one in every other"""
    r = random.Random(seed); D = {}; C = []
    for x in r.sample(items, len(items)): D.setdefault(x["kind"], []).append(x)
    for k, v in D.items():
        m = -(-len(v)//size); C += [(k, v[i::m]) for i in range(m)]
    r.shuffle(C); P, key = [], {}; n = 0
    while C:
        a = C.pop(); b = next((c for c in C if c[0] != a[0]), None); C = [c for c in C if c is not b]; g = f"code_{len(P)}"; key[g] = []; t = L.CODER; tot = 0
        for i, (k, v) in enumerate([a] + ([b] if b else []), 1):
            q = v + [dict(key=f"exact {k} {w} {g}", kind=k, text=h.st()[k]["rules"][w]) for w in [r.choice(V[k])]] + ([dict(key=f"vague {k} {g}", kind=k, text=L.VAGUE[k])] if i == 1 else []); r.shuffle(q); items = items + [x for x in q if x not in v]; key[g].append([x["key"] for x in q]); tot += len(q); t += f"DESCRIPTION {i}: {h.holed(k)}\nPROGRAM {i}:\n{L.B.T[k]}\nRULES {i}:\n" + "\n".join(f"{j}. {x['text']}" for j, x in enumerate(q, 1)) + "\n\n"
        P.append(dict(id=g, prompt=t + f"Give one entry for every rule: {tot} entries."))
    dump(dict(items=items, key=key), name + "_key"); dump(P, name + "_calls"); half = -(-len(P)//(1 if len(P) <= 20 else 3))
    for j in range(0, len(P), half): open(S + f"{name}_{j//half}.js", "w").write(quiet(h.ask("rules-to-programs", "Readers turn worded rules into short programs", [(p["id"], p["prompt"]) for p in P[j:j+half]], "sonnet", L.SCHEMA)))
    print(len(items), "rules,", len(P), "calls in", -(-len(P)//half), "scripts")
def keepcode(name, *wf):
    q = J(name + "_key"); I = {x["key"]: x for x in q["items"]}; o = {}; tok = 0; bad = []
    for p, b in match(J(name + "_calls"), back(*wf)):
        tok += b["tokens"]
        if b["tools"] or b["frame"] or not isinstance(b["answer"], dict): bad.append((p["id"], b["tools"], b["frame"])); continue
        for x in b["answer"]["rules"]:
            try: k = q["key"][p["id"]][x["description"] - 1][x["rule"] - 1]
            except IndexError: bad.append((p["id"], x)); continue
            o[k] = dict(I[k], status=x["status"], missing=x.get("missing", ""), code=L.whole(I[k]["kind"], x) if x["status"] == "PROGRAM" else "")
    dump(o, name); dump(dict(written=tok, rules=len(I)), name + "_cost"); print("rules", len(I), "answered", len(o), "| written by the coder in all", tok, "| void or odd", bad[:5], "| not answered", sorted({g for g in q["key"] for z in q["key"][g] for k in z if k not in o}))
def control(D):
    e = [k for k in D if k.startswith("exact")]; ok = 0; Q = h.st()
    for k in e: x = D[k]; kind = x["kind"]; v = next(w for w in V[kind] if Q[kind]["rules"][w] == x["text"]); ok += all(L.value(x, w) is not None and abs(L.value(x, w)/h.true(kind, v, s) - 1) < .015 for w, s in ((0, "observed"), (1, "asked")))
    z = [k for k in D if k.startswith("vague")]; print(f"coder controls inside the run: exact {ok} of {len(e)}, vague refused {sum(D[k]['status'] == 'NOT DETERMINED' for k in z)} of {len(z)}")
def code1(): coders("code1", [dict(key=f"list {x['draw']} {x['kind']} {n}", kind=x["kind"], text=t) for x in J("lists") + J("lists2") for n, t in enumerate(x["rules"], 1)] + [dict(key=f"exact {k} {v}", kind=k, text=h.st()[k]["rules"][v]) for k in F for v in V[k]] + [dict(key=f"vague {k}", kind=k, text=L.VAGUE[k]) for k in F], "code1")
def firsts(): D = J("code1"); return {(d, k): [D[q] for q in (f"list {d} {k} {n}" for n in range(1, 7)) if q in D] for d in range(6) for k in F if f"list {d} {k} 1" in D}
def cases():
    control(J("code1"))
    o = {(d, k, v): L.settle(q, k, v)[0] for (d, k), q in firsts().items() for v in V[k]}; n = lambda w: sum(x == w for x in o.values()); C = [dict(draw=d, kind=k, version=v) for (d, k, v), x in o.items() if x == "nothing fits"]; dump(C, "cases"); print(f"first lists {len(o)} questions: solved {n('solved')}, wrong {n('wrong')}, nothing fits {n('nothing fits')}; cases by kind", {k: sum(c["kind"] == k for c in C) for k in F}); print("cases by draw", {d: sum(c["draw"] == d for c in C) for d in range(6)}, "different versions", len({(c["kind"], c["version"]) for c in C}))
HEAD = """Below are COUNT separate descriptions. They have nothing to do with each other. In each of them one rule is not known, but the result that was observed is. After each description come rules that were tried already: each was run as a program, and none gives the observed result. ADDWrite down up to six NEW rules that might hold at the unknown place, the likeliest first. They should differ from the tried ones in what is done, not only in wording. State each so exactly that somebody could act on it without deciding anything himself; where a rule needs a time, a share or a number, give it. You need not work out any results: your rules will be run as programs. Do not use any tool, program, file or adviser; think for yourself.

Answer in exactly this form, nothing else:
D<number of the description>
LINE1. <rule in one sentence>
2. ...

"""
NOTES = "With each description come six notes on how other things run, in other fields. In one of them something may be done that is also done at the unknown place here, or in none of them. Use whatever helps you, and leave the rest. "
OWN = "For each description first think of three things from quite different fields in which something is built alike at the unknown place, and of what is done there; name them in one line. Then carry over what might hold here too. "
def gave(x):
    y = L.value(x, 0); return f"gives {h.fig(y)}" if y is not None else "leaves something open: " + x["missing"] if x["status"] == "NOT DETERMINED" else "cannot be carried out here"
def first6(c, arm):
    """the six notes of a case that do not depend on chance (order as found)"""
    far = arm in ("inner", "words"); N = J("far" if far else "notes"); o = J(("far" if far else "notes") + "_orders")["words" if arm == "words" else "step 29"][c["kind"]]
    if arm == "untrue": o = [j for j in o if (N[j]["kind"], N[j]["version"]) != (c["kind"], c["version"])]
    return o[:6]
def ownnote(c, arm): N = J("far" if arm in ("inner", "lot", "words") else "notes"); return next(j for j, n in enumerate(N) if (n["kind"], n["version"]) == (c["kind"], c["version"]))
def calls():
    """two cases share a call only if they are of different kinds and neither one's own note lies among the six of the other, in any arm"""
    r = random.Random("hole1 branches"); C = J("cases"); T = firsts(); P = []; N = {f: J(f) for f in ("far", "notes")}
    for b, (D, arms) in enumerate((((0, 1, 2), ARMS), ((3, 4, 5), ARMS[:5]))):
        I = [i for i, c in enumerate(C) if c["draw"] in D]; det = [a for a in arms if a in ("inner", "words", "near", "untrue")]; six = {(i, a): set(first6(C[i], a)) for i in I for a in det}; own = {(i, a): ownnote(C[i], a) for i in I for a in det}
        ok = {(i, j) for i in I for j in I if C[i]["kind"] != C[j]["kind"] and all(own[i, a] not in six[j, a] and own[j, a] not in six[i, a] for a in det)}; best = None
        for _ in range(3000):
            G = []
            for i in r.sample(I, len(I)):
                g = next((g for g in G if len(g) < 4 and all((i, j) in ok for j in g)), None); (G.append([i]) if g is None else g.append(i))
            if best is None or len(G) < len(best): best = G
        for n, g in enumerate(best):
            for arm in r.sample(arms, len(arms)):
                t = HEAD.replace("COUNT", str(len(g))).replace("ADD", OWN if arm == "own" else NOTES if arm not in ("again",) else "").replace("LINE", "LINKS: <three things and their fields, a few words each>\n" if arm == "own" else ""); sh = []
                for m, i in enumerate(g, 1):
                    c = C[i]; k = c["kind"]; mates = {ownnote(C[j], "lot") for j in g if j != i}; q = [] if arm in ("again", "own") else r.sample([j for j in range(len(N["far"])) if j not in mates], 6) if arm == "lot" else r.sample(first6(c, arm), 6); sh.append(q); t += f"DESCRIPTION {m}: {h.holed(k)} {h.st()[k]['observed'].replace('{NUMBER}', h.fig(h.true(k, c['version'], 'observed')))}\nTRIED ALREADY:\n" + "\n".join(f"- {x['text']} ({gave(x)})" for x in T[c["draw"], k]) + ("\nNOTES:\n" + "\n".join(f"* {N['far' if arm in ('inner', 'lot', 'words') else 'notes'][j]['text']}" for j in q) if q else "") + "\n\n"
                P.append(dict(id=f"{arm}_{b}_{n}", arm=arm, part=n % 3, cases=g, shelf=sh, prompt=t.strip()))
    dump(P, "calls"); print(len(P), "calls,", sum(len(p["cases"]) for p in P), "answers; stories a call", sorted(len(p["cases"]) for p in P if p["arm"] == "again"), "; words of a call", {a: int(np.mean([len(p["prompt"].split()) for p in P if p["arm"] == a])) for a in ARMS})
    for a in ARMS[2:]: q = [(ownnote(C[c], a) in s, any(ownnote(C[c], a) in t for t in p["shelf"])) for p in P if p["arm"] == a for c, s in zip(p["cases"], p["shelf"])]; print(f"{a}: own note among its six {sum(x for x, _ in q)} of {len(q)}, anywhere in the call {sum(y for _, y in q)}"); assert all(x == y for x, y in q) and (a != "untrue" or not any(y for _, y in q))
    scripts()
def scripts(name="branch", ids=None):
    """the calls of calls.json in script files of less than 480,000 bytes, in the order of the file (all arms of one group stand together)"""
    P = [p for p in J("calls") if ids is None or p["id"] in ids]; part = [[]]
    for p in P:
        if sum(len(json.dumps(q)) for q in part[-1]) + len(json.dumps(p["prompt"])) > 440000: part.append([])
        part[-1].append(p)
    for i, z in enumerate(part): open(S + f"{name}_{i}.js", "w").write(quiet(h.ask("name-new-rules", "A small model names new rules for short descriptions", [(p["id"], p["prompt"]) for p in z], "haiku", extra=", effort: 'medium'"))); print(f"{name}_{i}.js", len(z), "calls", os.path.getsize(S + f"{name}_{i}.js"), "bytes")
usable = lambda x: bool(x["answer"]) and not x["tools"] and not x["frame"]
def take(*wf):
    P = J("calls"); old = {x["id"]: x for x in J("raw")} if os.path.exists(R + "raw.json") else {}
    for p, b in match(P, back(*wf)):
        o = old.get(p["id"]); b.pop("user")
        if o: assert not usable(o), "a good answer is never replaced"; dump((J("raw_void") if os.path.exists(R + "raw_void.json") else []) + [o], "raw_void"); b["again"] = True
        old[p["id"]] = dict(id=p["id"], **b)
    dump(list(old.values()), "raw"); state()
def state():
    P = {p["id"]: p for p in J("calls")}; X = J("raw"); n = [len(q) for x in X if usable(x) for q in rules(x["answer"], len(P[x["id"]]["cases"]))[0]]; print(len(X), "of", len(P), "calls; void", [x["id"] for x in X if not usable(x)], "| rules in an answer", {i: n.count(i) for i in sorted(set(n))}, "| written in all", sum(x["tokens"] for x in X))
def code2():
    P = {p["id"]: p for p in J("calls")}; coders("code2", [dict(key=f"{x['id']}|{i}|{n}", kind=J("cases")[c]["kind"], text=t) for x in J("raw") if usable(x) for i, (c, q) in enumerate(zip(P[x["id"]]["cases"], rules(x["answer"], len(P[x["id"]]["cases"]))[0])) for n, t in enumerate(q, 1)], "code2")
def table(P, C, D, ok):
    """case, arm -> solved / wrong / nothing fits"""
    o = {}; by = {}
    for q, x in D.items():
        if "|" in q: a, i, n = q.split("|"); by.setdefault((a, int(i)), []).append((int(n), x))
    for p in P:
        if p["id"] in ok:
            for i, c in enumerate(p["cases"]): o[c, p["arm"]] = L.settle([x for _, x in sorted(by.get((p["id"], i), []), key=lambda z: z[0])], C[c]["kind"], C[c]["version"])[0]
    return o
def report(C, o, say=print, view=None):
    K = np.array([list(F).index(c["kind"]) for c in C]); f = lambda a, w, I: np.array([o[i, a] == w for i in I], float); full = [i for i in range(len(C)) if all((i, a) in o for a in ARMS[:5])]; sub = [i for i in full if all((i, a) in o for a in ARMS)]; s = lambda v: f"{v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]"
    for I, A in ((full, ARMS[:5]), (sub, ARMS)):
        say(f"--- {len(I)} cases in {len(set(K[I]))} kinds, draws {sorted({C[i]['draw'] for i in I})}")
        for a in A: g = [i for i in I]; say(f"{a:7s} solved {f(a, 'solved', I).mean():.2f}, wrong {f(a, 'wrong', I).mean():.2f}, nothing fits {f(a, 'nothing fits', I).mean():.2f} | solved by draw", [round(float(np.mean([o[i, a] == 'solved' for i in I if C[i]['draw'] == d])), 2) for d in sorted({C[i]['draw'] for i in I})])
    for a, b in (("inner", "again"), ("inner", "lot"), ("inner", "words"), ("own", "again"), ("lot", "again")): say(f"{a} less {b}, solved: {s(W.ci(f(a, 'solved', full) - f(b, 'solved', full), K[full]))}")
    w = lambda I: W.verdict(f("again", "solved", I), f("inner", "solved", I), f("lot", "solved", I), K[I]); v = w(full); say("-> question 2, the whole loop: " + v)
    if view:
        for name, I in (("own far note among the six", [i for i in full if view[i]]), ("own far note not among them", [i for i in full if not view[i]])): say(f"{name} ({len(I)} cases, {len(set(K[I]))} kinds): solved " + ", ".join(f"{a} {f(a, 'solved', I).mean():.2f}" for a in ARMS[:5]) + f"; inner less again {s(W.ci(f('inner', 'solved', I) - f('again', 'solved', I), K[I]))}, inner less lot {s(W.ci(f('inner', 'solved', I) - f('lot', 'solved', I), K[I]))}"); say(f"   -> question 1, a far relative in view: {w(I)}" if view[I[0]] else "")
    if sub: e = W.ci(f("untrue", "wrong", sub) - f("again", "wrong", sub), K[sub]); u = W.ci(f("near", "solved", sub) - f("again", "solved", sub), K[sub]); x = W.ci(f("untrue", "solved", sub) - f("again", "solved", sub), K[sub]); say(f"near without the true one less again, solved: {s(x)} -> {'CROWDS OUT' if x[0] <= -.10 and x[2] < 0 else 'no crowding out shown'}"); say(f"near less again, solved: {s(u)}; near without the true one less again, wrong: {s(e)} -> {'MISLEADS' if e[0] >= .10 and e[1] > 0 else 'HARMLESS' if e[2] < .10 else 'NOT SETTLED'}")
    return v
def read():
    P, C, D, X = J("calls"), J("cases"), J("code2"), {x["id"]: x for x in J("raw") if usable(x)}; control(D); o = table(P, C, D, set(X)); view = {c: ownnote(C[c], "inner") in s for p in P if p["arm"] == "inner" for c, s in zip(p["cases"], p["shelf"])}; report(C, o, view=view); cost = J("code2_cost"); per = cost["written"]/cost["rules"]; dump([dict(case=i, arm=a, out=w) for (i, a), w in o.items()], "outcomes")
    k = np.polyfit([len(p["prompt"].split()) for p in P if p["id"] in X], [X[p["id"]]["read"] for p in P if p["id"] in X], 1)[1]
    for a in ARMS: q = [p for p in P if p["arm"] == a and p["id"] in X]; n = sum(len(p["cases"]) for p in q); w = sum(X[p["id"]]["tokens"] for p in q)/n; rd = sum(X[p["id"]]["read"] - k for p in q)/n; nr = sum(q2.startswith(a + "_") for q2 in D if "|" in q2)/n; ran = sum(q2.startswith(a + "_") and D[q2]["status"] == "PROGRAM" for q2 in D if "|" in q2)/n; w += nr*per; print(f"{a:7s} a case: rules {nr:.1f}, programs tried {ran:.1f}; written (naming and coding) {w:.0f}, read by the namer {rd:.0f}, price {w + .2*rd:.0f}; for each solved case {(w + .2*rd)/max(1e-9, np.mean([o[c, a] == 'solved' for p in q for c in p['cases']])):.0f}")
    N = J("far")
    for a in ("inner", "lot", "words"): z = [(any((N[j]["kind"], N[j]["version"]) == (C[c]["kind"], C[c]["version"]) for j in s), o[c, a] == "solved") for p in P if p["arm"] == a and p["id"] in X for c, s in zip(p["cases"], p["shelf"])]; print(f"{a:6s} its own far note among the six in {np.mean([x for x, _ in z]):.2f}: solved with it {np.mean([y for x, y in z if x] or [0]):.2f}, without {np.mean([y for x, y in z if not x] or [0]):.2f}")
def fake():
    """made-up outcomes through the real table and report: programs of the true version are planted at given rates"""
    g = np.random.default_rng(0); C = [dict(draw=d, kind=k, version=v) for d in range(6) for k in F for v in V[k] if g.random() < .35]; E = J("code0"); P = [dict(id=f"{a}_{d}_{i}", arm=a, draw=d, cases=[i]) for i, c in enumerate(C) for d in [c["draw"]] for a in (ARMS if d < 3 else ARMS[:5])]
    for name, p in {"nothing helps": (.3,)*7, "far idea found and used": (.25, .25, .65, .25, .35, .9, .25), "any far note": (.25, .25, .6, .6, .6, .6, .25)}.items():
        D = {}
        for q in P:
            c = C[q["cases"][0]]; other = [v for v in V[c["kind"]] if v != c["version"]]
            for n in range(1, 7): D[f"{q['id']}|0|{n}"] = E[f"exact {c['kind']} {c['version'] if n == 4 and g.random() < p[ARMS.index(q['arm'])] else other[n % len(other)]}"]
        print("##", name, "->", report(C, table(P, C, D, {q["id"] for q in P}), print if name.startswith("far") else lambda *s: None))
if __name__ == "__main__": c = sys.argv[1]; globals()[c](*sys.argv[2:])
