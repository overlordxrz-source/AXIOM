"""All 256 rules that can hold between three yes/no things: which way of combining solutions gives a solution again (Schaefer's classes, constants allowed as further conditions), against what the rule looks like from outside.  python3 three.py"""
import itertools as I, collections as K
T = list(I.product((0, 1), repeat=3)); OPS = {"smaller": (2, min), "larger": (2, max), "majority": (3, lambda a, b, c: int(a + b + c > 1)), "sum of three": (3, lambda a, b, c: a ^ b ^ c)}
def keeps(R, op): n, f = OPS[op]; S = set(R); return all(tuple(f(*c) for c in zip(*q)) in S for q in I.product(R, repeat=n))
def look(R): return (len(R), tuple(sorted(K.Counter(map(sum, R)).items())))
W = {R: frozenset(o for o in OPS if keeps(R, o)) for m in range(1, 9) for R in I.combinations(T, m)}
if __name__ == "__main__":
    print("controls: odd number of ones", sorted(W[tuple(t for t in T if sum(t) % 2)]), "| exactly one", sorted(W[tuple(t for t in T if sum(t) == 1)]), "| not all alike", sorted(W[tuple(t for t in T if 0 < sum(t) < 3)]), "| if a and b then c", sorted(W[tuple(t for t in T if not (t[0] and t[1]) or t[2])]), "| at least two", sorted(W[tuple(t for t in T if sum(t) > 1)]))
    print("rules", len(W), "| no combining operation (hard)", sum(not w for w in W.values()))
    for m in range(1, 9): q = [w for R, w in W.items() if len(R) == m]; print(f"{m} allowed combinations: {len(q):2d} rules, hard {sum(not w for w in q):2d};", {o: sum(o in w for w in q) for o in OPS}, "| only by sums", sum(w == {"sum of three"} for w in q), "| only by comparing", sum(bool(w) and "sum of three" not in w for w in q))
    G = K.defaultdict(list); [G[look(R)].append(bool(w)) for R, w in W.items()]; mix = {g: q for g, q in G.items() if len(set(q)) == 2}; print("groups with the same outward look (number of combinations and how many ones each has)", len(G), "| holding both easy and hard rules", len(mix), "with", sum(map(len, mix.values())), "of", len(W), "rules | best guess from the look right in", sum(max(q.count(True), q.count(False)) for q in G.values()), "of", len(W), "| always saying the more frequent", max(sum(map(bool, W.values())), sum(not w for w in W.values())))
