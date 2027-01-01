"""read.py mask KEY ANSWERS OUT   answers in random order, trades and note numbers masked, arm left out, with the true build named, for the blind coder
read.py score KEY ANSWERS CODES   CODES: {id: 1 or 0}; applies the registered rules. Voids are listed in ANSWERS as r = null"""
import itertools, json, random, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "experiments/boxes")); from notes import NOTES, TOLD_LOOK, TOLD_MOVE
K = json.load(open(sys.argv[2])); T = {t["id"]: t for t in K["tries"]}; A = {a["id"]: a["r"] for a in json.load(open(sys.argv[3], encoding="utf-8"))}
from worlds import BUILDS
WORDS = {"ropers": "ropers?|cords?", "harbour": "harbou?r(?: lamp)?(?: keepers?)?|lamps?(?: keepers?)?|signals?", "weavers": "weavers?|patterns?", "choir": "choir(?: masters?)?|chords?", "cairns": "cairns?(?: builders?)?", "spice": "spice(?: traders?)?|chests?", "post": "post(?:man|men)?|houses?", "bees": "bees?(?: keepers?)?|hives?", "reapers": "reapers?|plots?", "printers": "(?:card )?printers?|cards?"}
def mask(s, t):
    def lab(k): return "[trade with the TRUE numbering]" if BUILDS[NOTES[k][0]][0] == K["machines"][t["m"]]["look"] else "[another trade]"   # no letters: they could give the arm away
    old = K["shelves"][t["id"]]
    s = re.sub(r"(?i)\bnotes?\s*#?(\d)((?:\s*(?:,|and|\+|&|/)\s*(?:notes?\s*)?#?\d\b(?![\d*]))*)", lambda m: " and ".join(lab(old[int(x) - 1]) if 1 <= int(x) <= 4 else "[note]" for x in re.findall(r"\d", m[0])), str(s))
    for k, w in WORDS.items(): s = re.sub(rf"(?i)\b(?:{w})(?:'s?)?\b", lab(k), s)
    return s
if sys.argv[1] == "mask":
    L = [i for i in T if A.get(i)]; random.SystemRandom().shuffle(L); out = []
    for i in L: m = K["machines"][T[i]["m"]]; out.append(dict(id=i, true_numbering=TOLD_LOOK[m["look"]], true_move=TOLD_MOVE[m["move"]], note_used=mask(A[i]["note_used"] if "note" in str(A[i]["note_used"]).lower() else "note " + str(A[i]["note_used"]) if re.match(r"\s*\d", str(A[i]["note_used"])) else A[i]["note_used"], T[i]), rule=mask(A[i]["rule"], T[i]), contradiction=mask(A[i]["contradiction"], T[i])))
    json.dump(out, open(sys.argv[4], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
else:
    C = json.load(open(sys.argv[4])); D, n, right, wrong = {}, dict(corner=0, twin=0), dict(corner=0, twin=0), dict(corner=0, twin=0); kept = 0
    for m in range(16):
        two = {t["arm"]: t for t in T.values() if t["m"] == m}
        if not all(A.get(t["id"]) for t in two.values()): print("machine", m, "dropped (void)"); continue
        kept += 1; s = two["corner"]["shelf_of"]
        for a, t in two.items():
            n[a] += C[t["id"]]; r = A[t["id"]]; ok = r["numbers"] == K["machines"][m]["far"]; right[a] += ok; wrong[a] += r["verdict"] == "NUMBERS" and not ok
        D[s] = D.get(s, 0) + C[two["corner"]["id"]] - C[two["twin"]["id"]]
        print("machine", m, "shelf", s, K["machines"][m]["look"], K["machines"][m]["move"], {a: (C[t["id"]], A[t["id"]]["verdict"], len(t["asked"])) for a, t in two.items()})
    d = list(D.values()); p = sum(sum(a * b for a, b in zip(d, e)) >= sum(d) for e in itertools.product((1, -1), repeat=len(d))) / 2 ** len(d); A_, B_ = n["corner"], n["twin"]
    print(kept, "machines; pair written down", n, "right", right, "wrong number", wrong, "one-sided p over shelves", p)
    print("FEW PAIRS: POINTING LIKELIEST" if A_ <= 4 and B_ <= 4 else "THE IDEA OF EXCHANGE HELPS" if A_ - B_ >= 4 and p <= .05 else "NO EXCHANGE NEEDED" if B_ >= 7 and A_ - B_ <= 1 else "UNDECIDED")
