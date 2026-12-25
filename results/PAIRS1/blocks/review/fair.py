"""Reviewer: two fair versions. usage: python3 -B fair.py
A. own value stored / free: each way of counting against its OWN chance level (same number of options per loop, blocks drawn evenly from the 90 groups).
B. the choice that never saw a loop, scored on the same held-out quarters as the transferred 19."""
import attacks as A,random
own=[i for i in A.ids if A.inpair(A.res[i][1],A.res[i])]; allg=sorted(set(A.G.values())); m=A.mean
stored=[A.GP[i] for i in own]; free=[sorted({(A.G[y],A.G[y]) for p in A.res[i][3] for x,y in(p,p[::-1]) if x in A.same[A.res[i][1]]}) for i in own]
def even(Y,single,r):
    out=[]
    for l in Y:
        s=set()
        while len(s)<len(l):
            a,b=r.sample(allg,2); s.add((a,a) if single else (min(a,b),max(a,b)))
        out.append(sorted(s))
    return out
print('A. best k blocks serve, real / chance level (3 tables) / difference; options per loop: stored %.1f, free %.1f'%(m([len(l) for l in stored]),m([len(l) for l in free])))
for t,Y,one in(('own value stored',stored,False),('own value free',free,True)):
    for k in(3,5,10,19):
        real=100*A.cover(Y,k,2)[0]/len(Y); ch=m([100*A.cover(even(Y,one,random.Random(s)),k)[0]/len(Y) for s in range(3)]); print('   %-17s k=%2d  %.0f%% / %.0f%% / +%.0f'%(t,k,real,ch,real-ch),flush=True)
order=list(dict.fromkeys(A.G[i] for i in sorted(A.C))); words=lambda t:sum(t.count(z) for z in('add','max','min','els','mul','eq')); few={g:min(words(A.C[i]) for i in A.C if A.G[i]==g) for g in order}
short=sorted(order,key=lambda g:(few[g],order.index(g))); one=[g for g in order if few[g]<=1]; two=[g for g in order if few[g]>1]
K0=sorted(set(A.kind.values())); A0=sorted(set(map(A.ans,A.ids))); T=[];B=[];V=[]
for s in range(5):
    r=random.Random(s); kk=K0[:]; aa=A0[:]; r.shuffle(kk); r.shuffle(aa); K=set(kk[:len(kk)//2]); F=set(aa[:len(aa)//2])
    x=[A.GP[i] for i in A.ids if A.kind[i] in K and A.ans(i) in F]; y=[A.GP[i] for i in A.ids if A.kind[i] not in K and A.ans(i) not in F]
    for p,q in((x,y),(y,x)): T.append(100*A.srv(A.cover(p,19)[1],q)/len(q)); B.append(100*A.srv(set(short[:19]),q)/len(q)); V.append(m([100*A.srv(set(one+r.sample(two,4)),q)/len(q) for _ in range(10)]))
print('B. held-out quarters (neither own value nor answer formula shared): transferred 19 %.1f%% | 19 shortest in listing order %.1f%% | 15 one-word groups + 4 random %.1f%%'%(m(T),m(B),m(V)))
d=[t-b for t,b in zip(T,B)]; e=[t-v for t,v in zip(T,V)]; print('   lead of the transferred 19: over the listing order %.1f points (%.0f to %.0f, ahead in %d of 10) | over the random four %.1f (%.0f to %.0f)'%(m(d),min(d),max(d),sum(z>0 for z in d),m(e),min(e),max(e)))
