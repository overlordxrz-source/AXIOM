"""LETTERS1: does the first join or do the letters held carry the advantage?  Rule: research/preregistrations/LETTERS1.md
run:  python3 -B letters1.py run OUT FIRST LAST   |  read: python3 -B letters1.py read FILES...  |  test"""
import sys,os,re,math,itertools,statistics as st
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
FORM={'dxy':('dab','dbc'),'xyd':('abd','bcd'),'xdy':('adb','bdc'),'ydx':('bda','cdb'),'dyx':('dba','dcb'),'yxd':('bad','cbd')}; FIT=('dxy','xyd'); NOT=('xdy','ydx','dyx','yxd')
def flip(x): return sum(sum(a*b for a,b in zip(x,z))>=sum(x)-1e-12 for z in itertools.product((1,-1),repeat=len(x)))/2**len(x)
def up(x): return st.mean(x)+2.365*st.stdev(x)/math.sqrt(len(x))   # upper end of the 95% t interval for 8 pairs
def read(t,mark,out=print):
    S=sorted({k[1] for k in t}); I={f:[math.log(t['ab',s,g][mark]/t['ab',s,a][mark])+math.log(t['bc',s,a][mark]/t['bc',s,g][mark]) for s in S] for f,(a,g) in FORM.items()}
    F=[st.mean(I[f][i] for f in FIT) for i in range(len(S))]; N=[st.mean(I[f][i] for f in NOT) for i in range(len(S))]; D=[a-b for a,b in zip(F,N)]
    for f in FORM: out('  ',f,'fits' if f in FIT else 'same letters, product absent',FORM[f],'I mean %.2f, positive %d of %d'%(st.mean(I[f]),sum(v>0 for v in I[f]),len(S)))
    for n,x in(('I fitting words',F),('I same letters, other order',N),('difference D',D)): out('  %-28s mean %.2f, p %.4f, upper end %.2f |'%(n,st.mean(x),flip(x),up(x)),' '.join('%.2f'%v for v in x))
    h=st.mean(F)/2
    if flip(F)>.05: v='NOT READ: the known effect does not come back'
    elif flip(D)<=.05 and flip(N)<=.05: v='BOTH'
    elif flip(D)<=.05 and up(N)<h: v='JOIN'
    elif flip(N)<=.05 and up(D)<h: v='LETTERS (or another general trace)'
    else: v='UNDECIDED'
    out('  VERDICT at this mark:',v); return v
def load(P):
    t={}
    for p in P:
        for l in open(p):
            m=re.match(r'(\w\w) (\d+) (\w+) \.95 (\w+) \.5 (\w+)',l)
            if m: t[m[1],int(m[2]),m[3]]=[3010 if x=='None' else int(x) for x in(m[4],m[5])]
    return t
if __name__=='__main__':
    if sys.argv[1]=='run':
        import torch; from route import move
        o=open(sys.argv[2],'a')
        for s in range(int(sys.argv[3]),int(sys.argv[4])+1):
            for arm in('ab','bc'):
                w=torch.load(f'scratch/route1_net/r_{arm}_{s}.pt',weights_only=False)
                for f in FORM:
                    for q in FORM[f]: n,h,a,z=move(w,q,.003,3000,seed=22); print(f'{arm} {s} {q} .95 {n} .5 {h} end {a:.3f}',file=o,flush=True)
        print('END',file=o,flush=True)
    if sys.argv[1]=='read':
        t=load(sys.argv[2:]); print('runs',len(t),'of 192, not finished within 3,000:',sum(v[0]==3010 for v in t.values())); assert len(t)==192
        a=[print('mark',m) or read(t,i) for i,m in enumerate(('.95 right (decides)','.5 right (beside)'))]; print('FINAL:',a[0],'| firm' if a[0]==a[1] else '| not firm: the half-right mark says '+a[1])
    if sys.argv[1]=='test':
        import random
        def world(fit,non,sd=.35,seed=0):
            r=random.Random(seed); t={}
            for s in range(11,19):
                for f,(a,g) in FORM.items():
                    e=fit if f in FIT else non
                    for arm in('ab','bc'):
                        for q,own in((a,'ab'),(g,'bc')): t[arm,s,q]=[max(10,round(400*math.exp(r.gauss(0,sd)-(e/2 if own==arm else 0))))]*2
            return read(t,0,lambda *a:None)
        c=lambda *k:[world(*k,seed=i) for i in range(200)]
        for n,k,w in(('join only',(1.2,0),'JOIN'),('letters only',(1.2,1.2),'LETTERS (or another general trace)'),('both',(1.2,.6),'BOTH'),('nothing',(0,0),'NOT READ: the known effect does not come back')):
            R=c(*k); print(n,{v:R.count(v)/200 for v in sorted(set(R))}); assert max(set(R),key=R.count)==w
