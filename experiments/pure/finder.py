"""How cheap is PURE1's link for a small program that knows the sort of link? For each button look at entries by lot until three changes (da, db) are seen; if all point the same way, da + c db = 0 names the mixture that the button leaves alone.
python3 -B finder.py KEY.json"""
import json, random, sys
K = {x["world"]: x for x in json.load(open(sys.argv[1]))}; r = random.Random(1)
def go(k, c, s):
    p = k["p"]; a, b = s; x, y = (a + k["k"]*b) % p, (a + k["m"]*b) % p; d = pow(k["m"] - k["k"], -1, p)
    if k["part"][c] == "x": x = k["T"][c][x]
    else: y = k["T"][c][y]
    b = (y - x)*d % p; return ((x - k["k"]*b) % p, b)
good = n = 0; L = []
for w in sorted(K):
    k = K[w]; p = k["p"]
    for _ in range(200):
        looks = 0; ok = True
        for c in "ABCD":
            D = []
            while len(D) < 3:
                s = (r.randrange(p), r.randrange(p)); t = go(k, c, s); looks += 1; da, db = (t[0] - s[0]) % p, (t[1] - s[1]) % p
                if da or db: D.append(-da*pow(db, -1, p) % p if db else None)
            keeps = k["m"] if k["part"][c] == "x" else k["k"]; ok &= set(D) == {keeps}
        good += ok; n += 1; L.append(looks)
print(f"both mixtures and the grouping right in {good} of {n} runs over {len(K)} worlds; look-ups mean {sum(L)/n:.1f}, most {max(L)}")
