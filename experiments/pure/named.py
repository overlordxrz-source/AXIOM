"""named.py KEY.json SCORED.json: which mixtures does the solver's own account name, and are they the true ones (up to a common factor)? Also shares by arm, and paired comparisons of worlds."""
import collections, json, re, statistics as st, sys
def mixtures(t, p):
    t = t.replace("−", "-").replace("·", "").replace("*", "").replace("–", "-"); out = set()
    for u, s, v in re.findall(r"(?<![A-Za-z0-9])(\d*)\s?a\s?([+-])\s?(\d*)\s?b(?![a-z])", t): x = int(u or 1); y = int(v or 1)*(1 if s == "+" else -1); out |= {y*pow(x, -1, p) % p} if x % p else set()
    for u, s, v in re.findall(r"(?<![A-Za-z0-9])(\d*)\s?b\s?([+-])\s?(\d*)\s?a(?![a-z])", t): x = int(v or 1)*(1 if s == "+" else -1); y = int(u or 1); out |= {y*pow(x, -1, p) % p} if x % p else set()
    return out - {0}
if __name__ == "__main__":
    K = {x["id"]: x for x in json.load(open(sys.argv[1]))}; R = json.load(open(sys.argv[2])); A = collections.defaultdict(dict)
    for y in R:
        k = K[y["id"]]; m = mixtures(y["how"] or "", k["p"]); true = {k["k"], k["m"]}; A[y["arm"]][y["world"]] = (y["right"], len(m & true), len(m - true), y["tokens"]); 
    for a, d in A.items(): print(f"{a}: right {sum(v[0] for v in d.values())} of {len(d)}; both true mixtures named {sum(v[1] == 2 for v in d.values())}, one {sum(v[1] == 1 for v in d.values())}, a false one {sum(v[2] > 0 for v in d.values())}; written tokens median {st.median(v[3] for v in d.values()):.0f}; by world " + " ".join(f"{w}:{'R' if d[w][0] else '-'}{d[w][1]}" for w in sorted(d)))
    for a in A:
        for b in A:
            if a < b: c = [w for w in A[a] if w in A[b]]; print(f"{a} right and {b} not: {sum(A[a][w][0] and not A[b][w][0] for w in c)}; the other way round: {sum(A[b][w][0] and not A[a][w][0] for w in c)}")
