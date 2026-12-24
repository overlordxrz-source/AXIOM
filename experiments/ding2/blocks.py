"""Which basic building blocks (irreducible representations 1, 3, 3', 4, 5) of A5 does a network write its symbols in?
A network's code for a symbol at one place = a table of 60 rows; the exact projector on each block (from the character table) splits it; printed: share of the power (constant part removed).  3 and 3' are exchanged by a symmetry of A5, the others are not.
python3 blocks.py WEIGHTFILE ... | --selftest"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from wait1 import table
T=table('a5'); N=60; e=int((T==torch.arange(N)).all(1).nonzero()[0]); inv=torch.tensor([int((T[g]==e).nonzero()[0]) for g in range(N)])
def order(g):
    n,x=1,g
    while x!=e: x=int(T[x,g]); n+=1
    return n
od=[order(g) for g in range(N)]; f0=od.index(5); cl={int(T[T[h,f0],inv[h]]) for h in range(N)}; p=(1+5**.5)/2
CH={'1':{1:1,2:1,3:1,'a':1,'b':1},'3':{1:3,2:-1,3:0,'a':p,'b':1-p},"3'":{1:3,2:-1,3:0,'a':1-p,'b':p},'4':{1:4,2:0,3:1,'a':-1,'b':-1},'5':{1:5,2:1,3:-1,'a':0,'b':0}}
kind=[('a' if g in cl else 'b') if od[g]==5 else od[g] for g in range(N)]
PR={r:sum(torch.eye(N,dtype=torch.double)[T[:,g]]*c[kind[g]]*c[1]/N for g in range(N)) for r,c in CH.items()}
def shares(E):
    E=E.double()-E.double().mean(0); t=(E**2).sum(); return {r:float(((PR[r]@E)**2).sum()/t) for r in PR if r!='1'}
if __name__=='__main__':
    if sys.argv[1]=='--selftest':
        print('blocks add up to everything',float((sum(PR.values())-torch.eye(N)).abs().max()),'| each is a projector',max(float((x@x-x).abs().max()) for x in PR.values()),'| sizes (must be 1 9 9 16 25)',[round(float(x.trace())) for x in PR.values()])
        print('random table (about .15 .15 .27 .42)',{k:round(v,2) for k,v in shares(torch.randn(60,4000)).items()}); sys.exit()
    for f in sys.argv[1:]:
        w=torch.load(f); E=w[0].reshape(4,61,64)[:,:60]; inn=w[6]; s=[shares(E[k]@inn[:,64*k:64*k+64].T) for k in range(4)]
        print('%-22s'%f.split('w_')[-1][:-3],' | '.join('place %d '%(k+1)+' '.join('%s:%.2f'%(r,v) for r,v in x.items()) for k,x in enumerate(s)))
