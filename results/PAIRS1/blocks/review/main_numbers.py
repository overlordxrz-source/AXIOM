"""Reviewer: own recount of the two main numbers of blocks/READING.md. Reads only recount_*.pooled.txt and the G lines of wide_gen.txt. Nothing imported from the author.
usage: python3 -B main_numbers.py            (exploratory table only, no loop is labelled)"""
import itertools,re,sys,os,pickle,collections
R='/Users/overlord/Projects/AXIOM/results/PAIRS1/'
N=None
def add(a,b): return N if a is N or b is N else a+b
def mul(a,b): return N if a is N or b is N else a*b
def eq(a,b): return 1 if a==b else 0
def els(a,b): return b if a is N else a
def mx(a,b): return b if a is N else a if b is N else (a if a>b else b)
def mn(a,b): return b if a is N else a if b is N else (a if a<b else b)
ENV=dict(add=add,mul=mul,eq=eq,els=els,mx=mx,mn=mn,N=None)
def parse(text):                                  # 'h=none; h<-max(h,x)' -> start value, step(old,x)
    s,u=text.split('; '); var,start=s.split('='); body=u.split('<-')[1].replace('max','mx').replace('min','mn').replace('none','N')
    return {'0':0,'1':1,'none':N}[start],eval('lambda %s,x:%s'%(var,body),ENV)
def classes(text,lo,hi):                          # number the lists by the value reached; prefix by prefix
    s,f=parse(text); level=[s]; out=[]; name={}
    for n in range(1,hi+1):
        level=[f(v,x) for v in level for x in(-1,0,1,2)]
        if n>=lo: out+=[name.setdefault(v,len(name)) for v in level]
    return bytes(out) if len(name)<256 else tuple(out)
def table():
    C={};L={}
    for z in(0,1):
        for l in open(R+'recount_%d.pooled.txt'%z):
            if l.startswith('C '): _,i,t=l.rstrip('\n').split(' ',2); C[int(i)]=t
            m=re.match(r'L (\d+) (\d) .*? (h=.*?) \| (v=.*?) \|(.*)$',l)
            if m: L[int(m[1])]=(int(m[2]),m[3],m[4],[tuple(map(int,p.split(','))) for p in m[5].split()] if m[2]=='2' else m[5].split())
    G={int(l.split()[1]):int(l.split()[2]) for l in open(R+'wide_gen.txt') if l.startswith('G ')}
    return C,L,G
if __name__=='__main__':
    C,L,G=table(); print('loops',len(L),'labels',dict(sorted(collections.Counter(t[0] for t in L.values()).items())),'companions',len(C),'groups',len(set(G.values())))
    res={i:t for i,t in L.items() if t[0]==2}; n=len(res); pc=lambda a,b=n:'%d of %d = %.1f%%'%(a,b,100*a/b)
    assert [f for f in(parse('h=none; h<-min(h,x)'),)][0][1](None,2)==2 and classes('v=0; v<-x',3,3)==classes('v=1; v<-x',3,3)!=classes('v=none; v<-els(v,x)',3,3)
    for lo,hi in((3,6),(3,8)):
        P={i:classes(t,lo,hi) for i,t in C.items()}; H={h:classes(h,lo,hi) for h in{t[1] for t in L.values()}}
        same={h:{i for i in C if P[i]==H[h]} for h in H}
        a=sum(bool(same[t[1]]) for t in res.values()); b=sum(any(same[t[1]]&set(p) for p in t[3]) for t in res.values()); c=sum(all(same[t[1]]&set(p) for p in t[3]) for t in res.values())
        print('lists of %d to %d items: companions equal among themselves %d | own value listed %s | in a valid pair %s | in every valid pair %s'%(lo,hi,len(C)-len(set(P.values())),pc(a),pc(b),pc(c)))
        for lab in(0,1,2,3,4):
            X=[t for t in L.values() if t[0]==lab]; print('   label %d: own value is among the 147 companions: %s'%(lab,pc(sum(bool(same[t[1]]) for t in X),len(X))))
        if hi==6: S6={h:frozenset(s) for h,s in same.items()}
        else: print('   helper texts whose match changes between 3-6 and 3-8:',sum(S6[h]!=same[h] for h in H))
    # the 19 blocks as printed by the author (blocks19.txt): how many rescued loops do they serve?
    names=open(R+'blocks/blocks19.txt').read().split('   the 19: ')[1].split('\n')[0].split(' | '); T={G[i] for i in C if C[i] in names}; assert len(T)==19==len(names)
    srv=lambda t,S:any(G[a] in S and G[b] in S for a,b in t[3])
    k=sum(srv(t,T) for t in res.values()); print('the author\'s 19 groups serve',pc(k),'| left',n-k)
    X={i for i in C if C[i] in names}; print('the 19 single companions alone, without near copies:',pc(sum(any(a in X and b in X for a,b in t[3]) for t in res.values())))
    pickle.dump((C,L,G,S6),open(sys.argv[1],'wb')) if len(sys.argv)>1 else None
