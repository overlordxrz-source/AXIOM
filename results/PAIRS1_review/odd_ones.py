import random,itertools as it,own_check as o
T=o.pooled(); C=o.companions(); P={a:o.prog(s) for a,s in C.items()}
EX=[list(w) for n in(3,4,5) for w in it.product((-1,0,1,2),repeat=n)]; X3=[list(w) for w in it.product((-1,0,1,2),repeat=3)]
def short(p,a,b):             # the exact short test of the text: all pieces of 3 to 5, all further pieces of 3
    d={}
    for u in EX:
        q=(p(u),P[a](u),P[b](u)); d.setdefault(q,[]).append(u)
    for q,us in d.items():
        for e in X3:
            for side in(0,1):
                r={}
                for u in us:
                    w=u+e if side==0 else e+u; r.setdefault((p(w),P[a](w),P[b](w)),u)
                if len(r)>1: x,y=list(r.values())[:2]; return x,y,('behind','front')[side],e,list(r)[:2]
R2=random.Random(3); resc=sorted(i for i in T if T[i][0]==2); import stability as s
for i in R2.sample(resc,150):
    a,b=sorted(R2.sample(range(147),2))
    if '%d,%d'%(a,b) not in T[i][1] and s.stands([s.P(T[i][2]).table(),s.C[a],s.C[b]]): print('unlisted, not refuted by my long lists:',i,T[i][2],'|',C[a],'|',C[b],'| exact short test:',short(o.prog(T[i][2]),a,b))
for i in(582,642):
    p=o.prog(T[i][2]); print(i,T[i][2],'listed',T[i][1])
    for q in T[i][1]:
        a,b=map(int,q.split(',')); d={}; w=None
        for u in s.U:
            k=(p(u),P[a](u),P[b](u))
            v=d.setdefault(k,u)
            if v is u: continue
            for e in s.E:
                for side in(0,1):
                    f=lambda z:z+e if side==0 else e+z; m=[(z(f(u)),z(f(v))) for z in(p,P[a],P[b])]
                    if any(x!=y for x,y in m): w=(v,u,('behind','front')[side],e,m); break
                if w: break
            if w: break
        print('   ',C[a],'|',C[b],'| lengths',len(w[0]),len(w[1]),'| values now',k,'| witness',w)
