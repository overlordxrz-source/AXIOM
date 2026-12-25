# compares the output of pairs.cpp (dev count) with my own counter. Own evaluator in Python with unlimited whole numbers.
# usage: cmp.py THEIRS OWN ITEMS LO HI
import sys,re,itertools,random
from collections import Counter,defaultdict
items=[]
def W(o,a,b):
    if o in('add','mul'): return None if a is None or b is None else (a+b if o=='add' else a*b)
    if o=='els': return b if a is None else a
    if o=='eq': return int(a==b)
    if a is None: return b
    if b is None: return a
    return max(a,b) if o=='max' else min(a,b)
def parse(s):
    t=re.findall(r'[a-z0-9]+|[(),]',s); p=0
    def ex():
        nonlocal p
        n=t[p]; p+=1
        if p<len(t) and t[p]=='(':
            p+=1; a=ex(); assert t[p]==','; p+=1; b=ex(); assert t[p]==')'; p+=1; return (n,a,b)
        return n
    r=ex(); assert p==len(t); return r
def ev(e,L):
    if isinstance(e,tuple): return W(e[0],ev(e[1],L),ev(e[2],L))
    return {'0':0,'1':1,'none':None}.get(e,L.get(e)) if e in('0','1','none') else L[e]
ST={'0':0,'1':1,'none':None}
class P:
    def __init__(s,text):
        s.t=text.strip(); parts=s.t.split(' | '); s.h=None
        if len(parts)==2:
            a,b=parts[0].split('; h<-'); s.h=(ST[a[2:]],parse(b.replace('v','h')))
        a,b=parts[-1].split('; v<-'); s.i=ST[a[2:]]; s.e=parse(b)
    def step(s,st,x):
        v,h=st; nv=ev(s.e,{'v':v,'x':x,'h':h}); nh=ev(s.h[1],{'h':h,'x':x}) if s.h else None; return nv,nh   # the answer reads the OLD helper
    def start(s): return s.i,(s.h[0] if s.h else None)
    def run(s,w,st=None):
        st=st or s.start()
        for x in w: st=s.step(st,x)
        return st
    def table(s,n):
        lev=[((),s.start())]; out={():s.i}
        for _ in range(n):
            lev=[(w+(x,),s.step(st,x)) for w,st in lev for x in items]
            for w,st in lev: out[w]=st[0]
        return out
def part(tab,lists):
    m={}; return tuple(m.setdefault(tab[w],len(m)) for w in lists)
if __name__=='__main__':
    theirs,own,items,LO,HI=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5])
    lists=[w for n in range(LO,HI+1) for w in itertools.product(items,repeat=n)]
    TC={};TL={}
    for l in open(theirs):
        l=l.rstrip('\n')
        if l[:2]=='C ': _,i,s=l.split(' ',2); TC[int(i)]=s
        if l[:2]=='L ':
            h,sol=l.rsplit(' |',1); w=h.split(' ',8); TL[int(w[1])]=(int(w[2]),sol.split(),w[8],int(w[6]))
    OC={};OL={}
    for l in open(own):
        f=l.rstrip('\n').split('\t')
        if f[0]=='C': OC[int(f[1])]=f[2]
        else: OL[f[1]]=(int(f[2]),int(f[3]),f[4],[int(a) for a in f[5].split()],{tuple(map(int,x.split(','))) for x in f[6].split()})
    pc=lambda s:part(P(s).table(HI),lists)
    tk={pc(s):i for i,s in TC.items()}; ok={pc(s):i for i,s in OC.items()}
    print('companions theirs',len(TC),'mine',len(OC),'common',len(set(tk)&set(ok))); mp={ok[k]:tk[k] for k in ok if k in tk}
    ot={pc(s):s for s in OL}; tt={pc(d[2]):i for i,d in TL.items()}
    print('loops theirs',len(TL),'different partitions',len(tt),'| mine',len(OL),len(ot),'| common',len(set(ot)&set(tt)))
    print('only theirs:',[TL[tt[k]][2] for k in tt if k not in ot][:20]); miss=[k for k in ot if k not in tt]; print('only mine:',len(miss))
    for k in miss: big=max((abs(v) for v in P(ot[k]).table(HI).values() if v is not None),default=0); print('   ',ot[k],'| my label',OL[ot[k]][0],'grows',OL[ot[k]][1],'| largest number on lists up to',HI,':','%.3g'%big if big<1e300 else 'huge','| constant' if max(k)==0 else '')
    M=Counter();same=0;extra=[];removed=[];onediff=[];txt=0
    for k in tt:
        if k not in ot: continue
        a=TL[tt[k]];b=OL[ot[k]]; txt+=a[2]==ot[k]; mine=4 if b[1] else b[0]; M[(mine,a[0])]+=1
        if a[0]==4 or mine==4: continue
        mo={mp[x] for x in b[3]}; mt={tuple(sorted((mp[x],mp[y]))) for x,y in b[4]}
        if a[0]==1:
            t={int(x) for x in a[1]}
            if t-mo: extra.append((a[2],t-mo))
            if mo-t: onediff.append((a[2],sorted(mo-t)))
        if a[0]==2:
            t={tuple(map(int,x.split(','))) for x in a[1]}
            if t-mt: extra.append((a[2],t-mt))
        if a[0] in(2,3):
            t={tuple(map(int,x.split(','))) for x in a[1]}
            if mt-t: removed.append((a[2],sorted(mt-t),a[3],len(t)))
    print('same representative text',txt); print('labels (mine exact part only, theirs): 0 nothing 1 one 2 pair 3 no pair 4 grows'); [print('   ',k,v) for k,v in sorted(M.items())]
    print('allowed by theirs, refuted by my exact test (would be a BUG):',len(extra),extra[:5]); print('single companions allowed by my exact part, not by theirs: loops',len(onediff),'companions',sum(len(x[1]) for x in onediff))
    print('pairs allowed by my exact part, not by theirs: loops',len(removed),'pairs',sum(len(x[1]) for x in removed),'| their own count of pairs that fell on long lists, same loops',sum(x[2] for x in removed),', all loops',sum(d[3] for d in TL.values()))
    import pickle; pickle.dump(dict(TC=TC,TL=TL,onediff=onediff,removed=removed,labdiff=[(TL[tt[k]][2],4 if OL[ot[k]][1] else OL[ot[k]][0],TL[tt[k]][0]) for k in tt if k in ot and (4 if OL[ot[k]][1] else OL[ot[k]][0])!=TL[tt[k]][0]]),open('/private/tmp/claude-501/s/723110316957/scratchpad/c2/cmp_%s.pkl'%own.replace('/','_'),'wb'))
