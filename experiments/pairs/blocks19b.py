"""Second look, exploratory: are the common blocks just what a formula of this language can read (own helper, last item)?  Reads the pooled table only."""
import blocks19 as b,collections
grp={int(l.split()[1]):int(l.split()[2]) for l in open(b.R+'wide_gen.txt') if l.startswith('G ')}; C={}; T={}
for z in(0,1):
    for l in open(b.R+'recount_%d.pooled.txt'%z):
        if l[:2]=='C ': _,i,n=l.rstrip('\n').split(' ',2); C[int(i)]=n
        if l[:2]=='L ' and l.split()[2]=='2': h,r=l.rstrip('\n').split(' h=',1); x,v,p=('h='+r).split(' | '); T[int(h.split()[1])]=(x,v.split('<-')[1],[tuple(map(int,e.split(','))) for e in p.split()])
P={i:b.part(n) for i,n in C.items()}; H={h:b.part(h) for h in{t[0] for t in T.values()}}; last=next(i for i in C if C[i]=='v=0; v<-x'); n=len(T); assert n==1708
joint=lambda p,q:tuple(zip(p,q)); fromlast={i for i in C if b.coarser(P[i],P[last])}
fromown={h:{i for i in C if b.coarser(P[i],H[h])} for h in H}; both={h:{i for i in C if b.coarser(P[i],joint(H[h],P[last]))} for h in H}; same={h:{i for i in C if P[i]==H[h]} for h in H}
pr=lambda s,a,m=n:print('%-92s %5d of %5d = %.1f%%'%(s,a,m,100*a/m))
pr('served by {own helper, last item} exactly',sum(any((x in same[h] and y==last)or(y in same[h] and x==last) for x,y in p) for h,v,p in T.values() if H[h]!=P[last]),sum(H[t[0]]!=P[last] for t in T.values()))
pr('served by {something the own helper decides, something the last item decides}',sum(any((x in fromown[h] and y in fromlast)or(y in fromown[h] and x in fromlast) for x,y in p) for h,v,p in T.values()))
pr('served by two values that own helper and last item together decide',sum(any(x in both[h] and y in both[h] for x,y in p) for h,v,p in T.values()))
rnd=sum(sum((x in both[h] and y in both[h]) for x in range(147) for y in range(x+1,147))/10731 for h,v,p in T.values())/n; print('   share of ALL pairs that are of this last kind, mean over the loops: %.2f%%'%(100*rnd))
nov=[t for t in T.values() if 'v' not in t[1].replace('v<-','')]; pr('answer formula does not read its own earlier value',len(nov))
pr('answer formula reads the last item',sum('x' in t[1].replace('max','') for t in T.values())); pr('answer formula reads the own helper',sum('h' in t[1] for t in T.values()))
rest=[t for t in T.values() if not any(x in both[t[0]] and y in both[t[0]] for x,y in t[2])]; c=collections.Counter(C[x] for h,v,p in rest for x in {z for e in p for z in e}); print('what the other %d loops use most:'%len(rest),', '.join('%s %d'%z for z in c.most_common(8)))
print('examples of the others:'); [print('   ',h,'| v<-',v,'|',' ; '.join(C[x]+' + '+C[y] for x,y in p[:2])) for h,v,p in rest[::max(1,len(rest)//8)][:8]]
print('\ntextbook loops: groups (99%) of the single values they needed in ARRANGE1, where the list rule allows them')
S19={0,1,2}; txt=open(b.R+'blocks/blocks19.txt').read().split('   the 19: ')[1].split('\n')[0].split(' | '); s19={grp[i] for i in C if C[i] in txt}
for t,x in(('mts: sum','v=0; v<-add(v,x)'),('is-sorted: smallest','v=none; v<-min(v,x)'),('atoi: length','v=0; v<-add(v,1)'),('0*1*: number of zeros','v=0; v<-add(eq(x,0),v)'),('count-1s: first item','v=none; v<-els(v,x)'),('0after1: smallest','v=none; v<-min(v,x)')):
    i=[k for k in C if P[k]==b.part(x)]; print('   %-26s'%t,'in the list' if i else 'NOT in the list','| in one of the 19 groups' if i and grp[i[0]] in s19 else '| not in the 19')
print('   balanced: smallest running sum   not in the list: it grows with the list and is no plain sum, so the rule for companions leaves it out')
