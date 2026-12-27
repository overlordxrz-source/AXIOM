"""Looked at afterwards, nothing registered: true, half and misleading links in what HOLE1 already measured.  python3 three_kinds.py
true = the note tells the rule that is missing; half = note of the same kind of place, another rule; foreign = note of another kind"""
import json, os, collections as K, numpy as np; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results", "HOLE1") + os.sep; j = lambda f: json.load(open(R + f))
F = j("far_key.json"); O = j("far_orders.json"); C = j("cases.json"); out = j("outcomes.json"); print("orders kept:", list(O), "| arms", dict(K.Counter(x["arm"] for x in out)))
S = j("stories.json"); V = {k: list(S[k]["rules"]) for k in S}; order = O["step 29"]
print("1. what the inner step puts among the first six of 38, mean over the 38 rules that could be missing:")
for name, o in O.items():
    if not isinstance(o, dict): continue
    q = [(sum(F[i]["kind"] == k and F[i]["version"] == v for i in o[k][:6]), sum(F[i]["kind"] == k and F[i]["version"] != v for i in o[k][:6]), sum(F[i]["kind"] != k for i in o[k][:6])) for k in V for v in V[k]]; m = np.mean(q, 0); print(f"   {name}: true {m[0]:.2f}, half {m[1]:.2f}, foreign {m[2]:.2f}")
print("   by lot: true %.2f, half %.2f, foreign %.2f" % (6/38, 6*np.mean([len(V[k]) - 1 for k in V for v in V[k]])/38, 6*np.mean([38 - len(V[k]) for k in V for v in V[k]])/38))
sol = {(x["case"], x["arm"]): x["out"] == "solved" for x in out}; res = {(x["case"], x["arm"]): x["out"] for x in out}; print("   outcomes", dict(K.Counter(x["out"] for x in out)))
def split(o, arm):
    g = K.defaultdict(list)
    for c, x in enumerate(C):
        k, v = x["kind"], x["version"]; s = o[k][:6]; t = "true in view" if any(F[i]["kind"] == k and F[i]["version"] == v for i in s) else "half only" if any(F[i]["kind"] == k for i in s) else "foreign only"
        if (c, arm) in sol and (c, "again") in sol: g[t].append((sol[c, arm], sol[c, "again"], res[c, arm] == "wrong", k))
    return g
print("2. solved with the six notes / asked again without, by what was in view")
for name, arm in (("step 29", "inner"), ("shared words", "words")):
    if name in O and any(a == arm for _, a in sol): print("  ", name, {t: (len(q), round(np.mean([x[0] for x in q]), 2), round(np.mean([x[1] for x in q]), 2), "wrong " + str(sum(x[2] for x in q)), len({x[3] for x in q})) for t, q in split(O[name], arm).items()})
