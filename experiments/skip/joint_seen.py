"""Two cases that joint.py cover does not reach (pointed out by the adviser, 27 December 2026, 17:20): the worth of a second clue AFTER the first has been seen, and answers that can be checked only b times.   python3 joint_seen.py"""
import sys, itertools as it; from fractions import Fraction as F; sys.path[:0] = [__file__.rsplit("/", 1)[0]]; from joint import parts, meet
def price(S, p): q = sorted((p[i] for i in S), reverse=True); return sum((k + 1)*x for k, x in enumerate(q))/sum(q)
def split(S, lab): D = {}; [D.setdefault(lab[i], []).append(i) for i in S]; return list(D.values())
def saves(S, lab, p): t = sum(p[i] for i in S); return price(S, p) - sum(sum(p[i] for i in c)/t*price(c, p) for c in split(S, lab))
p = [F(98, 100), F(1, 100), F(1, 100)]; A, B = (0, 1, 1), (0, 0, 1)
print("chances .98 .01 .01; B = {1,2}|{3}: saves alone", float(saves([0, 1, 2], B, p)), "| after A = {1}|{2,3} has said '2 or 3':", float(saves([1, 2], B, p)), "| on average over what A says:", float(p[0]*0 + F(2, 100)*saves([1, 2], B, p)))
def right(lab, p, b): return sum(sum(sorted((p[i] for i in c), reverse=True)[:b]) for c in split(range(len(p)), lab))
for n in (3, 4, 5):
    L = list(parts(n)); u = [F(1, n)]*n
    for b in range(1, n):
        o = [(right(meet(a, c), u, b) - right(a, u, b) - right(c, u, b) + right((0,)*n, u, b), a, c) for a, c in it.combinations_with_replacement(L, 2)]; m = max(o); print(f"{n} equal answers, only {b} check{'s' if b > 1 else ''} allowed: chance to be right, together over the sum of each alone: at most +{float(m[0]):.3f}", m[1:], "| pairs with a surplus", sum(x[0] > 0 for x in o), "of", len(o))
u = [F(1, 4)]*4
for w, l in (("no clue", (0, 0, 0, 0)), ("one", (0, 0, 1, 1)), ("other", (0, 1, 0, 1)), ("both", (0, 1, 2, 3))): print("   one guess among four:", w, float(right(l, u, 1)))
