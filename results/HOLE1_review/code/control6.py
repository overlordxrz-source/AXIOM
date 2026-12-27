"""the one exact control that failed: is the program wrong or was its value noisy?"""
import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from rerun import *
x = D["exact walk to the last turn code_6"]
for w, s_ in ((0, "observed"), (1, "asked")): z = mean(x["code"], COND["walk"][w], f"control{w}", target=.0012, cap=40); t = true("walk", "to the last turn", s_); print(s_, "theirs %+.2f%%" % (100*(val(x, w)/t-1)), "mine %+.2f%% (se %.2f%%, %d runs)" % (100*(z[0]/t-1), 100*z[1], z[2]))
n = bad = 0
for k, x in D.items():
    if k.startswith("exact"):
        v = next(v for v in H[x["kind"]]["numbers"] if J("stories")[x["kind"]]["rules"][v] == x["text"]); e = [100*(val(x, w)/true(x["kind"], v, s_)-1) for w, s_ in ((0, "observed"), (1, "asked"))]; n += 1
        if max(map(abs, e)) > 1.2: print("  largest differences:", k, v, ["%+.2f%%" % q for q in e])
print("exact controls", n, "| vague", sum(k.startswith("vague") for k in D), "refused", sum(k.startswith("vague") and D[k]["status"] == "NOT DETERMINED" for k in D))
