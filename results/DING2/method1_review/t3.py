# class-mean move with own code; the same move with means taken from SHORT questions; shared parts
import sys
from own import *
from t2 import loadnet
def shortq(p,x,g):
    u=torch.randint(60,(len(p),),generator=g); r=torch.full((len(p),4),60); r[:,x]=u; r[:,x+1]=T[INV[u],p]; return r
def test(nm,n=2000,i=1):
    L,to,fin=loadnet(nm); g=torch.Generator().manual_seed(99); q=torch.randint(60,(n,4),generator=g); h=to(q,i); y=pr(q,0,4); print(nm,'step',i,'right %.3f'%(fin(h,i)==y).float().mean())
    Q=torch.randint(60,(40000,4),generator=g); HQ=to(Q,i); pl=nm.startswith('planted')
    for k in('ab','bc','cd'):
        a,b=SEG[k]; old=pr(q,a,b); new=T[old,rnd(n,g)]; t=new
        if a: t=T[pr(q,0,a),t]
        if b<4: t=T[t,pr(q,b,4)]
        Y=pr(Q,a,b); c=torch.bincount(Y,minlength=60)[:,None]; ML=torch.zeros(60,HQ.shape[1]).index_add_(0,Y,HQ)/c; f=lambda M,h=h,t=t:(fin(h+M[new]-M[old],i)==t).float().mean().item(); s='  %s: move with means of long questions %.2f'%(k,f(ML))
        if not pl:
            P=torch.arange(60).repeat(600); HS=to(shortq(P,a,g),i); MS=torch.zeros(60,64).index_add_(0,P,HS)/600; z=lambda M:M-M.mean(0)
            hs=to(shortq(old,a,g),i); base=(fin(hs,i)==old).float().mean().item()
            s+=' | means of SHORT questions put into long %.2f | short question right %.2f, short means into short %.2f, LONG means into short %.2f | cos of the two sets of means %.2f, size short/long %.2f'%(f(MS),base,f(MS,hs,new),f(ML,hs,new),torch.nn.functional.cosine_similarity(z(MS).flatten(),z(ML).flatten(),0),z(MS).norm()/z(ML).norm())
        print(s,flush=True)
if __name__=='__main__':
    for nm in sys.argv[1:]: nm,_,i=nm.partition('@'); test(nm,i=int(i or 1))
