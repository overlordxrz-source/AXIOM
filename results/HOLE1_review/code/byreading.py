"""the table when 'names the true rule' is judged by reading (my reading, not blind to the arm)"""
import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
o = build(); base = {(c, a): float(o[c, a][0] == "solved") for c in IN for a in ARMS[:5]}; cid = lambda kv, d: next(c for c in IN if KV[c] == kv and DR[c] == d)
print({kv: [c for c in IN if KV[c] == kv] for kv in ("row|one after another", "land|rolls off", "news|only a silent one stops him", "walk|to the last turn", "offers|best of the later ones")})
LUCK = {(11, "again"): 0, (11, "inner"): 0, (11, "lot"): 0, (35, "own"): 0}; CLEAR = {(54, "own"): 1, (71, "own"): 1}; D30 = {(30, "lot"): 1}; D17 = {(17, "lot"): 1}
def show(name, ch):
    b = dict(base); b.update({k: float(v) for k, v in ch.items()}); f = lambda a: np.array([b[c, a] for c in IN]); g = K[IN]; x, y = ci(f("inner")-f("again"), g), ci(f("inner")-f("lot"), g); yes = x[0] >= .15 and x[1] > 0 and y[0] >= .10 and y[1] > 0
    print(f"{name:66s}", {a: int(f(a).sum()) for a in ARMS[:5]}, "| over again", fmt(x), "| over lot", fmt(y), "| over words", fmt(ci(f("inner")-f("words"), g)), "| over own links", fmt(ci(f("inner")-f("own"), g)), "| label", "YES" if yes else "not YES")
show("as registered", {}); show("solved by another rule than the true one taken out", LUCK); show("and true rules clearly refused or lost to a closer one counted", {**LUCK, **CLEAR}); show("registered, and the doubtful refusal lot 30 (land) counted", D30); show("registered, and both doubtful refusals (lot 17, lot 30) counted", {**D30, **D17}); show("all changes together", {**LUCK, **CLEAR, **D30, **D17})
