# second tests of my own.  python3 t2.py NAME...   NAME = weights file middle part, or planted:seq|tree|mid
import sys
from own import *
def loadnet(nm):
    if nm.startswith('planted'):
        import os; k=nm.split(':')[1]; d=torch.load(OUT+'planted.pt'); p=d['seq' if k=='seq' else 'tree']; n8=lambda h:8*h/h.norm(dim=-1,keepdim=True)
        m=lambda a,b:n8(torch.relu(torch.cat([a,b],-1)@p[1].T+p[2])@p[3].T+p[4]); E4=lambda q:n8(p[0][q]).flatten(1); H=64
        at={'seq':[0,0,0],'mid':[1,0,0]}.get(k)
        def st(h,i):
            if k=='tree': return torch.cat([m(h[:,j:j+H],h[:,j+H:j+2*H]) for j in range(0,h.shape[1],2*H)],1)
            j=at[i]*H; return torch.cat([h[:,:j],m(h[:,j:j+H],h[:,j+H:j+2*H]),h[:,j+2*H:]],1)
        L=2 if k=='tree' else 3
        def to(q,i):
            h=E4(q)
            for z in range(i): h=st(h,z)
            return h
        def fin(h,i):
            for z in range(i,L): h=st(h,z)
            return (h@p[5].T).argmax(1)
        return L,to,fin
    w=torch.load(OUT+'w_%s.pt'%nm); L=int(nm.split('_')[-1]); return L,(lambda q,i:run(w,q,i)[-1]),(lambda h,i:on(w,h,L-i))
def fam(q,x,y,p):
    """all 60 questions like q outside x..x+1 whose pair product is p"""
    n=len(q); r=q[:,None].repeat(1,60,1); u=torch.arange(60)[None].expand(n,60); r[:,:,x]=u; r[:,:,x+1]=T[INV[u],p[:,None].expand(n,60)]; return r.reshape(-1,4)
def test(nm,n=300,i=1):
    L,to,fin=loadnet(nm); g=torch.Generator().manual_seed(4242); q=torch.randint(60,(n,4),generator=g); y=pr(q,0,4); h=to(q,i); out=['right %.2f'%(fin(h,i)==y).float().mean()]
    for k in('ab','bc','cd'):
        a,b=SEG[k]; p=pr(q,a,b); new=T[p,rnd(n,g)]; r=fam(q,a,b,p); m0=to(r,i).view(n,60,-1); m1=to(fam(q,a,b,new),i).view(n,60,-1).mean(1)
        t=new
        if a: t=T[pr(q,0,a),t]
        if b<4: t=T[t,pr(q,b,4)]
        full=(fin(m0[torch.arange(n),torch.randint(60,(n,),generator=g)],i)==y)      # whole-state swap, same product
        rq=q.clone(); rq[:,a:b]=torch.randint(60,(n,2),generator=g)
        ravg=r.view(n,60,4).clone(); ravg[:,:,a:b]=torch.randint(60,(n,60,2),generator=g); ra=to(ravg.view(-1,4),i).view(n,60,-1).mean(1)
        f=lambda z:z.float().mean().item()
        out.append('%s: whole swap %.2f (random pair %.2f) | averaged over 60 same-product pairs %.2f (random pairs %.2f) | move in same context %.2f'%(k,f(full),f(fin(to(rq,i),i)==y),f(fin(m0.mean(1),i)==y),f(fin(ra,i)==y),f(fin(h-m0.mean(1)+m1,i)==t)))
    print(nm,'step',i,'\n   '.join(out),flush=True)
if __name__=='__main__':
    for nm in sys.argv[1:]:
        nm,_,i=nm.partition('@'); test(nm,i=int(i or 1))
