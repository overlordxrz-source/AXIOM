# can my own search also reach 52 left (the reader's number)?  every exchange of two kept groups against two others, from my choice with 53
import own_check as o,itertools as it
g={int(l.split(' ')[1]):int(l.split(' ')[2]) for l in open(o.root+'wide_gen.txt') if l[:2]=='G '}; T=o.pooled()
sol=[{tuple(sorted(g[int(a)] for a in p.split(','))) for p in t[1]} for t in T.values() if t[0]==2]; bit={}
for k,s in enumerate(sol):
    for p in s: bit[p]=bit.get(p,0)|1<<k
el=sorted({a for p in bit for a in p}); K=len(sol); non=0
B={a:{b:bit.get((min(a,b),max(a,b)),0) for b in el} for a in el}
def left(c):
    m=0
    for i,a in enumerate(c):
        for b in c[i:]: m|=B[a][b]
    return K-m.bit_count()
cur=[0,1,2,3,8,13,15,21,22,23,25,26,27,40,42,43,66,72,121]; now=left(cur); print('start',now); go=True
while go:
    go=False
    for i,j in it.combinations(range(19),2):
        rest=[c for k,c in enumerate(cur) if k not in(i,j)]; m=0
        for x,a in enumerate(rest):
            for b in rest[x:]: m|=B[a][b]
        add={}
        for a in el:
            if a in rest: continue
            q=B[a][a]
            for b in rest: q|=B[a][b]
            add[a]=m|q
        for a,b in it.combinations(add,2):
            v=K-(add[a]|add[b]|B[a][b]).bit_count()
            if v<now: now=v; cur2=rest+[a,b]; go=True
        if go: cur=sorted(cur2); print('better',now,cur); break
print('end',now,'checked again',left(cur))
