"""Replay of a sample with the original program: do the logs come out the same?"""
import sys, random, json, gzip, time; sys.dont_write_bytecode=True; sys.path.insert(0,"experiments/skip"); from bill import play, orbits
O=orbits(); D=[json.loads(l) for i in range(4) for l in gzip.open(f"results/SKIP1/logs/log{i}.jsonl.gz","rt")]; r=random.Random(4); r.shuffle(D); a=time.time(); same=diff=0
for g in D:
    if time.time()-a>40: break
    if g["n"]==192 and max(x[4] for x in g["log"])>3000: continue
    h=play(O[g["rule"]],g["n"],int(g["d"]*g["n"]),random.Random(f"{g['rule']} {g['n']} {g['d']} {g['z']}"))
    ok=h["pre"]==g["pre"] and h["ecost"]==g["ecost"] and [[x["follows"],x["by"],x["up"],x["probe"],x["search"],x["eq"]] for x in h["log"]]==g["log"]; same+=ok; diff+=not ok
print("replayed",same+diff,"same",same,"different",diff)
