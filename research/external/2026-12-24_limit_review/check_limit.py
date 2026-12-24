"""Standard library only. Run python3 check_limit.py. Optionally add the path
to a working copy of the export after generating the independent rerun tables
as described in REPRODUCE.md. Never executes code in the export."""
from fractions import Fraction as F
from itertools import product
from math import log2, fsum
from statistics import NormalDist
from pathlib import Path
import sys

def require(ok):
    if not ok:
        raise AssertionError('check failed')

def lifetime(n, V, B, horizon):
    q = min(F(B,V), F(1))
    # With B >= V this example tests an integral number of whole ways.
    require(B <= V or (B % V == 0 and n % (B//V) == 0))
    width = max(1, B//V)
    m = n//width
    survival, surprise = [], []
    for t in range(horizon+1):
        a,r = divmod(t*width,n)
        risk = [(1-q)**(a+int(i<r)) for i in range(n)]
        s = sum(risk)/n
        survival.append(s)
        if t < horizon and s:
            surprise.append(fsum(float(x/n)*log2(float(n*s/x)) for x in risk if x))
    solved = 1-survival[-1]+q*(horizon-sum(survival[:-1]))
    expected = m/q - F(m-1,2)
    require(expected == sum(survival[:m])/q)
    return [float(x) for x in (expected,1-survival[-1],solved,q*horizon,fsum(surprise))]

def exhaust(sizes, B, weights, rounds):
    # Every weak composition of B is included, also split budgets.
    choices=[x for x in product(range(B+1),repeat=len(sizes)) if sum(x)==B]
    states={tuple(weights)}
    g=list(weights)
    paths=0
    for t in range(1,rounds+1):
        states={tuple(a*F(v-y,v) for a,v,y in zip(p,sizes,x))
                for p in states for x in choices}
        paths+=len(choices)**t
        j=max(range(len(g)),key=lambda i:g[i]*B/sizes[i])
        g[j]*=F(sizes[j]-B,sizes[j])
        require(sum(g)==min(map(sum,states)))
        if len(set(sizes))==len(set(weights))==1:
            n=len(g)
            a,r=divmod(t,n)
            q=F(B,sizes[0])
            require(sum(g)==(1-q)**a*(1-q*r/n))
    return paths

def pairs(root):
    folder=Path(root)/'scratch'/'never'
    def read(num,label):
        d={}
        for i in range(5):
            for line in (folder/f'p{num}_{i}.txt').read_text().splitlines():
                x=line.split()
                if not x or x[0]!=label: continue
                key=(x[1],int(x[2]))
                require(key not in d)
                d[key]=list(map(int,x[4 if num==2 else 3:]))
        return d
    p,r=read(2,'P'),read(3,'Q')
    require(len(p)==954 and p.keys()==r.keys())
    print('subset cells n pair-only solo-only both neither | pair-smaller same larger')
    for nm in ['open','hard']:
        for j in [0,1]:
            k=[i for i in p if i[0]==nm and not p[i][0] and not p[i][1+j]]
            rows=[(p[i][4+j],r[i][0],p[i][18+2*j]-r[i][4]) for i in k]
            counts=[sum((x,y)==z for x,y,_ in rows) for z in [(1,0),(0,1),(1,1),(0,0)]]
            print(nm,3+j,len(k),*counts,'|',*[sum((int(d>0)-int(d<0))==b for _,_,d in rows) for b in [-1,0,1]])
    rs=[line.split() for i in range(5) for line in (folder/f'rt_{i}.txt').read_text().splitlines() if line.startswith('D ')]
    require(len(rs)==508)
    print('redraw trials, distinct machines, capped mean saving:',len(rs),len({x[2] for x in rs}),sum(int(x[4])-int(x[5]) for x in rs)/len(rs))
    costs=[int(line.split()[3]) for i in range(5) for line in (folder/f'rt_{i}.txt').read_text().splitlines() if line.startswith('L ')]
    print('redraw total training, total saving over 508:',sum(costs),sum(int(x[4])-int(x[5]) for x in rs))
    bc=[list(map(int,line.split()[2::2])) for i in range(5) for line in (folder/f'bc_{i}.txt').read_text().splitlines() if line.startswith('C ')]
    require(len(bc)==254)
    print('blindcost over-cap successes by size:',*[sum(x[j]>10**6 for x in bc) for j in range(6)])

if __name__=='__main__':
    print('B | mean first | P(hit by 400) | E solved | oracle | expected latent bit gap')
    for B in (72,360,720,7200,64800):
        print(B,*(f'{x:.6f}' for x in lifetime(90,720,B,400)))
    paths=cases=0
    for n in (2,3):
        for sizes in [(v,)*n for v in (2,3,4)]+[tuple(range(3,3+n))]:
            for B in range(1,min(3,min(sizes))+1):
                for w in [[1]*n,list(range(1,n+1))]:
                    paths+=exhaust(sizes,B,[F(a,sum(w)) for a in w],5)
                    cases+=1
    print('all-miss exhaustive checks through horizon 5:',cases,'settings,',paths,'allocation sequences (duplicates merged)')
    # Coarsening can eliminate all observed divergence.
    p0=[F(x,20) for x in (8,2,5,5)]
    p1=[F(x,20) for x in (8,12,0,0)]
    avg=[(a+b)/2 for a,b in zip(p0,p1)]
    require(sum(p0)==sum(p1)==1 and avg[0]==max(avg) and p0[0]==p1[0])
    print('greedy observation gap 0, per-round oracle advantage in world 1:',max(p1)-p1[0])
    print('overlap, greedy vs alternating mean first:',1/F(36,100),2/F(64,100)-F(1,2))
    print('LIVE2 net per 100, raw and strict:',100*(122-68)/6202,100*(90-54)/6202)
    z=NormalDist().inv_cdf(.975)+NormalDist().inv_cdf(.9)
    for effect in (.58,.45,.29):
        f=(z*.23/effect)**2
        print('effect, nominal cases, files:',effect,round(6202*f),round(317*f))
    if len(sys.argv)>1: pairs(sys.argv[1])
