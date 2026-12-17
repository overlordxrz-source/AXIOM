import numpy as np, itertools, time
n=15; N=2**n; z=np.arange(N,dtype=np.int32); M=N-1
rot=[((z>>k)|(z<<(n-k)))&M for k in range(n)]
def val(y):
    s=np.zeros(N,bool); s[y]=True; return s.all()
r=range(1,n); t0=time.time()
maj=lambda a,b,c:(a&b)|(a&c)|(b&c)
out={}
def scan(name,g,combos,ns):
    ok=[];k=0
    for o in combos:
        for s in itertools.product((0,M),repeat=ns):
            k+=1
            if val(g([rot[x]^t for x,t in zip(o,s)])): ok.append((o,tuple(int(bool(v)) for v in s)))
    out[name]=ok; print(name,len(ok),'/',k,len({o for o,_ in ok}),ok[:8],round(time.time()-t0),flush=True)
c1=[(b,)+c for b in r for c in itertools.combinations([x for x in r if x!=b],3)]
scan('b&maj(cde)',lambda v:rot[0]^(v[0]&maj(*v[1:])),c1,4)
c2=list(itertools.combinations(r,4))
scan('and4',lambda v:rot[0]^(v[0]&v[1]&v[2]&v[3]),c2,4)
scan('b&(c|d|e)',lambda v:rot[0]^(v[0]&(v[1]|v[2]|v[3])),c1,4)
c3=[(b,c)+d for b,c in itertools.permutations(r,2) for d in itertools.combinations([x for x in r if x not in(b,c)],2)]
scan('b&(c|(d&e))',lambda v:rot[0]^(v[0]&(v[1]|(v[2]&v[3]))),c3,4)
scan('b&c&(d|e)',lambda v:rot[0]^(v[0]&v[1]&(v[2]|v[3])),[a+b for a in itertools.combinations(r,2) for b in itertools.combinations([x for x in r if x not in a],2)],4)
