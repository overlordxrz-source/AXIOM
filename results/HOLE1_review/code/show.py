"""print rules of the 41 cases; usage: show.py solved | all KIND ARMS"""
import sys, json; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
st = J("stories"); o = build(); r = lambda x, k, v, w, s: ("%+.1f%%" % (100*(val(x, w)/true(k, v, s) - 1))) if val(x, w) is not None else "-"
I = sorted(IN, key=lambda c: (C[c]["kind"], C[c]["version"], C[c]["draw"]))
if sys.argv[1] == "solved":
    last = None
    for c in I:
        k, v = C[c]["kind"], C[c]["version"]
        if (k, v) != last: print(f"\n##### {k} | {v}: {st[k]['rules'][v]}\n   hole: {st[k]['unknown']}"); last = (k, v)
        for a in ("again", "own", "inner", "lot", "words"):
            s, i, pid, n = o[c, a]
            if s != "none":
                x = D[f"{pid}|{n}|{i+1}"] if f"{pid}|{n}|{i+1}" in D else None; print(f" case {c} draw {C[c]['draw']} {a:6s}{'*own note*' if VIEW[c, a] else ''} {s.upper()} rule {i+1} obs {r(x, k, v, 0, 'observed')} asked {r(x, k, v, 1, 'asked')}: {x['text']}")
else:
    kind, arms = sys.argv[2], sys.argv[3].split(",")
    for c in (I if len(sys.argv) < 5 else ALL):
        k, v = C[c]["kind"], C[c]["version"]
        if k != kind: continue
        print(f"\n##### case {c} draw {C[c]['draw']} {k} | {v}: {st[k]['rules'][v]}")
        for a in arms:
            s, i, pid, n = o[c, a]; print(f"  == {a} {'*own note*' if VIEW[c, a] else ''} -> {s} {'' if i is None else i+1}")
            for q in range(1, 7):
                x = D.get(f"{pid}|{n}|{q}")
                if x: print(f"    {q}. [{x['status'][:4]} {r(x, k, v, 0, 'observed')} {r(x, k, v, 1, 'asked')}] {x['text']}" + (f"  <<open: {x['missing'][:160]}>>" if x['status'] != 'PROGRAM' else ''))
