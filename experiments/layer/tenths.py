"""LAYER1: cut the web of laws into ten parts so that few laws outside a part are close relatives of laws inside. Uses only the close pairs (named by EITHER sorter) and the number of situations, no state, no text.
Everything outside a part that is a close relative of a law inside is left out of training when that part is tested.   tenths.py"""
import json,random,math,collections,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from layer1 import O
f=json.load(open(O+'families.json')); X=json.load(open(O+'plan.json'))['situations']; n=137; w=collections.Counter(x['law'] for x in X); E={tuple(p) for x in f['pairs'] for p in x}; A=[set() for _ in range(n)]
for a,b in E: A[a].add(b); A[b].add(a)
def cost(t,load,k): out={y for l in t[k] for y in A[l]}-t[k]; return sum(w[y] for y in out)+(max(0,abs(load[k]-78.8)-9)**2)
best=None
for start in range(6):
    r=random.Random(20270160+start); at=[r.randrange(10) for _ in range(n)]; t=[{l for l in range(n) if at[l]==k} for k in range(10)]; load=[sum(w[l] for l in s) for s in t]; c=[cost(t,load,k) for k in range(10)]; T=60.
    for step in range(60000):
        T=60*.0025**(step/60000); l=r.randrange(n); a=at[l]
        if r.random()<.5: b=r.randrange(10); m=[(l,a,b)]
        else:
            y=r.randrange(n); b=at[y]; m=[(l,a,b),(y,b,a)]
        if a==b: continue
        for x,p,q in m: t[p].discard(x); t[q].add(x); load[p]-=w[x]; load[q]+=w[x]
        d=[cost(t,load,a),cost(t,load,b)]; z=sum(d)-c[a]-c[b]
        if z<=0 or r.random()<math.exp(-z/T): c[a],c[b]=d; at[l]=b; at[m[-1][0]]=m[-1][2]
        else:
            for x,p,q in m: t[q].discard(x); t[p].add(x); load[p]+=w[x]; load[q]-=w[x]
    s=sum(c); print('start',start,'relatives outside, summed over the ten parts, in situations %.0f'%s,'loads',load,flush=True)
    if best is None or s<best[0]: best=(s,at[:])
at=best[1]; D=[sorted({y for l in range(n) if at[l]==k for y in A[l]}-{l for l in range(n) if at[l]==k}) for k in range(10)]
for k in range(10): S=[l for l in range(n) if at[l]==k]; print('part',k,'laws',len(S),'situations',sum(w[l] for l in S),'| left out as relatives: laws',len(D[k]),'situations',sum(w[l] for l in D[k]),'| left to learn from: laws',n-len(S)-len(D[k]),'situations',788-sum(w[l] for l in S)-sum(w[l] for l in D[k]))
f.update(tenth=at,left_out=D); json.dump(f,open(O+'families.json','w'))
