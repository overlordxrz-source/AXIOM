"""Registered reader of ORIGIN1.  python3 origin1_read.py FOLDER | --selftest"""
import sys,glob,random,statistics as S; from math import log2,comb
sys.path.insert(0,'experiments/ding2')
from origin_read import rows
CAP,SLOW=2000,1500; ARM={'keep':('s','m','keep'),'fresh':('s','0','keep'),'v6':('s','m','v6'),'k30':('s','0','k30'),'d4':('s','0','d4')}
def sign(p,n): return sum(comb(n,k) for k in range(p,n+1))/2**n if n else 1.   # one-sided: p or more of n
def flip(d,N=20000):   # one-sided, mean of d larger than 0
    r=random.Random(1); s=sum(d); return (1+sum(sum(x*r.choice((-1,1)) for x in d)>=s for _ in range(N)))/(N+1)
def read(R):
    T={(r['s'],r['W'],r['M'],r['tr']):r for r in R}; A=sorted({r['s'] for r in R}); assert len(T)==13*len(A),(len(T),len(A))
    t=lambda s,w,m,tr:T[s,w,m,tr]['t95'] or CAP
    X={a:{s:[t(s,'s%d'%i,'0' if m=='0' else 's%d'%i,tr) for i in(1,2)] for s in A} for a,(_,m,tr) in ARM.items()}
    print('starts',len(A)); 
    for a in X:
        v=[x for s in A for x in X[a][s]]; print('  %-6s median %5.0f  slow (over %d or never) %d of %d, never within %d: %d'%(a,S.median(v),SLOW,sum(x>SLOW for x in v),len(v),CAP,sum(x>=CAP for x in v)))
    n=[t(s,'n0','0','d4') for s in A]; print('  unpractised, d4: median %.0f, never %d of %d'%(S.median(n),sum(x>=CAP for x in n),len(n)))
    D=[s for s in A if max(X['keep'][s])>=2*min(X['keep'][s])]; w=0; out=[]
    for s in D:
        l=lambda a,b:log2(t(s,a,b,'keep')); m=abs(l('s1','s1')+l('s2','s1')-l('s1','s2')-l('s2','s2')); q=abs(l('s1','s1')+l('s1','s2')-l('s2','s1')-l('s2','s2')); w+=m>q; out.append((s,round(m/2,2),round(q/2,2)))
    p=sign(w,len(D)); print('Q1 twins differ at least twofold in %d starts; the time follows the memory in %d; p = %.4f -> %s'%(len(D),w,p,'undecided (fewer than 6 starts)' if len(D)<6 else 'MEMORY' if p<=.05 else 'not shown')); print('   start, memory part, weights part:',out)
    sl=lambda a,s:sum(x>SLOW for x in X[a][s])
    for q,a,b in(('Q2','v6','keep'),('Q3','k30','fresh'),('Q4','d4','fresh')):
        d=[sl(b,s)-sl(a,s) for s in A]; p=flip(d); print('%s fewer slow runs with %s than with %s: %d against %d, p = %.4f -> %s'%(q,a,b,sum(sl(a,s) for s in A),sum(sl(b,s) for s in A),p,'YES' if p<=.0125 else 'not shown'))
    g=lambda a,s:S.mean(log2(x) for x in X[a][s])
    for a in('v6','k30'):
        d=[g(a,s)-g('d4',s) for s in A]; k=sum(x>0 for x in d); z=sum(x!=0 for x in d); print('secondary: d4 earlier than %s in %d of %d starts, factor %.2f, two-sided p = %.4f'%(a,k,z,2**S.mean(d),min(1,2*sign(max(k,z-k),z))))
    c=[.191*T[s,'s1','0','d4']['pu']+t(s,'s1','0','d4') for s in A]; k=sum(a<b for a,b in zip(c,n)); z=sum(a!=b for a,b in zip(c,n)); p=sign(k,z); print('Q5 practice still pays, its calculation charged, both with d4: cheaper in %d of %d, factor %.2f, p = %.4f -> %s'%(k,z,2**S.mean(log2(b/a) for a,b in zip(c,n)),p,'YES' if p<=.0125 else 'not shown'))
    rs=[]
    for s in A:
        for i in(0,1):
            f,h=X['keep'][s][i],X['keep'][s][1-i]; e=[.191*T[s,'s%d'%(j+1),'s%d'%(j+1),'keep']['pu'] for j in(i,1-i)]; rs.append(e[0]+f if f<=1000 else e[0]+1000+e[1]+h)
    for a in('d4',): v=[.191*T[s,'s%d'%i,'0',a]['pu']+X[a][s][i-1] for s in A for i in(1,2)]
    print('secondary: restart with another twin after 1,000 updates, all charged: mean %.0f, median %.0f; d4: mean %.0f, median %.0f (lower limits, cap)'%(S.mean(rs),S.median(rs),S.mean(v),S.median(v)))
def made(effect):
    r=random.Random(4); R=[]
    for s in range(40):
        b=r.gauss(9.5,.3); mem=[r.random()<.3 for _ in range(2)]; f=lambda slow,x=0:min(CAP,int(2**(b+r.gauss(0,.1)+x+(2.5 if slow else 0))))
        def add(w,m,tr,v): R.append(dict(s=s,W=w,M=m,tr=tr,t95=None if v>=CAP else v,pu=1200))
        for i in(0,1):
            for j in(0,1): add(f's{i+1}',f's{j+1}','keep',f(mem[j] if effect else r.random()<.3))
            for m,tr in((f's{i+1}','v6'),('0','k30'),('0','d4')): add(f's{i+1}',m,tr,f(False if effect else r.random()<.3))
            add(f's{i+1}','0','keep',f(r.random()<.4 if effect else r.random()<.3))
        add('n0','0','d4',f(effect,0))
    return R
if __name__=='__main__':
    if sys.argv[1]=='--selftest':
        for e in(True,False): print('== made data,','effects built in' if e else 'no effect'); read(made(e))
    else:
        for f in glob.glob(sys.argv[1]+'/*.err'):
            if open(f).read(): print('ERRORS IN',f)
        read(list(rows(sorted(glob.glob(sys.argv[1]+'/o*.txt')))))
