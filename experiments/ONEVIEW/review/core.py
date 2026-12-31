import numpy as np, itertools, json, time
A=r"C:\Users\ovrlrd\Downloads\AXIOM_CONTINUE_2026-12-30\AXIOM\results"
def views(n):  # bases as sorted tuples, via rank test on combinations
    N=1<<n; out=[]
    for c in itertools.combinations(range(1,N),n):
        s={0}
        ok=True
        for v in c:
            if v in s: ok=False;break
            s|={x^v for x in s}
        if ok: out.append(c)
    return np.array(out)
def worlds(B,n):  # W[b,y]= world x with <B[b,i],x>=y_i : x = sum y_i * dual_i ; dual by brute lookup
    N=1<<n; par=np.array([[bin(a&b).count('1')&1 for b in range(N)] for a in range(N)])
    Y=np.zeros((len(B),N),int)
    for i in range(n): Y|=par[B[:,i]]<<i
    return np.argsort(Y,axis=1)
class Pricer:
    def __init__(s,n):
        s.n=n; cubes=list(itertools.product((0,1,2),repeat=n)); s.id={c:i for i,c in enumerate(cubes)}
        s.lev=[[c for c in cubes if c.count(2)==k] for k in range(n+1)]
        s.points=np.array([s.id[tuple((x>>i)&1 for i in range(n))] for x in range(1<<n)]); s.M=len(cubes); s.plan=[]
        for k in range(1,n+1):
            ids=np.array([s.id[c] for c in s.lev[k]]); lo=[];hi=[]
            for c in s.lev[k]:
                op=[i for i in range(n) if c[i]==2]
                lo.append([s.id[c[:i]+(0,)+c[i+1:]] for i in op]); hi.append([s.id[c[:i]+(1,)+c[i+1:]] for i in op])
            s.plan.append((k,ids,np.array(lo),np.array(hi)))
        s.top=s.id[(2,)*n]
    def __call__(s,G):  # G rows x worlds -> total questions
        R=len(G); ones=np.zeros((s.M,R),np.int16); cost=np.zeros((s.M,R),np.int16); ones[s.points]=G.T
        for k,ids,lo,hi in s.plan:
            ones[ids]=ones[lo[:,0]]+ones[hi[:,0]]
            b=cost[lo[:,0]]+cost[hi[:,0]]
            for j in range(1,k): np.minimum(b,cost[lo[:,j]]+cost[hi[:,j]],out=b)
            o=ones[ids]; b+=1<<k; b[(o==0)|(o==1<<k)]=0; cost[ids]=b
        return cost[s.top]
