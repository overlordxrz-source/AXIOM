"""After LETTERS1. Which words favour arm bc?  python3 -B side1.py look FILES.. (exploratory, the 12 words of LETTERS1) | run OUT FIRST LAST | read FILES.. (SIDE1, registered) | test"""
import sys,os,math,random,statistics as st
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from letters1 import flip,up,load
FIRST=('bacd','badc','bdac','bdca'); REST=('acbd','acdb','adcb','cadb','cbad','cbda','cdba','dacb','dbac','dbca','dcba')   # all orders of abcd in which neither ab nor bc stands
def r(t,s,q,m): return math.log(t['ab',s,q][m]/t['bc',s,q][m])
def table(t,W,m):
    S=sorted({k[1] for k in t}); return {q:st.mean(r(t,s,q,m) for s in S) for q in W}
def compare(t,A,B,m,out=print,name='b first minus the rest'):
    S=sorted({k[1] for k in t}); x=[st.mean(r(t,s,q,m) for q in A)-st.mean(r(t,s,q,m) for q in B) for s in S]; out('  %s: mean %.2f, p %.4f, 95%% upper end %.2f |'%(name,st.mean(x),flip(x),up(x)),' '.join('%.2f'%v for v in x)); return st.mean(x),flip(x)
def verdict(t,out=print):
    v=[]
    for m,n in((0,'.95 right (decides)'),(1,'.5 right (beside)')):
        out('mark',n); out('  mean log(time arm ab / time arm bc) per word:',{q:round(x,2) for q,x in table(t,FIRST+REST,m).items()}); a,p=compare(t,FIRST,REST,m,out); v.append(p<=.05)
        for l in 'acd': out('   words that begin with',l,'%.2f'%st.mean(table(t,[q for q in REST if q[0]==l],m).values()))
    z='SUPPORTED on new words' if v[0] else 'NOT SHOWN'; out('VERDICT:',z,'| firm' if v[0]==v[1] else '| not firm'); return z
if __name__=='__main__':
    w=sys.argv[1]
    if w=='look':
        t=load(sys.argv[2:]); W=sorted({k[2] for k in t}); B=[q for q in W if q[0]=='b']; O=[q for q in W if q[0]!='b']
        for m in(0,1): print('mark',m,{q:round(x,2) for q,x in sorted(table(t,W,m).items(),key=lambda x:-x[1])}); compare(t,B,O,m); compare(t,[q for q in B if 'bc' not in q],[q for q in O if 'bc' not in q and 'ab' not in q],m,name='the same, words without ab and bc')
    if w=='run':
        import torch; from route import move
        o=open(sys.argv[2],'a')
        for s in range(int(sys.argv[3]),int(sys.argv[4])+1):
            for arm in('ab','bc'):
                n=torch.load(f'scratch/route1_net/r_{arm}_{s}.pt',weights_only=False)
                for q in FIRST+REST: k,h,a,z=move(n,q,.003,3000,seed=23); print(f'{arm} {s} {q} .95 {k} .5 {h} end {a:.3f}',file=o,flush=True)
        print('END',file=o,flush=True)
    if w=='read':
        t=load(sys.argv[2:]); print('runs',len(t),'of 240, not finished within 3,000:',sum(v[0]==3010 for v in t.values()),'arm ab',sum(v[0]==3010 for k,v in t.items() if k[0]=='ab')); assert len(t)==240; verdict(t)
    if w=='test':
        def world(e,seed):
            g=random.Random(seed); return verdict({(a,s,q):[max(10,round(800*math.exp(g.gauss(0,.5)+(e if a=='ab' and q in FIRST else 0))))]*2 for a in('ab','bc') for s in range(8) for q in FIRST+REST},lambda *a:None)
        for e in(0,.5,1.5): print('built-in effect',e,'supported in',sum(world(e,i)=='SUPPORTED on new words' for i in range(200))/200)
