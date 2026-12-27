"""every refused rule (not determined / contradiction) of the 41 cases in again, inner, lot, own, words whose words come near the true rule, for reading"""
import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
o = build(); KEY = {"news|only a silent one stops him": r"not a teller|non-teller|not telling|stifler|no longer|only if", "walk|to the last turn": r"turn|direction|run", "order|all or nothing": r"nothing|refus|unchanged|whole", "fund|half of what is there": r"half", "offers|best of the later ones": r"highest|best|largest", "land|rolls off": r"side|flush|beside|nearest|nearer|slid|shift", "cut|cut again": r"again|re-?br", "row|one after another": r"left|order|sweep", "stock|the same share of every lot": r"share|proportion|fraction", "queue|comes back": r"100|return|retr"}
n = {}
for c in sorted(IN, key=lambda c: (KV[c], c)):
    if KV[c] not in KEY or KV[c] == "queue|comes back": continue
    for a in ("again", "own", "inner", "lot", "words"):
        s, i, pid, z = o[c, a]
        if s == "solved": continue
        for q in range(1, 7):
            x = D.get(f"{pid}|{z}|{q}")
            if x and x["status"] != "PROGRAM" and re.search(KEY[KV[c]], x["text"]): print(f"{KV[c]} case {c} {a}{'*' if VIEW[c, a] else ''} [{x['status'][:4]}] {x['text'][:330]} <<{x['missing'][:200]}>>"); n[a] = n.get(a, 0) + 1
print(n)
