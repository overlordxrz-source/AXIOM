"""HOLE1: a rule is missing in a story; does the solver think of it by itself, and if not, can a relative from another trade supply it?
Design: research/ideas/2026-12-27_HOLE1_draft.md.  Stories: results/HOLE1/stories.json.  Numbers per S: results/HOLE1/holes0/1.json.
python3 hole1.py stories TASKOUT | simcards | simcheck FILE.. | listing | lists WFDIR | judgecards | judged FILE FILE"""
import json, os, random, re, sys, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from facts import F
R = os.path.join(H, "..", "..", "results", "HOLE1") + "/"; S = "/private/tmp/claude-501/s/723110316957/scratchpad/hole1/"; DRAWS = 3
HO = {h["kind"]: h for t in (0, 1) for h in json.load(open(R + f"holes{t}.json"))}; V = {k: [v["name"] for v in HO[k]["versions"]] for k in F}
true = lambda k, v, s: HO[k]["numbers"][v][s]*F[k]["S"]
fig = lambda x: f"{x:,.0f}" if x >= 1000 else f"{x:.4g}"
def st(): return json.load(open(R + "stories.json"))
def stories(f):
    z = json.load(open(f)); z = z["result"] if isinstance(z, dict) else z; D = {c["key"].strip(): c for g in z for c in g["cards"]}; assert set(D) == set(F), set(F) ^ set(D)
    for k, c in D.items():
        r = {x["name"].strip().rstrip(":"): x["sentence"] for x in c["rules"]}; assert set(r) == set(V[k]), (k, set(r) ^ set(V[k])); assert c["observed"].count("{NUMBER}") == 1, (k, c["observed"]); c["rules"] = r
    json.dump(D, open(R + "stories.json", "w"), indent=1, ensure_ascii=False); print("twelve stories kept; words", {k: len(c["story"].split()) for k, c in D.items()})
def told(k, v, s): c = st()[k]; return f"{c['story']} {c['rules'][v]} {c['first'] if s == 'observed' else c['later']}"
def holed(k): c = st()[k]; return f"{c['story']} {c['unknown']} {c['first']}"
def ask(name, desc, P, model, schema=None, extra=""):
    """a workflow script; P: list of (label, prompt)"""
    return "export const meta = " + json.dumps(dict(name=name, description=desc, phases=[dict(title="Ask")])) + "\nconst P = " + json.dumps([dict(id=a, prompt=b) for a, b in P], ensure_ascii=False) + "\nconst SCHEMA = " + json.dumps(schema) + """
const out = []; let next = 0
await parallel(Array.from({ length: 4 }, () => async () => { while (next < P.length) { const p = P[next++]; let t = null; try { t = await agent(p.prompt, Object.assign({ label: p.id, phase: 'Ask', """ + f"model: '{model}'{extra}" + """, agentType: 'Explore' }, SCHEMA ? { schema: SCHEMA } : {})) } catch (e) { t = null } out.push({ id: p.id, answer: t }) } }))
return out
"""
LIST = """Below are COUNT separate descriptions. They have nothing to do with each other. In each of them one rule is not known. For each description think about which rules might hold at that place, and write down up to six of them, the likeliest first. The rules should differ in what is done, not only in a figure. State each so exactly that somebody could act on it. Do not use any tool, program, file or adviser; think for yourself.

Answer in exactly this form, nothing else:
D<number of the description>
1. <rule in one sentence>
2. ...

"""
def listing():
    r = random.Random("hole1 listing"); P = []
    for d in range(DRAWS):
        K = r.sample(sorted(F), 12)
        for g in (0, 1): ks = K[6*g:6*g + 6]; P.append((f"list_{d}_{g}", ks, LIST.replace("COUNT", "6") + "\n\n".join(f"DESCRIPTION {i}: {holed(k)}" for i, k in enumerate(ks, 1))))
    json.dump([dict(id=a, kinds=b, prompt=c) for a, b, c in P], open(R + "listing_calls.json", "w"), ensure_ascii=False, indent=0); open(S + "listing.js", "w").write(ask("name-possible-rules", "A small model names rules that might hold in short descriptions", [(a, c) for a, b, c in P], "haiku", extra=", effort: 'medium'")); print(len(P), "calls"); print(P[0][2][:1800])
def lists(f):
    z = json.load(open(f)); z = z["result"] if isinstance(z, dict) else z; C = {c["id"]: c for c in json.load(open(R + "listing_calls.json"))}; o = []
    for x in z:
        g = {int(m[1]): m[2] for m in re.finditer(r"(?ms)^\W*D(?:ESCRIPTION)?\s*(\d+)\W*?$(.*?)(?=^\W*D(?:ESCRIPTION)?\s*\d+\W*?$|\Z)", x["answer"] or "")}
        for i, k in enumerate(C[x["id"]]["kinds"], 1): o.append(dict(id=x["id"], draw=int(x["id"].split("_")[1]), kind=k, rules=[m[1].strip() for m in re.finditer(r"(?m)^\s*\**\d+[.)]\**\s*(.+)$", g.get(i, ""))]))
    json.dump(z, open(R + "listing_raw.json", "w"), ensure_ascii=False, indent=0); json.dump(o, open(R + "lists.json", "w"), ensure_ascii=False, indent=0); print(len(o), "lists; rules in each", sorted(len(x["rules"]) for x in o))
JUDGE = """Below are twelve descriptions of a process in which one rule is not known. After each come some RULES (letters) and then three LISTS of proposals (numbers) that others wrote down for the unknown rule. For every rule and every list say which proposal states the same rule: SAME if somebody acting on the proposal would do the same thing as somebody acting on the rule in every case that matters; NEAR if it is the same idea but would come out differently in some cases or leaves something important open; else NONE. If several fit, take the best one. Judge what the words say, not what the writer may have meant. Do not use any tool, program, file or adviser.

"""
def judgecards():
    L = json.load(open(R + "lists.json")); r = random.Random("hole1 judges"); C = st(); schema = dict(type="object", required=["matches"], properties=dict(matches=dict(type="array", items=dict(type="object", required=["description", "rule", "list", "verdict", "proposal"], properties=dict(description=dict(type="integer"), rule=dict(type="string"), list=dict(type="integer"), verdict=dict(type="string", enum=["SAME", "NEAR", "NONE"]), proposal=dict(type="integer", description="number of the proposal, 0 if NONE")))))); P = []; key = {}
    for j in (0, 1):
        K = r.sample(sorted(F), 12); t = JUDGE; key[f"judge_{j}"] = []
        for i, k in enumerate(K, 1):
            vs = r.sample(V[k], len(V[k])); ds = r.sample(range(DRAWS), DRAWS); key[f"judge_{j}"].append(dict(kind=k, versions=vs, draws=ds)); t += f"DESCRIPTION {i}: {holed(k)}\nRULES:\n" + "\n".join(f"{chr(65+a)}. {C[k]['rules'][v]}" for a, v in enumerate(vs)) + "\n" + "\n".join(f"LIST {n}:\n" + "\n".join(f"{m}. {q}" for m, q in enumerate(next(x for x in L if x["draw"] == d and x["kind"] == k)["rules"], 1)) for n, d in enumerate(ds, 1)) + "\n\n"
        t += f"Give one entry for every description, rule and list: {sum(len(V[k]) for k in F)*DRAWS} entries."; P.append((f"judge_{j}", t))
    json.dump(key, open(R + "judge_key.json", "w"), indent=0); open(S + "judges.js", "w").write(ask("match-rules", "Two readers match proposed rules with given ones", P, "sonnet", schema)); print("words a judge", [len(p.split()) for _, p in P])
def judged(f):
    z = json.load(open(f)); z = z["result"] if isinstance(z, dict) else z; key = json.load(open(R + "judge_key.json")); L = json.load(open(R + "lists.json")); J = {}
    json.dump(z, open(R + "judges_raw.json", "w"), ensure_ascii=False, indent=0)
    for x in z:
        for m in x["answer"]["matches"]: c = key[x["id"]][m["description"] - 1]; J[x["id"], c["kind"], c["versions"][ord(m["rule"].strip()[0].upper()) - 65], c["draws"][m["list"] - 1]] = (m["verdict"], m["proposal"])
    n = sum(len(V[k]) for k in F)*DRAWS; assert len(J) == 2*n, (len(J), 2*n); I = [(k, v, d) for k in F for v in V[k] for d in range(DRAWS)]; a, b = ([J[(j,) + i][0] for i in I] for j in ("judge_0", "judge_1"))
    print(f"the judges agree in {sum(x == y for x, y in zip(a, b))} of {n}; SAME by judge 1: {a.count('SAME')}, by judge 2: {b.count('SAME')}"); miss = []; first = 0
    for k in F:
        for v in V[k]:
            q = [(J["judge_0", k, v, d], J["judge_1", k, v, d]) for d in range(DRAWS)]; named = [any(x[0] == "SAME" for x in y) for y in q]; near = [any(x[0] != "NONE" for x in y) for y in q]; usual = v == HO[k]["usual_guess"]; lost = sum(not x for x in named) >= 2
            if usual: first += sum(any(x == ("SAME", 1) for x in y) for y in q)
            elif lost: miss.append((k, v))
            print(f"{k:7s} {v:28s} {'usual' if usual else '     '} named in {sum(named)} of 3 (same or near {sum(near)}); place in the list {[x[1] for x, y in q]} {[y[1] for x, y in q]}{'   MISSING' if lost else ''}")
    print(f"not-usual versions missing: {len(miss)} of {sum(len(V[k]) - 1 for k in F)}, in {len({k for k, _ in miss})} kinds -> {'GO ON' if len(miss) >= 8 and len({k for k, _ in miss}) >= 5 else 'STOP: THE SOLVER THINKS OF THEM ITSELF'}; usual guess stands first in {first} of {len(F)*DRAWS} lists")
def simcards():
    """cards for two simulators: story with a rule at a setting; the answer key stays here"""
    r = random.Random("hole1 sim"); K = list(F); 
    for t, ks in enumerate((K[1::2], K[0::2])):
        c = [dict(kind=k, version=v, setting=s) for k in ks for v in V[k] for s in ("observed", "asked")]; r.shuffle(c); json.dump([dict(x, id=i) for i, x in enumerate(c)], open(R + f"sim_key{t}.json", "w"), indent=0)
        open(S + f"sim{t}.json", "w").write(json.dumps([dict(id=i, text=told(x["kind"], x["version"], x["setting"]) + " " + st()[x["kind"]]["question"]) for i, x in enumerate(c)], ensure_ascii=False, indent=1)); print(t, len(c), "cards")
def simcheck(*files):
    worst = 0
    for t, f in enumerate(files):
        A = {x["id"]: x for x in json.load(open(f))}
        for x in json.load(open(R + f"sim_key{t}.json")):
            y = A[x["id"]]; w = true(x["kind"], x["version"], x["setting"]); o = y["number"]/w - 1 if y["number"] else 9
            if abs(o) > .03 or y.get("unclear"): print(f"{x['kind']:7s} {x['version']:28s} {x['setting']:8s} ours {fig(w)}, from the text {y['number']} ({o:+.1%}) {y.get('unclear') or ''}")
            worst += abs(o) > .03
    print("numbers more than 3% off:", worst)
if __name__ == "__main__": c = sys.argv[1]; dict(stories=stories, simcards=simcards, simcheck=simcheck, listing=listing, lists=lists, judgecards=judgecards, judged=judged)[c](*sys.argv[2:])
