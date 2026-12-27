"""written tokens (thinking included) of every try of the two-note machines, by what the solver was told; looked at after the result. usage: tokens.py WORKFLOWS_DIR"""
import glob, json, re, statistics as st, sys
K = {t["id"] for t in json.load(open("results/BOXES/key.json"))["tries"] if t["arm"] == "two_with"}; W = sys.argv[1]
def tok(f):
    o = {}
    for l in open(f):
        m = json.loads(l).get("message") or {}
        if m.get("usage") and m.get("id"): o[m["id"]] = m["usage"].get("output_tokens", 0)
    return sum(o.values())
def me(f): m = re.search(r"/bx/(\w+)", "".join(open(f).readlines()[:14])); return m and m[1]
for name, d, right in (("nothing", "wf_aad38e42*", 0), ("habit", "wf_7d9ea570*", 2), ("pointer", "wf_11a9708e*", 4), ("form", "wf_79a20db4*", 7), ("habit, spoiled", "wf_1436c0f8*", 3)):
    x = sorted(tok(f) for f in glob.glob(f"{W}/{d}/agent-*.jsonl") if name != "nothing" or me(f) in K)
    print(f"{name}: {len(x)} tries, {right} right, written tokens mean {st.mean(x):.0f}, median {st.median(x):.0f}, all together {sum(x)}, each {x}")
