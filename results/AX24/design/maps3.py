import numpy as np, itertools, time
n=15; N=2**n; P=2**np.arange(n)
# work on packed ints: rotation-based, so validity = bijectivity of 2^15 table; vectorised
z=np.arange(N,dtype=np.int32); M=N-1
rot=[((z>>k)|(z<<(n-k)))&M for k in range(n)]   # bit i of rot[k] = z_{i+k}
def val(y):
    s=np.zeros(N,bool); s[y]=True; return s.all()
t0=time.time()
def scan(name,g,combos,ns):
    ok=[];k=0
    for o in combos:
        for s in itertools.product((0,M),repeat=ns):
            k+=1
            if val(g(o,s)): ok.append((o,tuple(int(bool(v)) for v in s)))
    print(name,len(ok),'/',k,ok[:16],round(time.time()-t0),flush=True)
r=range(1,n)
c1=[(b,)+c for b in r for c in itertools.combinations([x for x in r if x!=b],3)]
scan('5,1 b&(cde)',lambda o,s:rot[0]^((rot[o[0]]^s[0])&(rot[o[1]]^rot[o[2]]^rot[o[3]]^s[1])),c1,2)
c2=[a+b for a in itertools.combinations(r,2) for b in itertools.combinations([x for x in r if x not in a],2) if a<b]
scan('5,1 (bc)(de)',lambda o,s:rot[0]^((rot[o[0]]^rot[o[1]]^s[0])&(rot[o[2]]^rot[o[3]]^s[1])),c2,2)
c3=[a+b for a in itertools.combinations(r,2) for b in itertools.permutations([x for x in r if x not in a],2)]
scan('5,3 abc^(d e~)',lambda o,s:rot[0]^rot[o[0]]^rot[o[1]]^((rot[o[2]]^s[0])&(rot[o[3]]^s[1])),c3,2)
