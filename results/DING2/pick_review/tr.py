"""own translation test. tr.py OUT perm R:D ...   perm: none | outer | outer2 | inner"""
import sys; from nets import *; from torch.nn.functional import cross_entropy
def auto(odd):   # conjugation by a permutation of the five points
    o=list(odd); i=[o.index(k) for k in range(5)]; return np.array([ix[tuple(o[p[i[k]]] for k in range(5))] for p in P])
S_={'none':np.arange(N),'outer':auto((1,0,2,3,4)),'outer2':auto((1,2,3,0,4)),'inner':auto((1,2,0,3,4))}
if __name__=='__main__':
    if sys.argv[1]=='check':
        for n,s in S_.items():
            hom=(s[T]==T[np.ix_(s,s)]).all(); act={b:[c for c in D if np.allclose(PR[b][np.ix_(s,s)],PR[c])] for b in D}; print(n,'homomorphism',hom,'bijection',len(set(s))==N,'5-cycle classes exchanged',all(typ[s[g]]!=typ[g] for g in range(N) if typ[g]>2),'blocks go to',act)
        sys.exit()
    s=torch.tensor(S_[sys.argv[2]])
    for J in sys.argv[3:]:
        R_,d=J.split(':'); r,w=load(R_),load(d); g=torch.Generator().manual_seed(4242); Q=torch.randint(N,(40000,4),generator=g); q=torch.randint(N,(6000,4),generator=g); y=s[prod(q)]
        X=run(w,Q,3); Yh=run(r,s[Q],3); x=run(w,q,3); res=[]
        def fin(h,i):
            for _ in range(i,3): h=step(r,h)
            return answer(r,h)
        for i in (0,1,2):
            A=X[i]-X[i].mean(0); C=A.T@A/len(A); M=torch.linalg.solve(C+1e-4*C.diagonal().mean()*torch.eye(64),A.T@(Yh[i]-Yh[i].mean(0))/len(A)); b=Yh[i].mean(0)-X[i].mean(0)@M
            sc=lambda:(fin(x[i]@M+b,i).argmax(1)==y).float().mean().item(); c=sc(); M=M.clone().requires_grad_(); b=b.clone().requires_grad_(); opt=torch.optim.Adam([M,b],lr=.003); n=1500
            for t in range(n):
                opt.param_groups[0]['lr']=.003*(1-t/n); p=torch.randint(N,(1024,4),generator=g)
                with torch.no_grad():
                    h=start(w,p)
                    for _ in range(i): h=step(w,h)
                l=cross_entropy(fin(h@M+b,i),s[prod(p)]); opt.zero_grad(); l.backward(); opt.step()
            with torch.no_grad(): res.append('step %d copy %.2f use %.2f'%(i,c,sc()))
        print(sys.argv[2],'| receiver',R_,'| donor',d,'|',' | '.join(res),file=open(sys.argv[1],'a'),flush=True)
