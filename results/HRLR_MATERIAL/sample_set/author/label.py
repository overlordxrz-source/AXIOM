import random
from data import P,FAR,N
from gen import TOP,best,free
X={(4,5):7,(0,4):12,(1,8):12,(0,9):9,(3,7):6,(0,3):14,(1,3):13,(0,2):3,(3,4):-9,(5,8):-7,(4,7):-14,(1,2):-7,(2,8):-10,(2,6):-9}
def lab(n,seed):
    L=list('ABCDEFGHIJKL'[:n]);random.Random(seed).shuffle(L);return L
LP,LN,LX=lab(12,5),lab(9,6),lab(10,7)
def lists(E,L):
    r=[(''.join(sorted(L[a]+L[b])),w) for (a,b),w in E.items()]
    f=lambda s:', '.join('%s-%s %d'%(k[0],k[1],abs(w)) for k,w in sorted(r) if (w>0)==s)
    return f(True),f(False)
if __name__=='__main__':
    for nm,E,L,n,top in (('P',P,LP,12,'grid34'),('N',N,LN,9,'ring9'),('X',X,LX,10,None)):
        print(nm);print(' save',lists(E,L)[0]);print(' lose',lists(E,L)[1])
        v,c,a=best(n,E);print(' two banks',v,'ties',c,'groups',sorted(L[i] for i in range(n) if a>>i&1),sorted(L[i] for i in range(n) if not a>>i&1))
        f=free(n,E);print(' free',f[0],[sorted(L[i] for i in range(n) if f[1][i]==g) for g in sorted(set(f[1]))])
        for F in (TOP[top][1] if top else []):
            print('  loop',''.join(L[i] for i in F),[ (E.get((min(a,b),max(a,b)))) for a,b in zip(F,F[1:]+F[:1])])
    v,c,a=best(10,FAR);nm=['a%d'%i for i in range(1,6)]+['b%d'%i for i in range(1,6)]
    print('FAR',', '.join('%s-%s %+d'%(nm[x],nm[y],-w) for (x,y),w in FAR.items()));print([nm[i] for i in range(10) if a>>i&1])
