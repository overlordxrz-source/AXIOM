"""JOINS (24 December 2026, exploratory): which partial products does a network make by itself on its way to a*b*c*d (A5)?
For every step and every stretch (ab, bc, cd, abc, bcd):  read = a linear reader finds the stretch's product in the inner state (60 choices, fresh questions; a product is not readable from the symbols themselves by a linear reader: see step 0);
used = the state is moved by (mean state with product g') - (mean state with product g) and the network goes on: share of answers that become the right answer for g'.
Planted controls with KNOWN order from merge.py's layer: seq (ab, then abc) and tree (ab and cd).  STOP RULE, fixed beforehand: seq must show used >= .5 for ab at step 1 and abc at step 2 and <= .2 for cd and bc; tree >= .5 for ab and cd at step 1 and <= .2 for bc.  Otherwise the test is dropped and nothing is said about the free networks.
once-left, once-mid, once-right, once-only: practice with two-symbol questions at that place (or none) beside the four-symbol ones.
python3 joins.py OUT once:SEED | once-mid:SEED[:LOOPS:UPDATES] | seq:SEED | tree:SEED ..."""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from depth import *
import merge_state as MS
SEG={'ab':(0,2),'bc':(1,3),'cd':(2,4),'abc':(0,3),'bcd':(1,4)}
def prod(T,q,i,j):
    y=q[:,i]
    for k in range(i+1,j): y=T[y,q[:,k]]
    return y
def train_placed(seed,where,L=3,cap=15000,B=1024,lr=.003):
    """half of every batch: short questions of two symbols at a fixed place (left ab, mid bc, right cd), the other places empty; half: four symbols.  only = four symbols only"""
    g=torch.Generator().manual_seed(3*10**6+seed); T=table('a5'); w,f,m=build('once',L,256,4,g); opt=torch.optim.AdamW(w,lr=lr,weight_decay=.1,betas=(.9,.98)); at={'left':0,'mid':1,'right':2,'only':None}[where]
    for n in range(1,cap+1):
        q=torch.randint(N,(B,4),generator=g); y=prod(T,q,0,4)
        if at is not None: h=B//2; y[:h]=T[q[:h,at],q[:h,at+1]]; e=torch.full((h,4),N); e[:,at:at+2]=q[:h,at:at+2]; q[:h]=e
        for z in opt.param_groups: z['lr']=lr*min(1,(cap-n+1)/(cap*.3))
        opt.zero_grad(); ce(f(q),y).backward(); opt.step()
    return f,w,m,None,T,None
def once_parts(seed,where='mixed',L=3,cap=15000):
    f,w,m,ask,T,c=train('a5',seed,.1,.003,'once',3,256,15000) if where=='mixed' else train_placed(seed,where,L,cap); emb,(a,b,cc,d),out,inn=w[0],w[1:5],w[5],w[6]; off=torch.arange(4)*(N+1)
    st=lambda q:[linear(embedding(q+off,emb).flatten(1),inn)]
    step=lambda h:h+linear(torch.relu(linear(h,a,b)),cc,d)
    return T,st,[step]*L,lambda h:linear(h,out)
if __name__=='__main__':
    o=open(sys.argv[1],'a')
    for J in sys.argv[2:]:
        kind,s,*opts=J.split(':'); T,st,steps,end=once_parts(int(s),'mixed' if kind=='once' else kind[5:],*map(int,opts)) if kind[:4]=='once' else MS.parts(kind,int(s)); g=torch.Generator().manual_seed(8); inv=(T==T[0,0]).nonzero()[:,1] if False else None
        with torch.no_grad():
            Q=torch.randint(N,(60000,4),generator=g); q=torch.randint(N,(4000,4),generator=g); H,h=st(Q)[0],st(q)[0]; ans=prod(T,q,0,4)
            for i in range(len(steps)+1):
                if i: H,h=steps[i-1](H),steps[i-1](h)
                X=H-H.mean(0); C=torch.linalg.inv(X.T@X/len(X)+1e-3*X.var(0).mean()*torch.eye(X.shape[1])); r=[]
                for n,(x,y) in SEG.items():
                    Y=prod(T,Q,x,y); M=torch.stack([H[Y==c].mean(0) for c in range(N)]); m0=M-H.mean(0); W_=m0@C; rd=((h-H.mean(0))@W_.T-.5*(W_*m0).sum(1)).argmax(1); yt=prod(T,q,x,y)
                    new=torch.randint(N,(len(q),),generator=g); z=h+M[new]-M[yt]
                    for k in range(i,len(steps)): z=steps[k](z)
                    t=new
                    if x>0: t=T[prod(T,q,0,x),t]
                    if y<4: t=T[t,prod(T,q,y,4)]
                    ok=new!=yt; r.append('%s read %.2f used %.2f'%(n,(rd==yt).float().mean(),(end(z).argmax(1)==t)[ok].float().mean()))
                z=h
                for k in range(i,len(steps)): z=steps[k](z)
                print(kind+(' loops %s updates %s'%tuple(opts) if opts else ''),s,'| step',i,'| right %.3f'%(end(z).argmax(1)==ans).float().mean(),'|',' | '.join(r),file=o,flush=True)
