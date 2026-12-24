import glob,math,statistics as st
def load(pat):
    R={}
    for f in sorted(glob.glob(pat)):
        for l in open(f):
            if l.startswith('ORIGIN start'):
                p=l.split(); d=lambda k:p[p.index(k)+1]; R[int(d('start')),d('weights')+','+d('memory')+','+d('transition')]=((None if d('jump')=='none' else int(d('jump'))) ,int(d('pupdates')),int(d('cap')))
    return R
def binom(k,n): return sum(math.comb(n,i) for i in range(k,n+1))/2**n
TQ={19:2.093,39:2.023}
def cost(R,s,a,c): t,p,cap=R[s,a]; return (t or cap)+c*p
def cmpr(name,R1,a,R2,b,S,ch=.191):
    d=[math.log2(cost(R1,s,a,ch)/cost(R2,s,b,ch)) for s in S]; m=st.mean(d); e=st.stdev(d)/len(d)**.5*TQ[len(d)-1]; k=sum(x>0 for x in d); z=sum(x!=0 for x in d)
    print('%-62s charge %.3f factor for practice %.2f [%.2f, %.2f] cheaper in %d of %d (one-sided p %.4f)'%(name,ch,2**m,2**(m-e),2**(m+e),k,z,binom(k,z)))
F=load('f1_6*.txt'); T=load('f10_6*.txt'); K=load('fk_6*.txt'); S=list(range(611,631))
for n,R in(('f1',F),('f10',T),('keep',K)):
    for a in sorted({k[1] for k in R}):
        q=[R[s,a] for s in S]; print(n,a,'geo %.0f median %.0f reached %d of %d, practice updates %.0f'%(2**st.mean(math.log2(t or c) for t,p,c in q),st.median((t or c) for t,p,c in q),sum(t is not None for t,p,c in q),len(q),st.mean(p for t,p,c in q)),[t for t,p,c in q])
for ch in(0,.191,1):
    cmpr('CROSS1 pair: wd 1, own memory',K,'n0,0,keep',K,'s1,s1,keep',S,ch)
    cmpr('registered pair d4 / d4',F,'n0,0,d4',F,'s1,0,d4',S,ch)
    cmpr('decay only: unpractised d6 / practised d4',F,'n0,0,d6',F,'s1,0,d4',S,ch)
    cmpr('decay+step: d2r20 / d2r10',F,'n0,0,d2r20',F,'s1,0,d2r10',S,ch)
    cmpr('all free: d2r20 / fast practice, d1r20',F,'n0,0,d2r20',T,'s1,0,d1r20',S,ch)
O=load('/Users/overlord/Projects/AXIOM/results/DING2/origin1/o*.txt'); E=load('sec_5*.txt'); S=list(range(501,541)); q=[E[s,'n0,0,d6'][0] for s in S]; print('501-540 unpractised d6: median',st.median(x or 2000 for x in q),'never',sum(x is None for x in q))
for ch in(0,.191): cmpr('501-540: unpractised d6 / committed practised d4',E,'n0,0,d6',O,'s1,0,d4',S,ch); cmpr('501-540: committed d4 / d4',O,'n0,0,d4',O,'s1,0,d4',S,ch)
