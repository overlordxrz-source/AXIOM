"""Own check of SKIP_REASONS, all sets at once (numpy).  S = bit pattern over the 2^n settings.  python3 b_reasons.py N"""
import sys, itertools as I, numpy as np
n=int(sys.argv[1]); T=list(I.product((0,1),repeat=n)); m=len(T); S=np.arange(1,1<<m,dtype=np.int64)
ix={t:k for k,t in enumerate(T)}; has=lambda k:(S>>k&1).astype(bool)
H=[has(k) for k in range(m)]
def kept(f,k):
    ok=np.ones(len(S),bool)
    for q in I.product(range(m),repeat=k):
        if list(q)!=sorted(q): continue
        z=ix[tuple(f(*(T[j][i] for j in q)) for i in range(n))]
        if z in q: continue
        a=H[q[0]].copy()
        for j in q[1:]: a&=H[j]
        ok&=~a|H[z]
    return ok
B=dict(majority=kept(lambda a,b,c:int(a+b+c>1),3),sums=kept(lambda a,b,c:a^b^c,3),smaller=kept(min,2),larger=kept(max,2))
parts=[p for p in I.product((0,1,2),repeat=n)]            # 2 = not asked
def mask(p,extra=None): return sum(1<<k for k,t in enumerate(T) if all(v==2 or t[i]==v for i,v in enumerate(p)) and (extra is None or t[extra[0]]==extra[1]))
F={}                                                    # (p,q,v): q=v follows from p, p can occur
occ={p:(S&mask(p))!=0 for p in parts}
for p in parts:
    for q in range(n):
        if p[q]==2:
            for v in (0,1): F[p,q,v]=occ[p]&((S&mask(p,(q,1-v)))==0)
sub=lambda p:[r for r in I.product(*[((v,2) if v!=2 else (2,)) for v in p])]
one=np.ones(len(S),bool); yes_a=one.copy(); yes_b=one.copy(); no_a=one.copy(); no_b=one.copy(); setdep=one.copy()
for (p,q,v),f in F.items():
    if not f.any(): continue
    rs=sub(p); g=lambda cond:np.logical_or.reduce([F[r,q,v] for r in rs if cond(r)])
    one&=~f|g(lambda r:sum(x!=2 for x in r)<=1)
    if v: yes_a&=~f|g(lambda r:r.count(0)==0); no_b&=~f|g(lambda r:r.count(0)<=1)      # for larger: a yes needs at most one earlier yes -> below
    else: yes_b&=~f|g(lambda r:r.count(0)<=1); no_a&=~f|g(lambda r:r.count(1)==0)
# mirrored second half for 'larger': a yes needs at most one earlier yes
yes_c=np.ones(len(S),bool)
for (p,q,v),f in F.items():
    if v and f.any(): yes_c&=~f|np.logical_or.reduce([F[r,q,v] for r in sub(p) if r.count(1)<=1])
for q in range(n):
    for A in I.product((0,1),repeat=n):                  # which were asked
        if A[q]: continue
        ps=[p for p in parts if all((p[i]!=2)==bool(A[i]) for i in range(n))]
        some=np.logical_or.reduce([F[p,q,0]|F[p,q,1] for p in ps]); allf=np.logical_and.reduce([~occ[p]|F[p,q,0]|F[p,q,1] for p in ps]); setdep&=~some|allf
print("things",n,"sets",len(S),{k:int(v.sum()) for k,v in B.items()})
print("disagreements: majority",int((one!=B["majority"]).sum()),"| sums",int((setdep!=B["sums"]).sum()),"| smaller",int(((yes_a&yes_b)!=B["smaller"]).sum()),"| larger",int(((no_a&yes_c)!=B["larger"]).sum()))
print("halves alone: 'a yes follows from yeses alone' against smaller",int((yes_a!=B["smaller"]).sum()),"| 'a no needs at most one no' against smaller",int((yes_b!=B["smaller"]).sum()))
none=~(B["majority"]|B["sums"]|B["smaller"]|B["larger"]); print("kept by none",int(none.sum()),"of them with one of the four patterns",int((none&(one|setdep|(yes_a&yes_b)|(no_a&yes_c))).sum()))
one_setting=np.array([bin(s).count("1")==1 for s in S.tolist()]); print("sets with one setting",int(one_setting.sum()),"all four kept and all four patterns",bool((one&setdep&yes_a&yes_b&no_a&yes_c)[one_setting].all() and all(v[one_setting].all() for v in B.values())))
