"""The assessment's weaker rule: at least 400 problems, at least 20 kinds, no kind over 10%, before any eye check. A function counts once, under its rarest routine family."""
import json,os,sys,collections,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import code_pairs as P
c=collections.Counter()
for i in P.has:
    f=[P.fam.get(m,m) for m in P.rows[i]['m'] if m in P.two]
    if f: c[min(f,key=lambda x:sum(P.fam.get(m,m)==x for m in P.two))]+=1
def capped(c):
    n=sum(c.values())
    for _ in range(200):
        n=sum(min(v,max(1,int(.1*n))) for v in c.values())
    return n
print('functions in families that link 2 or more fields',sum(c.values()),'families',len(c),'biggest',c.most_common(3),'| after cutting every family to 10%:',capped(c))
