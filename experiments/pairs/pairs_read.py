"""Reads the output of pairs.cpp and applies the rule of PAIRS1.   LIMIT=600 python3 -B pairs_read.py GENFILE COUNTFILE [COUNTFILE ...]      python3 -B pairs_read.py selftest
LIMIT: seconds of solver time for each bound.  FINAL=1 (only together with LIMIT=7200): a bound that is still open counts as "not shown", see the text.
Rescued loop: label 2, it needs a pair.  Group: near copies among the companions (GENFILE), counted as one.
left(kept 19): whatever 19 pairs, or whatever 19 companions, are kept, how many rescued loops find no valid pair among what was kept?  Upper bound from the best choice found, lower bound certified by integer programming."""
import sys,random,itertools as it,numpy as np
from collections import Counter
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csr_matrix
KEEP,FLOOR=19,100; W={True:'met',False:'not met',None:'UNDECIDED'}
def minimal(sets):
    s=sorted({frozenset(x) for x in sets},key=len); r=[]
    for x in s:
        if not any(y<=x for y in r): r.append(x)
    return r
def solve(cost,rows,n,limit,integ=None):
    """least cost·z, z in 0/1, every row (dict, low, high).  Returns (certified lower bound, value found or None, z or None)"""
    r,c,v,lo,hi=[],[],[],[],[]
    for k,(d,a,b) in enumerate(rows):
        for j,x in d.items(): r.append(k); c.append(j); v.append(x)
        lo.append(a); hi.append(b)
    z=milp(np.asarray(cost,float),constraints=LinearConstraint(csr_matrix((v,(r,c)),shape=(len(rows),n)),lo,hi),integrality=np.ones(n) if integ is None else integ,bounds=Bounds(0,1),options=dict(time_limit=limit))
    low=z.mip_dual_bound if z.mip_dual_bound is not None else -np.inf
    return (int(np.ceil(low-1e-6)) if np.isfinite(low) else None),(int(round(z.fun)) if z.x is not None else None),z.x
def hit(sets,limit=600):
    """anchor number: least number of elements meeting every set (certified, found, elements)"""
    sets=minimal(sets); el=sorted(set().union(*sets)); ix={e:i for i,e in enumerate(el)}
    a,b,x=solve(np.ones(len(el)),[({ix[e]:1 for e in s},1,np.inf) for s in sets],len(el),limit); return a,b,[el[i] for i in np.flatnonzero(x>.5)] if x is not None else []
def packing(sets,tries=300,seed=1):
    """sets with pairwise nothing in common, greedy with restarts: a lower bound"""
    sets=minimal(sets); R=random.Random(seed); best=[]
    for t in range(tries):
        used=set(); c=[]
        for x in sorted(sets,key=lambda x:len(x)*(1 if t==0 else R.uniform(.6,1.6))):
            if not used&x: c.append(x); used|=x
        if len(c)>len(best): best=c
    return best
def disjoint(sets,limit=600):
    """largest number of sets with pairwise nothing in common: (found, certified upper bound)"""
    sets=minimal(sets); d={}
    for c,x in enumerate(sets):
        for e in x: d.setdefault(e,{})[c]=1
    a,b,_=solve(-np.ones(len(sets)),[(q,-np.inf,1) for q in d.values()],len(sets),limit); g=len(packing(sets)); return max(g,-b if b is not None else 0),(-a if a is not None else len(sets))
def left(sol,kind,keep=KEEP,limit=600,seed=1):
    """sol: list of sets of pairs (already in groups).  kind 'pairs' or 'parts'.  Returns (certified lower bound, value of the best choice found, that choice)"""
    w=Counter(frozenset(minimal(frozenset(p) for p in s)) if kind=='parts' else frozenset(frozenset(p) for p in s) for s in sol); S=list(w); wt=np.array([w[s] for s in S]); K=int(wt.sum())
    ps=sorted({p for s in S for p in s},key=sorted); pi={p:i for i,p in enumerate(ps)}; el=ps if kind=='pairs' else sorted({a for p in ps for a in p}); ei={a:i for i,a in enumerate(el)}
    if len(el)<=keep: return 0,0,el
    # a good choice: greedy, then exchange one against one until nothing helps, several starts.  F: which pair serves which loop; a new element serves by itself (pairs) or together with what is kept (parts)
    F=np.zeros((len(ps),len(S)),bool)
    for t,s in enumerate(S):
        for p in s: F[pi[p],t]=1
    touch={a:[(pi[p],[ei[b] for b in p if b!=a]) for p in ps if a in p] for a in el} if kind=='parts' else None
    def have(ch):
        q=set(ch); rows=list(ch) if kind=='pairs' else [pi[p] for p in ps if all(ei[a] in q for a in p)]
        return F[rows].any(0) if rows else np.zeros(len(S),bool)
    def gains(ch):
        """loops served by ch, and what every further element would add"""
        h=have(ch); w2=np.where(h,0,wt)
        if kind=='pairs': return int(wt[h].sum()),F@w2
        q=set(ch); g=np.zeros(len(el))
        for a in el:
            rows=[r for r,o in touch[a] if all(b in q for b in o)]
            if rows: g[ei[a]]=w2[F[rows].any(0)].sum()
        return int(wt[h].sum()),g
    deg=(F@wt).astype(float) if kind=='pairs' else np.array([sum((F[r]@wt) for r,_ in touch[a]) for a in el],float); R=np.random.default_rng(seed); best=(-1,None)
    for start in range(4):
        ch=[] if start<3 else [int(x) for x in R.choice(len(el),keep,replace=False)]
        while len(ch)<keep:
            _,g=gains(ch); g=g+1e-6*deg/deg.max()*(1 if start==0 else R.uniform(.2,1.8,len(el)))*(1 if g.max()>0 else 1); g[ch]=-1; ch.append(int(np.argmax(g)))
        now=int(wt[have(ch)].sum()); better=True
        while better:
            better=False
            for i in range(keep):
                rest=ch[:i]+ch[i+1:]; b0,g=gains(rest); g=np.array(g,float); g[rest]=-1; a=int(np.argmax(g))
                if b0+g[a]>now+.5: ch=rest+[a]; now=int(wt[have(ch)].sum()); better=True
        if now>best[0]: best=(now,ch)
    served=lambda c: int(wt[have(c)].sum())
    # certificate: variables = elements, (pairs), loops; a loop is served only if one of its pairs is kept, a pair only if both its parts are
    ne=len(el); np_=len(ps) if kind=='parts' else 0; n=ne+np_+len(S); rows=[({j:1 for j in range(ne)},-np.inf,keep)]
    for t,s in enumerate(S): d={(ne+pi[p] if np_ else pi[p]):-1 for p in s}; d[ne+np_+t]=1; rows.append((d,-np.inf,0))
    if np_:
        for p in ps:
            for a in p: rows.append(({ne+pi[p]:1,ei[a]:-1},-np.inf,0))
    integ=np.zeros(n); integ[:ne]=1; r,c,v,hi=[],[],[],[]; cost=np.zeros(n); cost[ne+np_:]=-wt
    for k,(d,_,b) in enumerate(rows):
        for j,x in d.items(): r.append(k); c.append(j); v.append(x)
        hi.append(b)
    z=milp(cost,constraints=LinearConstraint(csr_matrix((v,(r,c)),shape=(len(rows),n)),-np.inf,hi),integrality=integ,bounds=Bounds(0,1),options=dict(time_limit=limit)); low=max(0,K+int(np.ceil(z.mip_dual_bound-1e-6))) if z.mip_dual_bound is not None and np.isfinite(z.mip_dual_bound) else 0
    up=K-best[0]; ch=best[1]
    if z.x is not None:
        c2=[int(i) for i in np.flatnonzero(z.x[:ne]>.5)]; u2=K-served(c2) if c2 else K
        if u2<up: up,ch=u2,c2
    assert low<=up,(low,up); return low,up,[el[i] for i in ch]
def judge(name,C,lab,sol,group=None,explode=0,out=print,limit=600,final=False,force={},more=True):
    """lab: 0 nothing, 1 one, 2 pair, 3 no listed pair, 4 answer grows; sol: set of valid pairs for each loop with label 2; group[a]: near copies; explode: loops never labelled because their values explode"""
    group=group or list(range(C)); M=C*(C-1)//2; n=Counter(lab); K=n[2]; rest=n[2]+n[3]+n[4]+explode
    out('%s | companions %d in %d groups, pairs %d | loops %d: nothing extra %d, one companion %d, a pair %d, no listed pair %d, answer grows %d (and %d that explode on short lists)'%(name,C,len(set(group)),M,len(lab)+explode,n[0],n[1],K,n[3],n[4],explode))
    if not K: out('no loop needs a pair: FAIL'); return dict(verdict=False)
    sol=[{tuple(sorted(p)) for p in s} for s in sol]; any_=[frozenset(a for p in s for a in p) for s in sol]; k=np.array([len(s) for s in sol]); luck=k.mean()/M; gs=[{tuple(sorted((group[a],group[b]))) for a,b in s} for s in sol]
    al,au=disjoint(sol,limit); al,au=force.get('A',(al,au)); a=True if al>=20 else False if au<20 else None; c=bool(luck<.01); d=bool(K>=.1*rest and K>=200); q1=force.get('N1') or left(gs,'pairs',limit=limit); q2=force.get('N2') or left(gs,'parts',limit=limit); say=lambda q:'%d'%q[0] if q[0]==q[1] else 'between %d and %d'%q[:2]; ok=lambda q:True if q[0]>=FLOOR else False if q[1]<FLOOR else None; n1,n2=ok(q1),ok(q2)
    out('A  foreign loops, no pair works for two of them: %s | asks 20: %s'%(al if al==au else 'between %d and %d'%(al,au),W[a]))
    out('C  a random pair works for a loop that needs one with chance %.5f | asks below .01: %s'%(luck,W[c]))
    out('D  rescued by a pair %d of %d (rescued + no listed pair + grows + explodes; %.1f%%) | asks 10%% and 200 loops: %s'%(K,rest,100*K/rest,W[d]))
    sh=lambda q:'%.0f%%'%(100*(K-q[1])/K); out('N1 the best 19 pairs kept, rescued loops left without a valid pair: %s | asks %d: %s | the best choice found serves %s'%(say(q1),FLOOR,W[n1],sh(q1))); out('N2 the best 19 companions kept, rescued loops left: %s | asks %d: %s | the best choice found serves %s'%(say(q2),FLOOR,W[n2],sh(q2)))
    open_=[x for x,y in zip(('A','N1','N2'),(a,n1,n2)) if y is None]; first=False if False in (a,c,d) else None if a is None else True; new=False if False in (n1,n2) else None if None in (n1,n2) else True
    v=False if first is False else 'N' if final and open_ else None if first is None else 'N' if new is False else None if new is None else True
    why={False:'OUTCOME 1, FAIL: the loop field is closed for good',None:'NO VERDICT YET: a bound is open; more solver time on the same labels','N':'OUTCOME 2, NO PASS and no learner; the owner decides about the field',True:'OUTCOME 3, PASS: there is room for a test; work stops until the owner has the findings'}[v]
    if v=='N': why+=' ('+'; '.join((['fewer than %d loops are left after the best 19'%FLOOR] if new is False else [])+(['still open after the full solver time: '+', '.join(open_)] if open_ else []))+')'
    out('RULE PAIRS1: '+why+' | not met: '+(', '.join(x for x,y in zip(('A','C','D','N1','N2'),(a,c,d,n1,n2)) if y is False) or 'none')+(' | open: '+', '.join(open_) if open_ else ''))
    if not more: return dict(verdict=v,A=(al,au),C=luck,D=(K,rest),N1=q1,N2=q2)
    lo,hi,cov=hit(any_,min(limit,600)); sl,su=disjoint(any_,min(limit,600)); some=Counter(x for s in any_ for x in s); top=some.most_common(1)[0]; need=[frozenset.intersection(*[frozenset(p) for p in s]) for s in sol]; pc=Counter(p for s in sol for p in s)
    out('beside: anchor number (fewest companions such that every rescued loop has a valid pair with one of them) %s | loops that share no companion at all %s'%(lo if lo==hi else 'between %s and %s'%(lo,hi),sl if sl==su else 'between %d and %d'%(sl,su)))
    out('beside: the most useful companion takes part in a valid pair of %.0f%% of the rescued loops and is needed in every valid pair of %.0f%%; the most useful pair serves %.0f%%; loops with a companion they cannot do without %.0f%%'%(100*top[1]/K,100*sum(top[0] in x for x in need)/K,100*pc.most_common(1)[0][1]/K,100*np.mean([bool(x) for x in need])))
    out('beside: tries until the first valid pair, without putting back, mean over loops %.0f (blind; 1 divided by the mean chance would say %.0f) | valid pairs per loop, smallest %d, middle %d, largest %d | rescued loops for which fewer than 1%% of all pairs are valid %d'%(np.mean((M+1)/(k+1)),1/luck,k.min(),np.median(k),k.max(),(k<.01*M).sum()))
    return dict(verdict=v,A=(al,au),C=luck,D=(K,rest),N1=q1,N2=q2,anchor=(lo,hi,cov),some=some,need=Counter(x for s in need for x in s),foreign=packing(sol))
def read(gen,files):
    """companions, dict of groupings, exploding loops, loops (label, pairs or singles, shape, fell long, repeated value sets, equal to a helper-free loop up to renaming)"""
    C,G,E,L,F={},{},None,{},{}; end=False; head=lambda f:[l for l in open(f) if l.startswith(('family ','loops tried '))]
    for l in open(gen):
        if l[:2]=='G ': _,i,g,h,z,s=l.rstrip('\n').split(' ',5); C[int(i)]=s; G[int(i)]=(int(g),int(h),int(z))
        elif l[:2]=='Q ': _,i,z,s=l.rstrip('\n').split(' ',3); F[int(i)]=(int(z),s)
        elif l.startswith('explode '): E=int(l.split()[1])
        elif l.startswith('finished'): end=True
    assert end and E is not None and C and F,gen+' is not finished'
    for f in files:
        end=False; assert len(head(gen))==2 and head(f)==head(gen),'other settings than in '+gen
        for l in open(f):
            if l[:2]=='C ': _,i,s=l.rstrip('\n').split(' ',2); assert C[int(i)]==s,'other companions than in '+gen
            elif l[:2]=='L ':
                h,sols=l.rstrip('\n').rsplit(' |',1); w=h.split(' ',8); i=int(w[1]); assert i not in L,'loop twice'; x=[tuple(map(int,p.split(','))) for p in sols.split()] if w[2]=='2' else [int(p) for p in sols.split()]
                assert len(x)==int(w[3 if w[2]=='1' else 4])*(w[2] in '12') and (w[2]!='2' or x),'a pair or companion is missing in loop %d'%i; assert F[i][1]==w[8],'other loop than in '+gen; L[i]=(int(w[2]),x,w[8],int(w[6]),int(w[7]),F[i][0])
            elif l.startswith('loops tried'): total=int(l.rsplit(' ',1)[1])
            elif l.startswith('finished'): end=True
        assert end,f+' is not finished'
    assert sorted(L)==list(range(total))==sorted(F),'loops missing'; n=range(len(C))
    return C,dict(rule=[G[i][0] for i in n],g90=[G[i][1] for i in n],apart=[i if G[i][2] else min(j for j in n if G[j][0]==G[i][0] and not G[j][2]) for i in n]),E,[L[i] for i in range(total)]
def selftest():
    s1=lambda a,b:{(min(a,b),max(a,b))}; Q=lambda *x:None; C=167; R=random.Random(1); allp=list(it.combinations(range(100,167),2)); full=[s1(2*i,2*i+1) for i in range(25) for _ in range(20)]
    T=[("Astra's table: one helper in every solution, 20 partners",[s1(0,i) for i in range(1,21) for _ in range(10)],1800,None,'N'),
       ('25 pairs without a common part, 20 loops each',full,1000,None,True),('the same, every pair in 25 near copies',[s1(i,30+i) for i in range(25) for _ in range(20)],1000,[0]*30+[30]*25+list(range(55,C)),'N'),
       ('one pair serves 4,981 of 5,000 loops, 19 odd ones',[s1(0,1)]*4981+[s1(2*i,2*i+1) for i in range(1,20)],2000,None,'N'),('one pair serves 5,000 loops, 25 others 20 each',[s1(100,101)]*5000+full,1000,None,True),
       ('28 pairs out of 8 companions',[s1(i,j) for i in range(8) for j in range(i+1,8) for _ in range(10)],1000,None,'N'),('8 companions serve 280, 13 odd ones',[s1(i,j) for i in range(8) for j in range(i+1,8) for _ in range(10)]+[s1(20+2*i,21+2*i) for i in range(13)],1000,None,'N'),
       ('one hub, 150 partners',[s1(0,i) for i in range(1,151) for _ in range(2)],1000,None,True),('15 pairs, 20 loops each',[s1(2*i,2*i+1) for i in range(15) for _ in range(20)],1000,None,False),('too few loops',[s1(2*i,2*i+1) for i in range(25) for _ in range(5)],1000,None,False),
       ('a random pair works too often',[set(it.combinations(range(6*i,6*i+18),2)) for i in range(24) for _ in range(10)],1000,None,False),('too many unsolved',full,4501,None,False),('too many that explode',full,0,None,False)]
    for name,sol,o,g,want in T:
        r=judge(name,C,[2]*len(sol)+[3]*o,sol,g,explode=4501 if name=='too many that explode' else 0,limit=60); assert r['verdict']==want,(name,r['verdict'],want)
    for force,fin,want in(({'A':(15,25)},False,None),({'A':(15,25)},True,'N'),({'N1':(90,120)},False,None),({'N1':(90,120)},True,'N'),({'N2':(90,120)},True,'N'),({'A':(15,25),'N1':(0,10)},False,None),({'A':(15,25),'N1':(0,10)},True,'N'),({'N1':(90,120),'N2':(0,10)},False,'N'),({'A':(10,15),'N1':(90,120)},False,False),({},True,True)):
        r=judge('open bounds',C,[2]*500+[3]*1000,full,limit=60,out=Q,final=fin,force=force,more=False); assert r['verdict'] is want or r['verdict']==want=='N',(force,fin,r['verdict'],want)
    assert judge('A open, D not met',C,[2]*500+[3]*4501,full,limit=60,out=Q,final=True,force={'A':(15,25)},more=False)['verdict'] is False
    rnd=random.Random(3)                                          # every number against trying all choices
    for _ in range(40):
        s=[frozenset(rnd.sample(range(9),rnd.randint(1,3))) for _ in range(12)]; b=next(k for k in range(1,10) if any(all(set(c)&x for x in s) for c in it.combinations(range(9),k))); assert hit(s)[:2]==(b,b); m=max(k for k in range(1,13) if any(all(not x&y for x,y in it.combinations(c,2)) for c in it.combinations(s,k))); assert disjoint(s)==(m,m)
        q=[{tuple(sorted(rnd.sample(range(8),2))) if rnd.random()<.8 else (z:=rnd.randrange(8),z) for _ in range(rnd.randint(1,4))} for _ in range(30)]; P=sorted({p for x in q for p in x})
        for keep in (2,4):
            t=min(sum(not x&set(c) for x in q) for c in it.combinations(P,keep)) if len(P)>keep else 0; a=left(q,'pairs',keep); assert a[:2]==(t,t),('pairs',a,t)
            t=min(sum(not any(set(p)<=set(c) for p in x) for x in q) for c in it.combinations(range(8),keep)); a=left(q,'parts',keep); assert a[:2]==(t,t),('parts',a,t)
    print('selftest passed: %d invented tables, 40 random ones against trying all choices'%len(T))
if __name__=='__main__':
    if sys.argv[1]=='selftest': selftest(); sys.exit()
    env=__import__('os').environ; lim=float(env.get('LIMIT','600')); fin=env.get('FINAL')=='1'; assert not fin or lim>=7200,'FINAL=1 only with LIMIT=7200 or more'
    C,G,E,L=read(sys.argv[1],sys.argv[2:]); lab=[x[0] for x in L]; sol=[set(x[1]) for x in L if x[0]==2]; r=judge(' '.join(sys.argv[2:]),len(C),lab,sol,G['rule'],E,limit=lim,final=fin); u=[x for x in L if x[0]==2]
    if u:
        q=lambda z:'%d'%z[0] if z[0]==z[1] else 'between %d and %d'%tuple(z[:2]); few=min(lim,600)
        for n,k in(('the nearly constant companions kept apart','apart'),('near copies already at 90%','g90')):
            g=G[k]; gs=[{tuple(sorted((g[a],g[b]))) for a,b in s} for s in sol]; print('beside, no rule: %s (%d groups): N1 %s, N2 %s'%(n,len(set(g)),q(left(gs,'pairs',limit=few)),q(left(gs,'parts',limit=few))))
        print('beside, no rule: without the %d loops that are a helper-free loop up to renaming (%d of them rescued):'%(sum(x[5] for x in L),sum(x[5] for x in u))); judge('without them',len(C),[x[0] for x in L if not x[5]],[set(x[1]) for x in u if not x[5]],G['rule'],E,limit=few,more=False,out=lambda t:print('   ',t.replace('RULE PAIRS1: ','the rule would say: ')))
        print('the 12 most useful companions:'); [print('  %4d rescued loops could use it, %4d cannot do without | %s'%(n,r['need'][a],C[a])) for a,n in r['some'].most_common(12)]
        print('pairs that passed the exact test and fell on long lists: at least',sum(x[3] for x in L),'| fewest repeated value sets among 7,500 long pieces for any rescued loop',min(x[4] for x in u)); print('examples of foreign loops:')
        for p in r['foreign'][:12]: x=next(x for x in u if set(x[1])==set(p)); a,b=x[1][0]; print('  %s   needs   %s   with   %s   (%d valid pairs)'%(x[2],C[a],C[b],len(x[1])))
