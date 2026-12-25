import random,itertools as it,own_check as o
T=o.pooled(); C=o.companions(); resc=sorted(i for i,t in T.items() if t[0]==2); pick=sorted(random.Random(1).sample(resc,10))
# hand controls: known answers on short lists
assert o.prog('v=0; v<-add(v,x)')([1,2,-1])==2 and o.prog('v=none; v<-els(v,x)')([2,0,1])==2 and o.prog('h=0; h<-x | v=0; v<-h')([1,2,0])==2 and o.prog('h=none; h<-eq(x,1) | v=1; v<-mul(min(x,h),v)')([2,1,-1])==0-0
R=random.Random(1); U=o.lists(R,16000); E=[[R.choice((-1,0,1,2)) for _ in range(R.randint(3,6))] for _ in range(6)]+[[0,0,0],[1,1,1],[2,2,2],[-1,1,0]]
S=[list(w) for n in (3,4) for w in it.product((-1,0,1,2),repeat=n)]+[list(w) for w in it.product((-1,0,1,2),repeat=5)][::3]; ES=[[-1,0,1],[2,2,2],[0,0,0],[1,1,1],[1,2,-1],[0,2,1],[-1,-1,-1],[2,-1,0]]
P={a:o.prog(s) for a,s in C.items()}
for i in pick:
    p=o.prog(T[i][2]); pairs=[tuple(map(int,q.split(','))) for q in T[i][1]]; a,b=R.choice(pairs); met,w=o.test([p,P[a],P[b]],U,E); m0,w0=o.test([p],S,ES)
    single=[]; how=0
    for c in C:
        m,x=o.test([p,P[c]],S,ES)
        if x is None: m,x=o.test([p,P[c]],U,E); how+=1
        if x is None: single.append(c)
    # every other listed pair, on fewer lists
    fell=[q for q in pairs if o.test([p,P[q[0]],P[q[1]]],U[:4000],E[:4])[1]] if len(pairs)<=60 else 'not all tried'
    print(i,T[i][2],'\n   pair',a,b,'|',C[a],'|',C[b],'| compared',met,'| contradiction',w,'\n   nothing needed refuted',w0 is not None,'| single companions not refuted',single,'(of 147,',how,'needed long lists) | listed pairs',len(pairs),'fell',fell,flush=True)
