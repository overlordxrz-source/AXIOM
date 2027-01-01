"""NEWWAYS, step 1: which ways of working do strangers name after 'using', 'via', 'by means of' ...? Counted on slices 0 to 7 of 16. Phrases of 2 or 3 words, counted once per paper and group of fields."""
import re, sys, sqlite3, collections, pathlib, pickle
H = pathlib.Path(__file__).resolve(); sys.path[:0] = [str(H.parent), str(H.parents[1] / "SAMEWAY")]; from ways import DB, SENT; from fields import field as group
CUE = re.compile(r"\b(?:using|via|by means of|based on|employ(?:ing|s)?|apply(?:ing)?|utili[sz](?:ing|es?)|with the help of|we use|is used|are used)\s+(?:both |the |a |an |our |some |standard |classical |recent |modern |new |novel |so-called )*((?:[a-z][a-z'-]*\s+){1,3}[a-z][a-z'-]*)")
STOP = set("the a an of to in and or for with on by from that which is are be this these those we our as at it its can their both such not into between over under than also where when two three one all any each other more most very new novel using via based used use given several different various same first second then new been has have was were but if only large small high low simple general known recent existing proposed certain".split())
def slice_(n): return (n * 2654435761 % 2**32) % 16
if __name__ == "__main__":
    C = collections.Counter(); c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True); N = collections.Counter()
    for n, a, cats in c.execute("select n, abstract, cats from papers"):
        if slice_(n) > 7 or not (g := group(cats)): continue
        N[g] += 1; got = set()
        for s in SENT.split(a.lower().replace("-", " "))[0:]:
            for m in CUE.finditer(s):
                w = m[1].split()
                for k in (2, 3):
                    for i in range(0, len(w) - k + 1):
                        p = w[i:i + k]
                        if not (set(p) & STOP): got.add(" ".join(p))
        for p in got: C[p, g] += 1
    T = collections.defaultdict(dict)
    for (p, g), k in C.items(): T[p][g] = k
    out = {p: d for p, d in T.items() if sum(k >= 4 for k in d.values()) >= 4 and sum(d.values()) >= 40}
    pickle.dump((N, out), open(H.parents[2] / "scratch/newways_mined.pkl", "wb")); print(N, len(out))
    for p, d in sorted(out.items(), key=lambda x: -sum(x[1].values())): print(sum(d.values()), p, d)
