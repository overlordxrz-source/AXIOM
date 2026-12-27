"""Prices between and above the five registered ones (looked at afterwards; cannot change the label)."""
import sys; sys.path.insert(0,"results/SKIP1_review"); import a_score as A
from a_score import *
fine=(2,3,5,7,15,20,30,50,300,3000,30000,60000)
for p in fine:
    for k,gs in cell.items():
        q=[bill(g,p) for g in gs]; B[k,p]={w:sum(x[w] for x in q)/len(q) for w in q[0]}
    v={}
    for n in ("blind","look","build4"):
        v[n]={(i,c):rat(i,c,p,pick(i,c,p,KEY[n])) for i in ids for c in C}
    m=lambda n,cs=C:mean([mean([v[n][i,c] for c in cs]) for i in ids]); own=mean([mean([min(rat(i,c,p,w) for w in W) for c in C]) for i in ids])
    bg=[[c for c in C if c[0]==n] for n in (12,48,192)]; top=max((m("blind",[c])/m("build4",[c]),c) for c in C)
    print(f"price {p:6d}: blind {m('blind'):.3f} look {m('look'):.3f} build {m('build4'):.3f} exact rule {own:.3f} | blind/look {m('blind')/m('look'):.3f} blind/build {m('blind')/m('build4'):.3f} blind/exact rule {m('blind')/own:.3f} | blind/build at 12, 48, 192 things",[round(m('blind',c)/m('build4',c),3) for c in bg],"| largest corner",round(top[0],3),top[1])
print("fixed habit of score_more (ask at 1; follow at 10, 100; probe above), mean and dearest kind, kinds above 1.10:")
for p,w in ((1,"ask"),(10,"follow"),(100,"follow"),(1000,"probe"),(10000,"probe")):
    q=[mean([rat(i,c,p,w) for c in C]) for i in ids]; print("  ",p,w,round(mean(q),3),round(max(q),2),sum(x>1.1 for x in q))
