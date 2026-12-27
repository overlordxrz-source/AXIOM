"""How dear is each form of the statement for a searcher? Same reading of the texts as truth.py. Look-ups counted per button until exactly one n (or the right pair) is left.
 left-alone: one entry that changes gives n = -da/db at once; a second entry confirms. Counted: entries until the same n came twice.
 lab run:    press ONE button again and again from a random place; after how many presses is only one n of 1..18 left by "previous+next against present on a line through zero"?
 by-itself:  "next mixture depends only on the present one": draw entries at random; after how many are only k and m left (no two entries with the same present and different next mixture)?
Negative control: the button replaced by a random permutation of the 361 places: how many n survive each test on all entries / 24 presses?
Also: the lab test without modulo 19 (ordinary whole numbers, n from -9 to 9 without 0)."""
import json,random,statistics as st,sys
sys.path.insert(0,'results/FAR1_review/b')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import truth as T
p=19; r=random.Random(7); N=range(1,19); mix=T.mix
A=[];B=[];C=[];cap=0; neg=[0,0,0,0]; plain=0
for x in T.K:
    G,s0=T.read(x['id'])
    for c in 'ABCD':
        g=G[c]; keptn=x['m'] if x['part'][c]=='x' else x['k']; S=list(g)
        for _ in range(20):
            seen=[];cnt=0
            while True:
                s=r.choice(S);cnt+=1;da,db=(g[s][0]-s[0])%p,(g[s][1]-s[1])%p
                if db: 
                    seen.append(-da*pow(db,-1,p)%p)
                    if seen.count(seen[-1])==2: assert seen[-1]==keptn; A.append(cnt); break
            s=r.choice(S);run=[s];ok=set(N)
            while True:
                s=g[s];run.append(s)
                if len(run)>=4: ok={n for n in N if T.line([((mix(run[i-1],n)+mix(run[i+1],n))%p,mix(run[i],n)) for i in range(1,len(run)-1)])}
                if len(run)>=4 and ok=={keptn}: B.append(len(run)-1);break
                if len(run)>30: cap+=1;break
            r.shuffle(S);f={n:{} for n in N};ok=set(N)
            for q,s in enumerate(S,1):
                for n in list(ok):
                    if f[n].setdefault(mix(s,n),mix(g[s],n))!=mix(g[s],n): ok.discard(n)
                if ok=={x['k'],x['m']}: C.append(q);break
        P=S[:];r.shuffle(P);h=dict(zip(sorted(S),P))
        neg[0]+=sum(all(mix(h[s],n)==mix(s,n) for s in h) for n in N)
        for n in N:
            f={};neg[1]+=all(f.setdefault(mix(s,n),mix(h[s],n))==mix(h[s],n) for s in h)
        s=s0;run=[s]
        for _ in range(24): s=h[s];run.append(s)
        neg[2]+=sum(bool(T.line([((mix(run[i-1],n)+mix(run[i+1],n))%p,mix(run[i],n)) for i in range(1,24)])) for n in N); neg[3]+=len(set(run))<6
        s=s0;run=[s]
        for _ in range(24): s=g[s];run.append(s)
        for n in list(range(-9,0))+list(range(1,10)):
            v=[a+n*b for a,b in run]; t=[(v[i-1]+v[i+1],v[i]) for i in range(1,24)]
            plain+= all(t[0][0]*y==t[0][1]*z for z,y in t) and len(set(run))>1
q=lambda z:f'median {st.median(z)}, mean {st.mean(z):.1f}, nine in ten below {sorted(z)[int(.9*len(z))]}, n={len(z)}'
print('left-alone, look-ups until the same n came twice:',q(A)); print('lab test on one run of one button, presses until only the kept n is left:',q(B),f'; not within 30 presses {cap}')
print('by-itself, random entries until only k and m are left:',q(C)); print('negative control, 48 random permutations x 18 n: kept',neg[0],' by-itself',neg[1],' lab run',neg[2],'(short cycles under 6 places:',neg[3],')')
print('lab test on 24 presses in ordinary numbers, without modulo: n that pass, over 48 buttons x 18:',plain)
