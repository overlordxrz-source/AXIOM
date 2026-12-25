"""Where do the 19 building blocks of PAIRS1 come from? Exploratory, reads the pooled table only: no loop gets a label here.
usage: python3 blocks19.py [selftest]"""
import re,random,itertools,collections,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../results/PAIRS1/')
ST={'0':0,'1':1,'none':None}
def ap(o,a,b):
    if o in('add','mul'): return None if a is None or b is None else a+b if o=='add' else a*b
    if o=='eq': return int(a==b)
    if a is None: return b
    if o=='els' or b is None: return a
    return max(a,b) if o=='max' else min(a,b)
def tree(s):
    m=re.match(r'(add|max|min|els|mul|eq)\((.*)\)$',s)
    if not m: return s
    d=0
    for i,c in enumerate(m[2]):
        d+=(c=='(')-(c==')')
        if c==',' and d==0: return (m[1],tree(m[2][:i]),tree(m[2][i+1:]))
def ev(t,L): return ap(t[0],ev(t[1],L),ev(t[2],L)) if isinstance(t,tuple) else L[t]
LISTS=[w for n in(3,4,5,6) for w in itertools.product((-1,0,1,2),repeat=n)]
def part(name):   # which lists of 3 to 6 items a single running value tells apart
    a,b=name.split('; '); var=a[0]; s0=ST[a[2:]]; t=tree(b[3:]); memo={():s0}; r={}
    def val(w):
        if w not in memo: memo[w]=ev(t,{var:val(w[:-1]),'x':w[-1],'0':0,'1':1,'none':None})
        return memo[w]
    return tuple(r.setdefault(val(w),len(r)) for w in LISTS)
def coarser(p,q): # p is decided by q
    d={}
    return all(d.setdefault(b,a)==a for a,b in zip(p,q))
def best(loops,k,rounds=4): # k groups that serve most loops: greedy, then swaps; a lower bound of the best
    def served(S): return sum(any(a in S and b in S for a,b in l) for l in loops)
    G=sorted({g for l in loops for e in l for g in e}); top=(0,[]); rnd=random.Random(0)
    for r in range(rounds):
        S=set()
        while len(S)<min(k,len(G)):
            c=collections.Counter()
            for l in loops:
                if any(a in S and b in S for a,b in l): continue
                one={a if b in S or a==b else b for a,b in l if a in S or b in S or a==b}
                w=collections.Counter(g for e in l for g in set(e) if g not in S)
                for g in one-S: c[g]+=1
                for g in w: c[g]+=.3*w[g]/len(l)
            if not c: break
            S.add(max(c,key=lambda g:(c[g]*(1+.15*r*rnd.random()),-g)))
        cur=served(S); go=True
        while go:
            go=False
            for o in sorted(S):
                T=S-{o}; rest=[l for l in loops if not any(a in T and b in T for a,b in l)]; base=len(loops)-len(rest); c=collections.Counter()
                for l in rest:
                    for g in {b if a in T else a for a,b in l if a in T or b in T or a==b}: c[g]+=1
                if c and base+max(c.values())>cur: g=max(c,key=lambda g:(c[g],-g)); S=T|{g}; cur=served(S); go=True; break
        if cur>top[0]: top=(cur,sorted(S))
    return top
def main():
    grp={int(l.split()[1]):int(l.split()[2]) for l in open(R+'wide_gen.txt') if l.startswith('G ')}
    C={}; T={}
    for z in(0,1):
        for l in open(R+'recount_%d.pooled.txt'%z):
            if l[:2]=='C ': _,i,n=l.rstrip('\n').split(' ',2); C[int(i)]=n
            if l[:2]=='L ':
                h,rest=l.rstrip('\n').split(' h=',1); a,b,c=('h='+rest).split(' | ') if not rest.endswith(' |') else ('h='+rest+' ').split(' | '); f=h.split(); T[int(f[1])]=(int(f[2]),a,b,c.split())
    print('table: loops',len(T),'labels',dict(sorted(collections.Counter(t[0] for t in T.values()).items())),'companions',len(C),'groups',len(set(grp.values())))
    P={i:part(n) for i,n in C.items()}; H={h:part(h) for h in {t[1] for t in T.values()}}
    same={h:[i for i in C if P[i]==H[h]] for h in H}
    print('kinds of own helper: texts',len(H),'different as information',len(set(H.values())),'| texts whose information is in the list of 147:',sum(bool(same[h]) for h in H))
    res={i:([tuple(map(int,e.split(','))) for e in t[3]],t[1],t[2]) for i,t in T.items() if t[0]==2}; n=len(res); assert n==1708
    last=next(i for i in C if C[i]=='v=0; v<-x'); first=next(i for i in C if C[i]=='v=none; v<-els(v,x)')
    pr=lambda s,a,b=n: print('   %-86s %5d of %5d = %.1f%%'%(s,a,b,100*a/max(b,1)),flush=True)
    print("\n1. IS THE NEEDED VALUE THE LOOP'S OWN HELPER?")
    pr('own helper is one of the 147 (same information)',sum(bool(same[h]) for e,h,v in res.values()))
    pr('own helper stands in a valid pair',sum(any(set(same[h])&set(p) for p in e) for e,h,v in res.values())); pr('own helper stands in every valid pair',sum(all(set(same[h])&set(p) for p in e) for e,h,v in res.values()))
    isl=lambda i:H[res[i][1]]==P[last]; A=[i for i in res if isl(i)]; B=[i for i in res if not isl(i)]; use=lambda i,c:any(c in p for p in res[i][0])
    pr('own helper IS the last item',len(A)); pr('   of these: last item in a valid pair',sum(use(i,last) for i in A),len(A)); pr('own helper is something else: last item in a valid pair',sum(use(i,last) for i in B),len(B))
    pr('in the whole listing (all labels): own helper is the last item',sum(H[t[1]]==P[last] for t in T.values()),len(T))
    print('   commonest own helpers among rescued loops:',', '.join('%s %d'%z for z in collections.Counter(res[i][1] for i in res).most_common(8)))
    print('\n2. BORDERS OR WHOLE?  a companion decided by the last item, by the first item, or by neither')
    kind={c:'last' if coarser(P[c],P[last]) else 'first' if coarser(P[c],P[first]) else 'whole' for c in C}; print('   the 147:',dict(collections.Counter(kind.values())))
    k2={i:{tuple(sorted((kind[a],kind[b]))) for a,b in res[i][0]} for i in res}
    for x,c in collections.Counter(x for s in k2.values() for x in s).most_common(): pr('served by a pair of kind '+' + '.join(x),c)
    print('\n3. HOW MUCH DO FEW GROUPS SERVE?  (groups of near copies at 99%; greedy with swaps, so a lower bound)')
    E={i:sorted({tuple(sorted((grp[a],grp[b]))) for a,b in res[i][0]}) for i in res}; L=list(E.values()); nm=lambda g:C[min(c for c in C if grp[c]==g)]
    curve=lambda X,ks=(2,3,5,10,19):' '.join('%d: %.0f%%'%(k,100*best(X,k,2)[0]/len(X)) for k in ks)
    s19=best(L,19); print('   all rescued loops:',curve(L),'| left by the 19:',n-s19[0]); print('   the 19:',' | '.join(map(nm,s19[1])),flush=True)
    print('\n4. SHUFFLED TABLES (number of pairs per loop kept)'); rnd=random.Random(19); cnt=collections.Counter(g for l in L for g in {g for e in l for g in e}); gs=sorted(cnt); w=[cnt[g] for g in gs]; allg=sorted(set(grp.values()))
    def shuffled(pop):
        out=[]
        for l in L:
            s=set()
            while len(s)<len(l):
                a,b=rnd.choices(gs,w,k=2) if pop else rnd.choices(allg,k=2)
                if a!=b: s.add((min(a,b),max(a,b)))
            out.append(sorted(s))
        return out
    for t,pop in(('same popularity of values',1),('every value alike',0)):
        v=[100*best(shuffled(pop),19,1)[0]/n for _ in range(5)]; print('   %-28s best 19 serve %.1f%% (%.1f to %.1f, 5 tables)'%(t,sum(v)/5,min(v),max(v)),flush=True)
    print('\n5. DO BLOCKS CHOSEN ON SOME LOOPS SERVE OTHERS?'); sv=lambda S,X:100*sum(any(p in S and q in S for p,q in l) for l in X)/len(X); m=lambda z:sum(z)/len(z)
    K0=sorted(set(H[res[i][1]] for i in res)); v=[];w2=[];u=[]
    for s in range(20):
        r=random.Random(s); K=K0[:]; r.shuffle(K); half=set(K[:len(K)//2]); a=[E[i] for i in E if H[res[i][1]] in half]; b=[E[i] for i in E if H[res[i][1]] not in half]
        for x,y in((a,b),(b,a)): v.append(sv(set(best(x,19,1)[1]),y)); w2.append(100*best(y,19,1)[0]/len(y)); u.append(sv(set(r.sample(allg,19)),y))
    print('   halves by kind of own helper (%d kinds): the 19 of the other half serve %.1f%% (%.0f to %.0f) | the 19 of the same loops %.1f%% | 19 at random %.1f%%'%(len(K0),m(v),min(v),max(v),m(w2),m(u)),flush=True)
    by=collections.defaultdict(list); S=set(s19[1])
    for i in E: by[H[res[i][1]]].append(E[i])
    print('   the 19, every kind of own helper counted once: %.1f%% served; the most frequent kind holds %.1f%% of the rescued loops'%(m([sv(S,z) for z in by.values()]),100*max(map(len,by.values()))/n))
    for wd in('els','mul','eq','min','max','add'):
        x=[E[i] for i in E if wd not in res[i][1]+res[i][2]]; y=[E[i] for i in E if wd in res[i][1]+res[i][2]]
        print('   loops without the word %-4s %5d: %s | their 19 serve the %d loops WITH it: %.1f%%'%(wd,len(x),curve(x,(5,10,19)),len(y),sv(set(best(x,19,2)[1]),y)),flush=True)
    print('\n6. THE OWN HELPER FOR FREE: what is still needed beside it?'); free=[]
    for i,(e,h,v_) in res.items():
        s={grp[d] for p in e for c,d in(p,p[::-1]) if c in same[h]}
        if s: free.append([(g,g) for g in sorted(s)])
    pr('rescued loops that need ONE value beside the own helper',len(free)); print('   best k values beside it:',curve(free,(1,2,3,5,10,19))); print('   commonest:',', '.join('%s %d'%(nm(g),k) for g,k in collections.Counter(g for l in free for g,_ in l).most_common(10)))
def selftest():
    assert part('v=0; v<-x')==part('v=1; v<-x')!=part('v=none; v<-els(v,x)'); assert part('h=0; h<-add(h,x)')==part('v=1; v<-add(x,v)')
    assert coarser(part('v=0; v<-eq(x,1)'),part('v=0; v<-x')) and not coarser(part('v=0; v<-x'),part('v=0; v<-eq(x,1)'))
    r=random.Random(1); off=0
    for t in range(30):
        g=range(9); L=[[tuple(sorted(r.sample(g,2))) for _ in range(r.randint(1,3))] for _ in range(25)]
        o=max(sum(any(a in S and b in S for a,b in l) for l in L) for S in map(set,itertools.combinations(g,4))); b=best(L,4)[0]; assert b<=o; off+=o-b
    print('selftest passed: information of single values; 30 small covers, together %d loops short of the exhaustive best'%off)
if __name__=='__main__': selftest() if sys.argv[1:]==['selftest'] else main()
