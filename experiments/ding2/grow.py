"""GROW: one starting network, one practice, several direct phases. Follows CROSS (cross.py stays as registered); with prand=0 pre=0 post=0 it gives the same updates of the jump.
python3 grow.py start=201 practice=step prand=0 pre=0 post=0 noise=1 draws=11:0,12:0 [dir=2000] [cap=8000] [luckrule=cross] [after=0]
start     seed of the starting weights and of the hidden circle (as in cross.py)
practice  none | step (loop j names the place j steps on) | power (7j steps on, same circle) | scram (the same eight answers as step, in a fixed mixed order) | other (steps of one on ANOTHER circle through the same symbols)
prand     0: every update of practice sees all 59 symbols (as in cross.py); r>0: a random half of them, drawn with seed r. This is the part of practice that can differ for one and the same start
pre,post  size of random noise put on all weights before / after practice, drawn with seed noise (relative to each table's own spread)
base      file with a kept practised state: practice is skipped, the state is read (give the same start)
graft     FILE:x+out  these parts (x k a b out memory) come from another kept state, each with its own optimiser memory; 'memory' = only the optimiser's memory of all parts
edit      changes to the x- and read-out table along the circle, after practice: remove:4 takes wave 4 out; swap:4-13 exchanges the content of waves 4 and 13; several joined by +
memory    keep | zero : the optimiser's memory at the start of the direct phase
vscale    factor on the optimiser's remembered squared gradients (v) of everything that practice used; the tokens of the direct questions were never used and have none
protect   for the first N updates of the direct phase only the tokens of the step numbers (k) learn, everything else is frozen
warm      N: the step size of all weights grows evenly from 0 to its full value over the first N updates of the direct phase
track     updates of the direct phase, joined by commas: how much of the practised skill is left there (mean over the 8 loops of the share right), with the share right on seen and unseen questions
keep      file for the practised state with the optimiser's memory
draws     question set : order ; each pair is one direct phase from the same practised state
Printed per direct phase: first update with 10/50/80/95% right on unseen questions (looked at every 50), the waves of the answer pattern at the end (needs the hidden circle, an outsider cannot see it), and the trace: strongest wave in the read-out table at the end of practice."""
import sys,time,copy,torch,torch.nn as nn
A=dict(start='201',practice='step',prand='0',pre='0',post='0',noise='1',draws='11:0',dir='2000',cap='8000',after='0',luckrule='cross',keep='',base='',graft='',edit='',memory='keep',vscale='1',protect='0',warm='0',track=''); A.update(z.split('=',1) for z in sys.argv[1:])
S=int(A['start']); KIND=A['practice']; PR=int(A['prand']); DIR=int(A['dir']); CAP=int(A['cap']); AFTER=int(A['after'])
torch.set_num_threads(1); g=torch.Generator().manual_seed(S); torch.manual_seed(S); P,D,W=59,64,256; ce=nn.CrossEntropyLoss()
cyc=torch.randperm(P,generator=g); pos=torch.empty(P,dtype=torch.long); pos[cyc]=torch.arange(P)
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
    def forward(s,x,k,loops):
        h=s.x(x); q=s.k(k); o=[]
        for _ in range(loops): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1)))); o.append(s.out(h))
        return o
def shake(m,eps,seed):
    if eps>0:
        r=torch.Generator().manual_seed(31337+seed)
        with torch.no_grad():
            for p in m.parameters(): p.add_(eps*p.std()*torch.randn(p.shape,generator=r))
net=Net(); shake(net,float(A['pre']),int(A['noise'])); opt=torch.optim.AdamW(net.parameters(),lr=1e-3,weight_decay=.1,betas=(.9,.98)); x1=torch.arange(P); k0=torch.zeros(P,dtype=torch.long); PU=0; low=0.
SIG=[4,7,1,8,3,6,2,5] if KIND=='scram' else list(range(1,9)); MULT=7 if KIND=='power' else 1; pc,pp=cyc,pos
if KIND=='other': pc=torch.randperm(P,generator=torch.Generator().manual_seed(500000+S)); pp=torch.empty(P,dtype=torch.long); pp[pc]=torch.arange(P)
y=[pc[(pp+SIG[j]*MULT)%P] for j in range(8)]
def right():
    with torch.no_grad(): o=net(x1,k0,8); return min((o[j].argmax(-1)==y[j]).float().mean().item() for j in range(8))
if KIND!='none' and not A['base']:
    r=torch.Generator().manual_seed(9000000+1000*S+PR)
    for i in range(5000):
        if i%100==0 and right()>=.99: break
        z=torch.randperm(P,generator=r)[:P//2] if PR else x1
        o=net(z,k0[z],8); opt.zero_grad(); (sum(ce(o[j],y[j][z]) for j in range(8))/8).backward(); opt.step()
    PU=i; low=right()
NAMES=['x.weight','k.weight','a.weight','a.bias','b.weight','b.bias','out.weight']   # order of net.parameters(), which is the order of the optimiser's memory
assert [n for n,_ in net.named_parameters()]==NAMES
if A['base']:
    B=torch.load(A['base']); assert torch.equal(B['cyc'],cyc),'the kept state belongs to another circle'; net.load_state_dict(B['net']); opt.load_state_dict(B['opt']); PU=B['pupdates']; low=right()
if A['graft']:
    fn,parts=A['graft'].rsplit(':',1); G=torch.load(fn); assert torch.equal(G['cyc'],cyc); n_=net.state_dict(); o_=opt.state_dict()
    for i,n in enumerate(NAMES):
        if n.split('.')[0] in parts.split('+'): n_[n]=G['net'][n].clone()
        if n.split('.')[0] in parts.split('+') or 'memory' in parts.split('+'): o_['state'][i]=copy.deepcopy(G['opt']['state'][i])
    net.load_state_dict(n_); opt.load_state_dict(o_)
if A['memory']=='zero': opt=torch.optim.AdamW(net.parameters(),lr=1e-3,weight_decay=.1,betas=(.9,.98))
if float(A['vscale'])!=1:
    o_=opt.state_dict()
    for i in o_['state']: o_['state'][i]['exp_avg_sq']=o_['state'][i]['exp_avg_sq']*float(A['vscale'])
    opt.load_state_dict(o_)
shake(net,float(A['post']),int(A['noise']))
FR=torch.arange(1,30).float()*2*torch.pi/P
def basis(t): B=torch.stack([torch.cos(FR[:,None]*t),torch.sin(FR[:,None]*t)],1); return B/B.norm(dim=-1,keepdim=True)
BX=basis(torch.arange(P).float()); power=lambda M:(BX@M[cyc]).pow(2).sum((1,2))
tx,to=power(net.x.weight.data),power(net.out.weight.data)
for e in filter(None,A['edit'].split('+')):
    kind,z=e.split(':'); z=[int(v)-1 for v in z.split('-')]
    with torch.no_grad():
        for T_ in (net.x.weight,net.out.weight):
            C=torch.einsum('fsp,pd->fsd',BX[z],T_[cyc]); Z=T_[cyc]-torch.einsum('fsp,fsd->pd',BX[z],C)
            if kind=='swap': Z=Z+torch.einsum('fsp,fsd->pd',BX[z],C.flip(0))
            T_[cyc]=Z
for q in opt.param_groups: q['weight_decay']=1.
s0=copy.deepcopy(net.state_dict()); o0=copy.deepcopy(opt.state_dict())
if A['keep']: torch.save({'net':s0,'opt':o0,'cyc':cyc,'pupdates':PU,'args':A},A['keep'])
X,K=torch.meshgrid(torch.arange(P),torch.arange(1,P),indexing='ij'); X=X.flatten(); K=K.flatten(); lo=K<=8
for pair in A['draws'].split(','):
    sp,luck=map(int,pair.split(':')); hi=torch.where(~lo)[0]; hi=hi[torch.randperm(len(hi),generator=torch.Generator().manual_seed(77000+sp))]; Y=cyc[X]; tr,te=hi[:DIR],hi[DIR:]
    xa=torch.cat([Y[lo],Y[tr]]); ka=torch.cat([K[lo],K[tr]]); ya=cyc[(pos[xa]+ka)%P]; xt,kt=Y[te],K[te]; yt=cyc[(pos[xt]+kt)%P]; n=len(xa)
    m=Net(); m.load_state_dict(s0); op=torch.optim.AdamW(m.parameters(),lr=1e-3,betas=(.9,.98)); op.load_state_dict(copy.deepcopy(o0)); gen=torch.Generator().manual_seed(1000*S+7*sp+luck if A['luckrule']=='cross' else 40000000+100000*S+1000*sp+luck); T={}; jump=None; t0=time.time(); near={}; i=0; TR=[int(v) for v in A['track'].split(',') if v]; tr_=[]
    while i<CAP:
        if i in TR:
            with torch.no_grad(): q=m(x1,k0,8); tr_.append('%d:%.2f/%.2f/%.2f'%(i,sum((q[j].argmax(-1)==y[j]).float().mean().item() for j in range(8))/8,(m(xa,ka,2)[-1].argmax(-1)==ya).float().mean().item(),(m(xt,kt,2)[-1].argmax(-1)==yt).float().mean().item()))
        if i%50==0:
            with torch.no_grad(): o=m(xt,kt,2)[-1]; off=(pos[o.argmax(-1)]-pos[yt])%P; acc=(off==0).float().mean().item(); nb=((off==0)|(off==1)|(off==P-1)).float().mean().item()
            for z in (10,50,80,95):
                if z not in T and acc>=z/100: T[z]=i
                if z not in near and nb>=z/100: near[z]=i
            if 95 in T and i>=T[95]+AFTER: break
        j=torch.randperm(n,generator=gen)[:n//2]; op.zero_grad(); ce(m(xa[j],ka[j],2)[-1],ya[j]).backward()
        if i<int(A['protect']):
            for n_,p_ in m.named_parameters():
                if n_!='k.weight': p_.grad=None
        if int(A['warm']): op.param_groups[0]['lr']=1e-3*min(1.,(i+1)/int(A['warm']))
        op.step(); i+=1
    with torch.no_grad(): o=m(xt,kt,2)[-1]; sym=cyc[(pos[yt][:,None]+torch.arange(P))%P]; pr=o.gather(1,sym).mean(0); F=torch.fft.rfft(pr).real[1:].clamp(min=0); F=F/F.sum(); top=F.argsort(descending=True)[:5]
    print('GROW start %d base %s graft %s edit %s memory %s practice %s prand %d pre %s post %s noise %s pupdates %d plow %.3f split %d luck %d | t10 %s t50 %s t80 %s jump %s | near10 %s near50 %s near80 %s near95 %s | waves %s | trace_out %s | trace_x %s | time %.0fs%s'%(S,A['base'].split('/')[-1] or '-',A['graft'].split('/')[-1] or '-',A['edit'] or '-',A['memory'],KIND,PR,A['pre'],A['post'],A['noise'],PU,low,sp,luck,*[T.get(z,'none') for z in (10,50,80,95)],*[near.get(z,'none') for z in (10,50,80,95)],','.join('%d:%.2f'%(f+1,F[f]) for f in top),','.join('%d:%.1f'%(f+1,to[f]/to.mean()) for f in to.argsort(descending=True)[:4]),','.join('%d:%.1f'%(f+1,tx[f]/tx.mean()) for f in tx.argsort(descending=True)[:4]),time.time()-t0,(' | vscale %s protect %s warm %s'%(A['vscale'],A['protect'],A['warm']) if (A['vscale'],A['protect'],A['warm'])!=('1','0','0') else '')+(' | left/seen/unseen '+' '.join(tr_) if tr_ else '')),flush=True)
