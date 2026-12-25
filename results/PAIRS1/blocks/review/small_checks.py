"""Reviewer: small figures of blocks/READING.md. usage: python3 -B small_checks.py"""
import attacks as A,collections
k=collections.Counter(A.kind.values()); print('kinds of own value',len(k),'| largest holds',A.pc(max(k.values()),A.n))
notlast=[i for i in A.ids if A.Hc[A.res[i][1]]!=A.P[A.LAST]]
own=lambda i:A.same[A.res[i][1]]
print('pair {own value, last item} exactly, own value not the last item:',A.pc(sum(any((a in own(i) and b==A.LAST)or(b in own(i) and a==A.LAST) for a,b in A.res[i][3]) for i in notlast),len(notlast)),'| of all rescued: %.1f%%'%(100*sum(any((a in own(i) and b==A.LAST)or(b in own(i) and a==A.LAST) for a,b in A.res[i][3]) for i in notlast)/A.n))
order=list(dict.fromkeys(A.G[i] for i in sorted(A.C))); words=lambda t:sum(t.count(z) for z in('add','max','min','els','mul','eq')); few={g:min(words(A.C[i]) for i in A.C if A.G[i]==g) for g in order}; short=sorted(order,key=lambda g:(few[g],order.index(g)))[:19]
first=lambda g:A.C[min(i for i in A.C if A.G[i]==g)]
print('the 19 shortest:',' | '.join(first(g) for g in short)); best=A.cover(A.X,19,4)[1]; print('best 19 found:',' | '.join(first(g) for g in sorted(best))); print('in both:',len(best&set(short)))
need={'sum':'v=0; v<-add(v,x)','smallest':'v=none; v<-min(v,x)','length':'v=0; v<-add(v,1)','number of zeros':'v=0; v<-add(eq(x,0),v)','first item':'v=none; v<-els(v,x)'}
for t,x in need.items(): g=A.G[A.inv[x]]; print('   textbook value %-16s in my best 19: %s | in the 19 shortest: %s'%(t,g in best,g in set(short)))
