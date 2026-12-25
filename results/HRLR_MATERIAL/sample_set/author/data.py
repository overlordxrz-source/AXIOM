# fixed instances (number > 0: saving if split, < 0: loss if split) with shuffled letters
import random, json
from gen import best, free, local, key, TOP, fe
P={(0,1):8,(0,4):13,(1,2):9,(1,5):-6,(2,3):14,(3,7):10,(4,5):-11,(4,8):7,(5,6):7,(5,9):9,(6,7):8,(6,10):-12,(7,11):-7,(8,9):3,(9,10):-5,(10,11):-4}
FAR={(0,1):3,(0,5):13,(1,2):14,(1,6):3,(2,3):10,(2,7):12,(3,4):10,(3,8):-12,(4,9):-10,(5,6):-10,(6,7):5,(7,8):14,(8,9):-11}
N={(0,1):-14,(0,2):-4,(0,8):-13,(1,2):3,(2,3):8,(3,4):8,(3,8):6,(4,5):10,(4,7):-11,(5,6):6,(6,7):9,(7,8):11}
def comp(n,E):
    p=list(range(n))
    def f(x):
        while p[x]!=x:x=p[x]
        return x
    for (a,b),w in E.items():
        if w<0:p[f(a)]=f(b)
    return [f(i) for i in range(n)]
def false_search():
    rng=random.Random(11);out=[]
    allp=[(a,b) for a in range(10) for b in range(a+1,10)]
    for t in range(60000):
        ed=rng.sample(allp,14)
        E={e:(1 if i<8 else -1)*rng.randint(3,14) for i,e in enumerate(ed)}
        if len({x for e in ed for x in e})<10: continue
        c=comp(10,E)
        if len(set(c))!=4: continue      # 6 loss pairs, 4 lumps: loss pairs form a forest
        ins=[e for e,w in E.items() if w>0 and c[e[0]]==c[e[1]]]
        if len(ins)!=2 or c[ins[0][0]]==c[ins[1][0]]: continue
        P0=sum(w for w in E.values() if w>0)
        res=[]
        for a,b in ins:
            adj={}
            for (x,y),w in E.items():
                if w<0: adj.setdefault(x,[]).append((y,-w));adj.setdefault(y,[]).append((x,-w))
            def path(x,g,seen):
                if x==g:return []
                for y,w in adj.get(x,[]):
                    if y not in seen:
                        r=path(y,g,seen|{y})
                        if r is not None:return [(w,x,y)]+r
                return None
            p=path(a,b,{a});res.append((E[(a,b)],min(p),p))
        if any(len(r[2])<2 or r[0]==r[1][0] for r in res): continue
        if len({r[0]>r[1][0] for r in res})!=2: continue
        v2=best(10,E)[0]
        pred=P0-sum(min(r[0],r[1][0]) for r in res)
        if v2>pred-6: continue
        out.append((v2-pred,pred,P0,v2,E,res))
        if len(out)>=6: break
    return out
if __name__=='__main__':
    for n,E,nm in((12,P,'problem'),(10,FAR,'far'),(9,N,'near')):
        v,c,a=best(n,E);S=sum(w for w in E.values() if w>0);A=sum(abs(w) for w in E.values())
        print(nm,'best',v,'ties',c,'plus',S,'abs',A,'energy',sum(E.values())-2*v,'side1',[i for i in range(n) if a>>i&1],'lost',[(e,w) for e,w in E.items() if (((a>>e[0])^(a>>e[1]))&1)!=(w>0)])
        print('   free',free(n,E)[0],free(n,E)[2] if n<11 else '')
    for x in false_search():
        f=free(10,x[4]);print(x[:4],'free check',f[0],'ties',f[2],x[4],x[5])
