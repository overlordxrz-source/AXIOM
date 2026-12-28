"""Five general methods on every case, all steps counted; writes natural_cases.json. Methods never see the field."""
import json,math,sys,time,random,itertools
from natural_fams import *
CAP=3000000
class Over(Exception): pass
def lim():
    if C.c>CAP: raise Over
def srt(f): C.c+=int(f.n*math.log2(max(2,f.n))); return sorted(range(f.n),key=lambda i:-f.w[i])
def fill(f,S,order,skip):
    got=[]
    for i in order:
        if i not in skip and f.can(S,i): S=f.add(S,i); got.append(i)
    return S,got
def greedy(f):
    o=srt(f); return sum(f.w[i] for i in fill(f,f.start(),o,())[1])
def repair(f):
    """best first; then throw one chosen thing out, fill up best first again, keep if better, until nothing helps"""
    o=srt(f); _,cur=fill(f,f.start(),o,()); best=sum(f.w[i] for i in cur); go=True
    while go:
        go=False
        for x in list(cur):
            lim(); S=f.start(); 
            for i in cur:
                if i!=x: S=f.add(S,i)
            _,g=fill(f,S,o,set(cur)); v=best-f.w[x]+sum(f.w[i] for i in g); C.c+=len(g)
            if v>best: cur=[i for i in cur if i!=x]+g; best=v; go=True; break
    return best
def table(f):
    L={f.key(f.start(),0):(0,f.start())}
    for k in range(f.n):
        N={}
        for v,S in L.values():
            lim(); opts=[(v,S)]
            if f.can(S,k): opts.append((v+f.w[k],f.add(S,k)))
            for x,T in opts:
                q=f.key(T,k+1) if k+1<f.n else 0; C.c+=1
                if q not in N or N[q][0]<x: N[q]=(x,T)
        L=N
    return max(v for v,_ in L.values())
def allsets(f,lo,hi):
    out=[(f.start(),0,())]
    for i in range(lo,hi):
        lim(); out+=[(f.add(S,i),v+f.w[i],T+(i,)) for S,v,T in out if f.can(S,i)]
    return out
def middle(f):
    h=f.n//2; A={}
    for S,v,T in allsets(f,0,h):
        q=f.key(S,h); C.c+=1
        if q not in A or A[q][0]<v: A[q]=(v,S)
    B=sorted(allsets(f,h,f.n),key=lambda x:-x[1]); C.c+=int(len(B)*math.log2(len(B)+1))
    A=sorted(A.values(),key=lambda x:-x[0]); C.c+=int(len(A)*math.log2(len(A)+1)); best=0
    for v,S in A:
        if v+B[0][1]<=best: break
        for _,x,T in B:
            C.c+=1; lim()
            if v+x<=best: break
            U=S; ok=True
            for i in T:
                if not f.can(U,i): ok=False; break
                U=f.add(U,i)
            if ok: best=v+x; break
    return best
def cutoff(f):
    o=srt(f); best=[0]
    def go(p,S,v,rest):
        lim(); best[0]=max(best[0],v)
        live=[i for i in rest if f.can(S,i)]; C.c+=len(live)
        if not live or v+sum(f.w[i] for i in live)<=best[0]: return
        go(p,f.add(S,live[0]),v+f.w[live[0]],live[1:]); go(p,S,v,live[1:])
    go(0,f.start(),0,o); return best[0]
M={'first':greedy,'repair':repair,'table':table,'middle':middle,'cutoff':cutoff}
def runall(f):
    r={}
    for m,g in M.items():
        C.c=0
        try: v=g(f)
        except Over: v=None
        r[m]=(v,C.c)
    return r
def brute(f):
    return max(v for _,v,_ in allsets(f,0,f.n))
def measure(f,r):
    """sees only 'is this set allowed'. exchange share; width of the middle cut; share of allowed sets. Cost counted."""
    C.c=0; sets=[(S,T) for S,_,T in allsets(f,0,f.n)]; by={}
    for S,T in sets: by.setdefault(len(T),[]).append((S,T))
    ok=tot=0; ks=[k for k in by if k>=1 and k+1 in by]
    for _ in range(100):
        k=r.choice(ks) if ks else None
        if k is None: break
        A=r.choice(by[k]); B=r.choice(by[k+1]); tot+=1; ok+=any(f.can(A[0],i) for i in B[1] if i not in A[1])
    allowed={T for _,T in sets}; h=f.n//2; Ls=[T for T in allowed if all(i<h for i in T)]; Rs=[T for T in allowed if all(i>=h for i in T)]
    rows={tuple((a+b) in allowed for b in Rs) for a in Ls}; C.c+=len(Ls)*len(Rs)
    return ok/tot if tot else 1.,math.log2(len(rows))/h,math.log2(len(sets))/f.n,max(by)/f.n,C.c
def look(f):
    t=f.text(); num=[int(x) for x in t.replace('\n',' ').split() if x.lstrip('-').isdigit()]; tok=t.split()
    return [len(t)/f.n,len(tok)/f.n,math.log10(1+sum(num)/len(num)) if num else 0.,len(set(tok))/len(tok),float(any(c.isalpha() for c in t)),
            (max(num)/(1+sum(num)/len(num)) if num else 0.)]
if __name__=='__main__':
    N,N0,I,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; t0=time.time(); rows=[]; bad=0; only=sys.argv[5].split(',') if len(sys.argv)>5 else list(FIELDS)
    for fi,(field,L) in enumerate(FIELDS.items()):
        if field not in only: continue
        for F in L:
            for d in (0,1):
                for worth in ('free','tied'):
                    R=[]; R0=[]; ms=[]; lk=[]
                    for s in range(I):
                        sd=hash((fi,F.__name__.__len__(),d))%1000*100+s+ (50000 if worth=='tied' else 0)
                        f=make(F,sd,N,d,worth); r=runall(f); ex=[r[m][0] for m in('table','middle','cutoff') if r[m][0] is not None]
                        if len(set(ex))>1: bad+=1; print('DISAGREE',F.__name__,d,worth,s,r)
                        if not ex: print('NO EXACT',F.__name__,d,worth,s); continue
                        opt=ex[0]; assert all(r[m][0] is None or r[m][0]<=opt for m in M); lk.append(look(f))
                        R.append({m:(r[m][0]/opt if r[m][0] is not None else None,r[m][1]) for m in M})
                        g=make(F,sd+7000000,N0,d,worth); q=runall(g); b=brute(g)
                        for m in('table','middle','cutoff'):
                            if q[m][0]!=b: bad+=1; print('SMALL WRONG',F.__name__,d,worth,m,q[m],b)
                        R0.append({m:(q[m][0]/b,q[m][1]) for m in M}); ms.append(measure(g,random.Random(s)))
                    mean=lambda X:[sum(c)/len(c) for c in zip(*X)]
                    rows.append(dict(field=field,prob=F.__name__,d=d,worth=worth,big=R,small=R0,meas=mean(ms),look=mean(lk)))
        print(field,round(time.time()-t0,1),flush=True)
    print('errors',bad); json.dump(rows,open(out,'w'))
