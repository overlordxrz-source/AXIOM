"""how much of the true rule's wording stands in its own far note, against the other 37 notes"""
import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
st = J("stories"); STOP = set("the a an of to in is it on and or that then than for as at by with if when who which what this these those there from into out off up down so be been being was were are has have had he she his her its they their them not no nor any all each every one two other others same more most only just but also does do did can will would may might after before again still yet about over under through where how much many very too own".split())
def stem(w):
    for s in ("ings", "ing", "edly", "ed", "ies", "es", "s", "er", "est", "ly"):
        if w.endswith(s) and len(w) - len(s) >= 3: return w[:-len(s)]
    return w
W_ = lambda t: {stem(w) for w in re.findall(r"[a-z]+", t.lower()) if w not in STOP}
df = collections.Counter(w for f in FAR for w in W_(f["text"])); rk = []; vv = {c["kind"] + "|" + c["version"] for c in (C[i] for i in IN)}
for j, f in enumerate(FAR):
    k, v = f["kind"], f["version"]; R_ = W_(st[k]["rules"][v]); sc = [sum(np.log(39/(1+df[w])) for w in R_ & W_(g["text"])) for g in FAR]; r = 1 + sum(s > sc[j] for s in sc); rk.append(r)
    if k + "|" + v in vv: print(f"{k}|{v}: rank of its own note by words shared with the RULE {r} of 38; shared: {sorted(R_ & W_(f['text']))}  ({len(R_ & W_(f['text']))} of {len(R_)} words of the rule); with the STORY it shares {len(W_(h_ := st[k]['story']) & W_(f['text']))}")
print("all 38: own note first by words shared with the rule in", sum(r == 1 for r in rk), ", among the first six in", sum(r <= 6 for r in rk), ", median rank", np.median(rk))
print("words a note", int(np.mean([len(f['text'].split()) for f in FAR])), "; words a rule", int(np.mean([len(st[f['kind']]['rules'][f['version']].split()) for f in FAR])))
# do the solving rules of the inner arm borrow the note's words?
o = build()
for c in IN:
    if o[c, "inner"][0] == "solved":
        s_, i, pid, n = o[c, "inner"]; t = D[f"{pid}|{n}|{i+1}"]["text"]; N_ = FAR[ownnote(c, "inner")]["text"]; tried = " ".join(x["text"] for x in J("code1").values() if x["key"].startswith(f"list {C[c]['draw']} {C[c]['kind']} ")); new = (W_(t) & W_(N_)) - W_(st[C[c]["kind"]]["story"] + st[C[c]["kind"]]["unknown"] + tried); print("  ", c, KV[c], "words of the solving rule that stand in the note but not in story or tried rules:", sorted(new))
