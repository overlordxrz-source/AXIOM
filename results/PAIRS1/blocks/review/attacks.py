"""Reviewer: attacks on the conclusions of blocks/READING.md. Own code; reads the pooled table through main_numbers.table().
usage: python3 -B attacks.py PART      (PART = 1 .. 7; each part is short)"""
import random,collections,sys
import main_numbers as M
C,L,G=M.table(); res={i:t for i,t in L.items() if t[0]==2}; ids=sorted(res); n=len(ids)
P={i:M.classes(t,3,6) for i,t in C.items()}; Hc={h:M.classes(h,3,6) for h in{t[1] for t in L.values()}}
same={h:{i for i in C if P[i]==Hc[h]} for h in Hc}; inv={t:i for i,t in C.items()}; LAST=inv['v=0; v<-x']
kindno={c:k for k,c in enumerate(dict.fromkeys(Hc[res[i][1]] for i in ids))}; kind={i:kindno[Hc[res[i][1]]] for i in ids}
GP={i:sorted({tuple(sorted((G[a],G[b]))) for a,b in res[i][3]}) for i in ids}; X=[GP[i] for i in ids]
pc=lambda a,b:'%d of %d = %.1f%%'%(a,b,100*a/b)
mean=lambda z:sum(z)/len(z)
def srv(S,Y): return sum(any(a in S and b in S for a,b in l) for l in Y)
def cover(Y,k,seeds=1):
    """own search: greedy (with small credit for loops brought one step nearer), then single swaps until nothing improves; best of several starts. A lower bound."""
    top=(-1,None); U=sorted({g for l in Y for p in l for g in p}); inc=collections.defaultdict(list)
    for j,l in enumerate(Y):
        for a,b in l:
            inc[a].append((j,b))
            if a!=b: inc[b].append((j,a))
    def gains(S,part):
        ok=[any(a in S and b in S for a,b in l) for l in Y]; g={}
        for c in U:
            if c in S: continue
            open_={j for j,o in inc[c] if not ok[j]}; full={j for j,o in inc[c] if not ok[j] and (o in S or o==c)}; g[c]=len(full)+part*len(open_-full)
        return sum(ok),g
    for sd in range(seeds):
        r=random.Random(sd); S=set()
        while len(S)<min(k,len(U)):
            g=gains(S,.2)[1]; S.add(max(g,key=lambda c:(g[c]*(1+(.2*r.random() if sd else 0)),-c)))
        cur=srv(S,Y); go=True
        while go:
            go=False
            for o in sorted(S):
                b,g=gains(S-{o},0); g.pop(o,None)
                if g and b+max(g.values())>cur: c=max(g,key=lambda c:(g[c],-c)); cur=b+g[c]; S=(S-{o})|{c}; go=True; break
        if cur>top[0]: top=(cur,set(S))
    return top
inpair=lambda h,t:any(same[h]&set(p) for p in t[3]); inall=lambda h,t:bool(same[h]) and all(same[h]&set(p) for p in t[3])
cnt=collections.Counter(g for l in X for g in {g for p in l for g in p}); gs=sorted(cnt); w=[cnt[g] for g in gs]
def author_shuffle(r):
    out=[]
    for l in X:
        s=set()
        while len(s)<len(l):
            a,b=r.choices(gs,w,k=2)
            if a!=b: s.add((min(a,b),max(a,b)))
        out.append(sorted(s))
    return out
def swap_shuffle(r,rounds=20):
    """keeps exactly: in how many loops every block occurs, how many blocks each loop has, and the shape of its pairs (which are hubs). Only WHICH blocks meet is random."""
    sets=[sorted({g for p in l for g in p}) for l in X]; m=[{g:g for g in s} for s in sets]; now=[set(s) for s in sets]; slots=[(j,g) for j,s in enumerate(sets) for g in s]; N=len(slots)
    for _ in range(rounds*N):
        j,g=slots[int(r.random()*N)]; k,h=slots[int(r.random()*N)]; a,b=m[j][g],m[k][h]
        if j==k or a==b or b in now[j] or a in now[k]: continue
        m[j][g]=b; m[k][h]=a; now[j].remove(a); now[j].add(b); now[k].remove(b); now[k].add(a)
    for d in m:
        v=list(d.values()); r.shuffle(v)
        for q,z in zip(sorted(d),v): d[q]=z
    return [sorted({tuple(sorted((d[a],d[b]))) for a,b in l}) for l,d in zip(X,m)]
pop=lambda Y,g:100*sum(any(g in p for p in l) for l in Y)/len(Y)
three=[G[LAST],G[inv['v=none; v<-els(v,x)']],G[inv['v=0; v<-add(v,x)']]]
ans=lambda i:res[i][2]
def halves(key,name,reps,T=GP):
    ks=sorted({str(key(i)) for i in ids}); v=[];c=[]
    for s in range(reps):
        z=ks[:]; random.Random(s).shuffle(z); A=set(z[:len(z)//2]); x=[T[i] for i in ids if str(key(i)) in A]; y=[T[i] for i in ids if str(key(i)) not in A]
        for p,q in((x,y),(y,x)): v.append(100*srv(cover(p,19)[1],q)/len(q)); c.append(100*cover(q,19)[0]/len(q))
    print('   halves by %-44s (%3d kinds): the other half\'s 19 serve %.1f%% (%.0f to %.0f) | own best 19 %.1f%%'%(name,len(ks),mean(v),min(v),max(v),mean(c)),flush=True)
def part1():
    print('1. THE 86% NEEDS A YARDSTICK: how often does somebody ELSE\'S own value stand in a valid pair?'); hs=[res[i][1] for i in ids]
    print('   real: in a valid pair',pc(sum(inpair(res[i][1],res[i]) for i in ids),n),'| in every valid pair',pc(sum(inall(res[i][1],res[i]) for i in ids),n))
    r=random.Random(5); a=[];b=[]
    for _ in range(20): q=hs[:]; r.shuffle(q); a.append(sum(inpair(h,res[i]) for h,i in zip(q,ids))*100/n); b.append(sum(inall(h,res[i]) for h,i in zip(q,ids))*100/n)
    print('   own values dealt out at random among the rescued loops (20 deals): in a valid pair %.1f%% (%.1f to %.1f) | in every valid pair %.1f%%'%(mean(a),min(a),max(a),mean(b)))
def part2():
    print('2. DOES "THE OWN VALUE WAS COUNTED AS EXTRA" EXPLAIN THE CONCENTRATION? same loops, both ways of counting'); own=[i for i in ids if inpair(res[i][1],res[i])]
    free=[sorted({(G[y],G[y]) for p in res[i][3] for x,y in(p,p[::-1]) if x in same[res[i][1]]}) for i in own]
    for t,Y in(('own value must be stored (as counted)',[GP[i] for i in own]),('own value is free',free)): print('   %-38s'%t,' '.join('%d: %.0f%%'%(k,100*cover(Y,k,2)[0]/len(Y)) for k in(1,2,3,5,10,19)),'(of these %d loops)'%len(own))
    print('   WHY IS THE LAST ITEM COMMON? answer formula reads the last item or not')
    for t,f in(('reads it',True),('does not',False)):
        Y=[i for i in ids if ('x' in ans(i).split('<-')[1].replace('max',''))==f]; print('   %-10s last item in a valid pair'%t,pc(sum(any(LAST in p for p in res[i][3]) for i in Y),len(Y)),'| in every valid pair',pc(sum(all(LAST in p for p in res[i][3]) for i in Y),len(Y)))
def part3():
    a=cover(X,19,4); b=cover(X,19,1); print('3. THE SHUFFLE CONTROL. real table, my own search: best 19 serve',pc(a[0],n),'| one start only',pc(b[0],n))
    print('   loops with a pair inside one group (needs ONE block; the author\'s shuffled tables cannot have any):',pc(sum(any(a==b for a,b in l) for l in X),n))
    print('   real popularity (share of loops that can use it): last item %.0f%%, first item %.0f%%, sum %.0f%%'%tuple(pop(X,g) for g in three))
    for t,f in(("the author's way of shuffling",author_shuffle),('popularity and shape kept exactly',swap_shuffle)):
        v=[];q=[]
        for s in range(3): Y=f(random.Random(100+s)); v.append(100*cover(Y,19)[0]/n); q.append([pop(Y,g) for g in three])
        print('   %-34s best 19 serve %.1f%% (%.1f to %.1f) | popularity reached: last %.0f%%, first %.0f%%, sum %.0f%%'%(t,mean(v),min(v),max(v),*map(mean,zip(*q))),flush=True)
def part4():
    print('4. TRANSFER: AGAINST A CHOICE THAT NEVER SAW A LOOP'); order=list(dict.fromkeys(G[i] for i in sorted(C))); words=lambda t:sum(t.count(z) for z in('add','max','min','els','mul','eq'))
    few={g:min(words(C[i]) for i in C if G[i]==g) for g in order}; short=sorted(order,key=lambda g:(few[g],order.index(g))); b=cover(X,19,2)[1]
    print('   groups with a companion of at most one word:',sum(v<=1 for v in few.values()),'of',len(few),'| of these among the best 19:',sum(few[g]<=1 for g in b))
    for k in(5,10,14,19): print('   the %d shortest companions, first in the listing, no loop looked at: serve'%k,pc(srv(set(short[:k]),X),n))
    r=random.Random(3); one=[g for g in order if few[g]<=1]; two=[g for g in order if few[g]>1]; print('   for comparison, all one-word groups + random others up to 19 (20 draws): %.1f%%'%mean([100*srv(set((one+r.sample(two,max(0,19-len(one))))[:19]),X)/n for _ in range(20)]))
def part5():
    print('5. TRANSFER: HARDER CUTS'); halves(lambda i:kind[i],"kind of own value (the author's cut)",5); halves(ans,'answer formula',5); v=[];c=[]; K0=sorted(set(kind.values())); A0=sorted(set(map(ans,ids)))
    for s in range(5):
        r=random.Random(s); kk=K0[:]; aa=A0[:]; r.shuffle(kk); r.shuffle(aa); K=set(kk[:len(kk)//2]); A=set(aa[:len(aa)//2]); x=[GP[i] for i in ids if kind[i] in K and ans(i) in A]; y=[GP[i] for i in ids if kind[i] not in K and ans(i) not in A]
        for p,q in((x,y),(y,x)): v.append(100*srv(cover(p,19)[1],q)/len(q)); c.append(100*cover(q,19)[0]/len(q))
    print('   neither own value nor answer formula shared: %.1f%% (%.0f to %.0f) | own best 19 %.1f%%'%(mean(v),min(v),max(v),mean(c)),flush=True)
    sh=swap_shuffle(random.Random(7)); halves(lambda i:kind[i],'kind of own value, on a SHUFFLED table',3,dict(zip(ids,sh)))
def part6():
    print('6. LOOPS WITH / WITHOUT A WORD: the upper mark and a random split of the same sizes were missing')
    for wd in('els','mul','eq','max','min','add'):
        has=lambda i:wd in res[i][1]+ans(i); x=[GP[i] for i in ids if not has(i)]; y=[GP[i] for i in ids if has(i)]; rr=[]
        for s in range(3): z=ids[:]; random.Random(s).shuffle(z); q=[GP[i] for i in z[len(x):]]; rr.append(100*srv(cover([GP[i] for i in z[:len(x)]],19)[1],q)/len(q))
        print('   %-4s chosen without it, serve those with it: %.0f%% | their own best 19: %.0f%% | random split of equal size: %.0f%%'%(wd,100*srv(cover(x,19)[1],y)/len(y),100*cover(y,19)[0]/len(y),mean(rr)),flush=True)
def part7():
    b=cover(X,19,2)[1]; by=collections.defaultdict(list)
    for i in ids: by[ans(i)].append(GP[i])
    print('7. MIX: answer formulas %d, the largest holds %.1f%% of the loops | the 19, every answer formula counted once: %.1f%%'%(len(by),100*max(map(len,by.values()))/n,100*mean([srv(b,z)/len(z) for z in by.values()])))
    print('   rescued as part of (rescued + no listed pair):',pc(n,n+sum(t[0]==3 for t in L.values())))
if __name__=='__main__': globals()['part'+sys.argv[1]]()
