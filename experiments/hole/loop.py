"""HOLE1, the loop: rules in words -> programs (coder) -> tried on the observed number (machine) -> answer at the later setting.
python3 loop.py code0 | keep NAME TASKOUT | run NAME [WORKERS] | controls | first"""
import json, os, random, re, subprocess, sys, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import hole1 as h; import bench as B; from concurrent.futures import ThreadPoolExecutor
R, S, F, V = h.R, h.S, h.F, h.V
VAGUE = {"row": "The second stage is done in a fixed order that the harbour master once agreed with the boat owners.", "queue": "The customer goes for a walk and tries again some time later, until there is room.", "cut": "The worker breaks the longest part once more and keeps one of the pieces that are short enough.", "merge": "Groups that get along well with each other join first.",
 "news": "The teller stops telling for good after a certain number of such disappointments.", "stock": "Mostly the older loaves are given out, but some of the fresh ones too.", "order": "The dyer hands over a part of what is there and keeps a reserve for the next day.", "land": "The log is moved on a little, so that it no longer lies on the other one.", "walk": "The beetle is put back a few marks in the direction it came from.",
 "fund": "The farmer puts less at risk after a loss and more after a gain.", "tank": "The gardener lets in a part of the new rain, and the rest is lost.", "offers": "The seller goes back to one of the earlier bidders, who now pays somewhat less than before."}
CODER = """Below are descriptions of processes. In each of them one rule is not known. After each description comes a program for the process in which the unknown place is open: ??? marks it. Then come proposed RULES for the unknown place. Turn every rule into a program, exactly as it is worded.

For each rule answer with one of these:
- PROGRAM, if the rule says exactly what to do. Give `lines`: the Python lines that stand in the place of ??? (as if at the left margin, with their own indentation inside; one or more lines). If other lines of the program have to change too, leave `lines` empty and give `whole`: the complete changed function `run(r, c)`. Allowed are plain Python and the modules heapq, math, bisect, itertools, collections and the random generator r; no import, no printing.
- NOT DETERMINED, if somebody acting on the rule would have to decide something for himself that could change the result by more than a hundredth: a time, a share or a number that is not given, an order that is not given, which one of several is meant. Say in `missing` what is left open. Never fill such a gap yourself, even if you think you know what is meant. What makes no difference to the result you may choose freely.
- CONTRADICTION, if the rule cannot be carried out in this process or contradicts the description.

A rule speaks only of the unknown place: words such as "each round", "always" or "after each step" mean every time that place is reached, and that alone is no contradiction. Judge the words of each rule by themselves; do not try to guess which rule is the real one, and do not improve a rule. Do not use any tool, file or adviser.

"""
SCHEMA = dict(type="object", required=["rules"], properties=dict(rules=dict(type="array", items=dict(type="object", required=["description", "rule", "status"], properties=dict(description=dict(type="integer"), rule=dict(type="integer"), status=dict(type="string", enum=["PROGRAM", "NOT DETERMINED", "CONTRADICTION"]), lines=dict(type="string"), whole=dict(type="string"), missing=dict(type="string"))))))
def coder(name, items, per, seed):
    """items: list of dict(key, kind, text); makes calls with `per` descriptions each; no arm, version or number is shown"""
    r = random.Random(seed); D = {}
    for x in r.sample(items, len(items)): D.setdefault(x["kind"], []).append(x)
    K = r.sample(sorted(D), len(D)); P = []; key = {}
    for g in range(0, len(K), per):
        t = CODER; key[f"code_{g//per}"] = []
        for i, k in enumerate(K[g:g+per], 1): key[f"code_{g//per}"].append([x["key"] for x in D[k]]); t += f"DESCRIPTION {i}: {h.holed(k)}\nPROGRAM {i}:\n{B.T[k]}\nRULES {i}:\n" + "\n".join(f"{n}. {x['text']}" for n, x in enumerate(D[k], 1)) + "\n\n"
        P.append((f"code_{g//per}", t + f"Give one entry for every rule: {sum(len(D[k]) for k in K[g:g+per])} entries."))
    json.dump(dict(items=items, key=key), open(R + name + "_key.json", "w"), ensure_ascii=False, indent=0); open(S + name + ".js", "w").write(h.ask("rules-to-programs", "Readers turn worded rules into short programs", P, "sonnet", SCHEMA)); print(len(items), "rules,", len(P), "calls, words", [len(p.split()) for _, p in P])
def code0():
    L = json.load(open(R + "lists.json")); I = [dict(key=f"list {x['draw']} {x['kind']} {n}", kind=x["kind"], text=t) for x in L for n, t in enumerate(x["rules"], 1)]
    I += [dict(key=f"exact {k} {v}", kind=k, text=h.st()[k]["rules"][v]) for k in F for v in V[k]] + [dict(key=f"vague {k}", kind=k, text=VAGUE[k]) for k in F]; coder("code0", I, 2, "code0")
def whole(kind, x):
    """program text from the coder's answer"""
    if x.get("whole", "").strip(): return x["whole"]
    L = x.get("lines", "").strip("\n").split("\n"); m = min((len(l) - len(l.lstrip()) for l in L if l.strip()), default=0); at = next(l for l in B.T[kind].split("\n") if l.strip() == "???"); pad = at[:len(at) - 3]; return B.T[kind].replace(at, "\n".join(pad + l[m:] for l in L))
def keep(name, f):
    z = json.load(open(f)); z = z["result"] if isinstance(z, dict) else z; q = json.load(open(R + name + "_key.json")); I = {x["key"]: x for x in q["items"]}; o = {}
    for a in z:
        for x in a["answer"]["rules"]: k = q["key"][a["id"]][x["description"] - 1][x["rule"] - 1]; o[k] = dict(I[k], status=x["status"], missing=x.get("missing", ""), code=whole(I[k]["kind"], x) if x["status"] == "PROGRAM" else "", changed_more=bool(x.get("whole", "").strip()))
    print("rules", len(I), "answered", len(o), "missing", sorted(set(I) - set(o))[:5]); json.dump(o, open(R + name + ".json", "w"), ensure_ascii=False, indent=0)
SECONDS = 20
def one(code, c, seed, **more):
    try: p = subprocess.run(["nice", "-n", "15", sys.executable, "-I", "-B", os.path.join(H, "bench.py")], input=json.dumps(dict(code=code, c=c, seconds=SECONDS, seed=seed) | more), capture_output=True, text=True, timeout=SECONDS*10 + 30); return json.loads(p.stdout.strip().split("\n")[-1]) if p.stdout.strip() else dict(error="killed: " + p.stderr[-100:])
    except subprocess.TimeoutExpired: return dict(error="does not end")
def run(name, workers=8):
    D = json.load(open(R + name + ".json")); J = [(k, w) for k, x in D.items() if x["status"] == "PROGRAM" for w in (0, 1)]; t = time.time()
    with ThreadPoolExecutor(int(workers)) as e: Z = list(e.map(lambda a: one(D[a[0]]["code"], B.C[D[a[0]]["kind"]][a[1]], f"{name}/{a[0]}/{a[1]}"), J))
    for (k, w), z in zip(J, Z): D[k].setdefault("gives", [None, None])[w] = z
    json.dump(D, open(R + name + ".json", "w"), ensure_ascii=False, indent=0); print(len(J), "runs in", round(time.time() - t), "s; errors:", sum(isinstance(z, dict) for z in Z))
def others():
    """heavy programs on this Mac that are not mine (more than 70% of a core), as scratch/heavy.sh counts them"""
    q = [l.split(None, 1) for l in subprocess.run(["ps", "-Ao", "pcpu,command"], capture_output=True, text=True).stdout.split("\n")[1:] if l.strip()]; return sum(float(a.replace(",", ".")) > 70 and not re.search("hole/bench.py|loop.py|WindowServer|Roblox|Claude|Virtualization|kernel_task|mds|Google|Safari|backupd|photoanalysisd|claude$", b) for a, b in q)
def light(name, sample=None):
    """the same as run, with less computing: first a rough value (2%), the exact one only where the rough one could fit, the asked setting only for rules that fit (controls: always both).
    One program at a time and at most 60% of one core while two heavy programs of others run, otherwise 7 at once.  Every value is kept at once, so the run can be stopped and taken up again."""
    D = json.load(open(R + name + ".json")); P = {p["id"]: p for p in json.load(open(R + "calls.json"))}; C = json.load(open(R + "cases.json")); f = S + name + "_light.jsonl"; Z = {}
    if os.path.exists(f):
        for l in open(f): q = json.loads(l); Z[q[0]] = q[1:]
    def goals(k):
        if "|" in k: a, i, _ = k.split("|"); c = C[P[a]["cases"][int(i)]]; return [h.true(c["kind"], c["version"], "observed")]
        return [h.true(D[k]["kind"], v, "observed") for v in V[D[k]["kind"]]] if k.startswith("list") else None
    def work(k):
        x = D[k]; c = B.C[x["kind"]]; g = goals(k); t = time.time(); rough = one(x["code"], c[0], f"{name}/{k}/0", target=.02, seconds=4) if g else None
        far = lambda z, w: not isinstance(z, list) or not z[1] and z[1] != 0 or all(abs(z[0]/o - 1) > w + 6*z[1] for o in g)
        if g and isinstance(rough, list) and rough[1] is not None and far(rough, TOL): z = [rough, "not needed"]
        else:
            z = [one(x["code"], c[0], f"{name}/{k}/0"), None]; z[1] = one(x["code"], c[1], f"{name}/{k}/1") if not g or isinstance(z[0], list) and any(abs(z[0][0]/o - 1) <= TOL for o in g) else "not needed"
        return k, z, time.time() - t
    todo = [k for k, x in D.items() if x["status"] == "PROGRAM" and k not in Z]; todo = todo if sample is None else random.Random(1).sample(todo, int(sample)); print(len(todo), "programs to run,", len(Z), "kept from before", flush=True)
    from concurrent.futures import wait, FIRST_COMPLETED; live = set(); t0 = time.time(); busy, seen = others(), time.time(); out = open(f, "a"); rest = 0; note = {}
    with ThreadPoolExecutor(7) as e:
        while todo or live:
            if time.time() - seen > 4: busy, seen = others(), time.time()
            note[busy >= 2] = note.get(busy >= 2, 0) + 1
            while todo and len(live) < (1 if busy >= 2 else 7) and time.time() >= rest: live.add(e.submit(work, todo.pop()))
            done, live = wait(live, timeout=1, return_when=FIRST_COMPLETED) if live else (time.sleep(.2) or set(), live)
            for d in done:
                k, z, sec = d.result(); Z[k] = z; out.write(json.dumps([k] + z) + "\n"); out.flush()
                if busy >= 2: rest = time.time() + .7*sec
    if sample is None:
        for k, z in Z.items(): D[k]["gives"] = [z[0], z[1] if z[1] != "not needed" else None]
        json.dump(D, open(R + name + ".json", "w"), ensure_ascii=False, indent=0)
    print(len(Z), "programs done in", round(time.time() - t0), "s; errors:", sum(isinstance(z[0], dict) for z in Z.values()), "asked setting run for", sum(isinstance(z[1], list) for z in Z.values()), "turns of the clock with/without two heavy others", note.get(True, 0), note.get(False, 0), flush=True); return Z
def lightcheck():
    """does light settle programs of code1 as the full run did?  60 of them, whose full values are kept"""
    D = json.load(open(R + "code1.json")); Z = light("code1", 60); bad = n = 0
    for k, z in Z.items():
        x = D[k]
        for v in V[x["kind"]]:
            o = h.true(x["kind"], v, "observed"); a = value(x, 0) is not None and abs(value(x, 0)/o - 1) <= TOL; b = isinstance(z[0], list) and abs(z[0][0]/o - 1) <= TOL; n += 1; bad += a != b
            if a != b: print("differs", k, v, value(x, 0)/o - 1 if value(x, 0) is not None else None, z[0])
    print("questions", n, "settled differently", bad)
def value(x, w):
    g = (x.get("gives") or [None, None])[w]; return g[0] if isinstance(g, list) else None
def controls():
    D = json.load(open(R + "code0.json")); bad = 0
    for k in F:
        for v in V[k]:
            x = D[f"exact {k} {v}"]; o = [None if value(x, w) is None else value(x, w)/h.true(k, v, s) - 1 for w, s in ((0, "observed"), (1, "asked"))]; ok = x["status"] == "PROGRAM" and None not in o and max(map(abs, o)) < .015; bad += not ok
            if not ok: print("EXACT, NOT REPRODUCED", k, "|", v, "|", x["status"], x["missing"], o, x.get("gives"))
        x = D[f"vague {k}"]
        if x["status"] != "NOT DETERMINED": print("VAGUE, TURNED INTO A PROGRAM", k, x["status"], "|", x["text"], "|", x["code"][-300:])
    e = [abs(value(D[f"exact {k} {v}"], w)/h.true(k, v, s) - 1) for k in F for v in V[k] for w, s in ((0, "observed"), (1, "asked")) if value(D[f"exact {k} {v}"], w)]
    print(f"exact sentences reproduced within 1.5%: {sum(map(len, V.values())) - bad} of {sum(map(len, V.values()))}; largest difference of those that ran {max(e):.2%}, 95th of 100 {sorted(e)[int(.95*len(e))]:.2%}; vague ones refused: {sum(D[f'vague {k}']['status'] == 'NOT DETERMINED' for k in F)} of 12")
TOL, RIGHT = .015, .05
def settle(rules, k, v, tol=TOL):
    """rules: programs of one list that ran.  The closest within the tolerance answers.  -> solved, wrong, or nothing fits"""
    o, a = h.true(k, v, "observed"), h.true(k, v, "asked"); c = [(abs(value(x, 0)/o - 1), i) for i, x in enumerate(rules) if value(x, 0) is not None]; c = [q for q in c if q[0] <= tol]
    if not c: return "nothing fits", None
    y = value(rules[min(c)[1]], 1); return ("solved" if y is not None and abs(y/a - 1) <= RIGHT else "wrong"), rules[min(c)[1]]
def first():
    """what one own list gives, for every true version, at several tolerances; and what other versions' observations would let through"""
    D = json.load(open(R + "code0.json")); st = {}
    for x in D.values(): st.setdefault(x["key"].split()[0], []).append(x["status"] if x["status"] != "PROGRAM" else "PROGRAM" if value(x, 0) is not None and value(x, 1) is not None else "program fails")
    for a, q in st.items(): print(a, {s: q.count(s) for s in sorted(set(q))})
    for tol in (.005, .01, .015, .02, .03):
        o = {}
        for d in range(3):
            for k in F:
                L = [D[f"list {d} {k} {n}"] for n in range(1, 7)]
                for v in V[k]: o[d, k, v] = settle(L, k, v, tol)[0]
        n = len(o); f = lambda w, g: sum(x == w for q, x in o.items() if g(q)); us = lambda q: q[2] == h.HO[q[1]]["usual_guess"]
        print(f"tolerance {tol:.1%}: " + "; ".join(f"{name} of {sum(map(g, o))}: solved {f('solved', g)}, wrong {f('wrong', g)}, nothing fits {f('nothing fits', g)}" for name, g in (("usual rule true", us), ("another true", lambda q: not us(q)))))
    if "all" in sys.argv: [print(q, x) for q, x in o.items() if x != "solved"]
if __name__ == "__main__": c = sys.argv[1]; a = [x for x in sys.argv[2:] if x != "all"]; dict(code0=code0, keep=keep, run=run, light=light, lightcheck=lightcheck, controls=controls, first=first)[c](*a)
