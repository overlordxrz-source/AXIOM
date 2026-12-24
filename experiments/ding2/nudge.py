"""NUDGE (copy of origin.py, 24 December, 18:50): s1@400 = the nudge of one part in a million is put on at update 400 of practice instead of before it; s1@end = after practice.
ORIGIN: where does the difference in time come from: the start, what practice made of it (weights), or the accident of the moment at which practice ended (memory of the optimiser)?
python3 origin.py START "RUN RUN ..." OUTFILE [CAP=8000] [EVERY=50]
World, network, practice and direct phase as in cross.py (59 symbols on a hidden circle, eight loops of practice, two loops for direct questions).
RUN = weights,memory,transition,edit,set:order      for example  s1,s1,keep,-,11:0
  weights     practised state whose weights are used:  KIND + number of the twin.  Twins have the same start; noise of one part in a million, drawn with the twin's number, is put on the start before practice (0 = no noise)
              KIND  s steps of one | p steps of seven on the same circle | c the same eight answers as s in a fixed mixed order | o steps of one on ANOTHER circle | n no practice
              +N after the twin's number: practice went on for N more updates after the stop rule was met, for example s0+50
              L6 at the end: a chain of 6 loops in practice instead of 8 (s and p only), for example s0L6
  memory      state whose optimiser memory is used (same notation), or  0  = fresh optimiser
  transition  keep: as in CROSS1 | vX: the remembered squared gradients are all multiplied by one factor, so that their size v (log2 of the root of their sum) becomes X | eX: fresh optimiser, but every remembered squared gradient starts at one and the same value, chosen so that the size is X, the tokens included | what is in the memory? all with total size X and no memory for the tokens of the direct questions: iX as vX, but the running mean of the gradients (m) is cleared; tX one value per table (its mean); uX one value for everything that practice used; hX the values of vX shuffled inside each table | gN: gentle, the step size of everything practice used (all but the tokens of the step numbers) grows evenly from 0 to full over the first N updates | fN: the same parts are frozen for the first N updates | kNN: no hold, but the same parts are multiplied once by .NN | dN: weight decay N instead of 1 for everything | qX: as vX, but weight decay is off for the same parts in the first 500 updates (put in on 24 December, 18:40, by the second account)
  edit        - | remT: the strongest wave of the read-out table is taken out of the x- and read-out table | swT-13: its content is exchanged with wave 13 | sw13-20: two weak waves are exchanged (sham)
Each practice is done once per call and kept in memory. One line per run; unseen questions are looked at every EVERY updates."""
import sys,time,copy,math,torch,torch.nn as nn
import os
DB=bool(os.environ.get('DOUBLE'))   # double precision, from the same single-precision starting numbers
S=int(sys.argv[1]); RUNS=sys.argv[2].split(); OUT=sys.argv[3]; CAP=int(sys.argv[4]) if len(sys.argv)>4 else 8000; EV=int(sys.argv[5]) if len(sys.argv)>5 else 50
torch.set_num_threads(1); P,D,W=59,64,256; ce=nn.CrossEntropyLoss(); NAMES=['x.weight','k.weight','a.weight','a.bias','b.weight','b.bias','out.weight']
g=torch.Generator().manual_seed(S); cyc=torch.randperm(P,generator=g); inv=lambda c:torch.empty(P,dtype=torch.long).scatter_(0,c,torch.arange(P)); pos=inv(cyc)
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.x=nn.Embedding(P,D); s.k=nn.Embedding(P,D); s.a=nn.Linear(2*D,W); s.b=nn.Linear(W,D); s.out=nn.Linear(D,P,bias=False)
    def forward(s,x,k,loops):
        h=s.x(x); q=s.k(k); o=[]
        for _ in range(loops): h=h+s.b(torch.relu(s.a(torch.cat([h,q],-1)))); o.append(s.out(h))
        return o
adam=lambda ps,wd:torch.optim.AdamW(ps,lr=1e-3,weight_decay=wd,betas=(.9,.98)); x1=torch.arange(P); k0=torch.zeros(P,dtype=torch.long); KEPT={}
FR=torch.arange(1,30).float()*2*math.pi/P; t_=torch.arange(P).float(); BX=torch.stack([torch.cos(FR[:,None]*t_),torch.sin(FR[:,None]*t_)],1); BX=BX/BX.norm(dim=-1,keepdim=True)
power=lambda M:(BX@M[cyc].float()).pow(2).sum((1,2))
LIVE={}
def nudge(net,tw):
    r=torch.Generator().manual_seed(31337+tw)
    with torch.no_grad():
        for p in net.parameters(): p.add_(1e-6*p.std()*torch.randn(p.shape,generator=r).to(p.dtype))
def practise(name):
    """practised state: weights, memory of the optimiser per table, number of updates, targets of practice, share right in the worst loop, size of the remembered gradients"""
    if name in KEPT: return KEPT[name]
    base,more=(name.split('+')+['0'])[:2]; more=int(more); kind,tw=base[0],int(base[1:].split('L')[0].split('@')[0]); AT=base.split('@')[1] if '@' in base else '0'; NL=int(base.split('L')[1]) if 'L' in base else 8
    if base not in LIVE or LIVE[base]['extra']>more:
        torch.manual_seed(S); net=Net()
        if DB: net=net.double()
        if tw and AT=='0': nudge(net,tw)
        sig=[4,7,1,8,3,6,2,5] if kind=='c' else list(range(1,NL+1)); mu=7 if kind=='p' else 1; c=torch.randperm(P,generator=torch.Generator().manual_seed(500000+S)) if kind=='o' else cyc; q=inv(c)
        LIVE[base]=dict(net=net,opt=adam(net.parameters(),.1),y=[c[(q+j*mu)%P] for j in sig],n=0,extra=None)
    L=LIVE[base]; net,opt,y=L['net'],L['opt'],L['y']
    def right():
        with torch.no_grad(): o=net(x1,k0,NL); return min((o[j].argmax(-1)==y[j]).float().mean().item() for j in range(NL))
    def step():
        if tw and AT==str(L['n']) and L['n']: nudge(net,tw)
        o=net(x1,k0,NL); opt.zero_grad(); (sum(ce(o[j],y[j]) for j in range(NL))/NL).backward(); opt.step(); L['n']+=1
        if L['n']%10==0: L.setdefault('V',[]).append(math.log2(math.sqrt(sum(z['exp_avg_sq'].sum().item() for z in opt.state_dict()['state'].values()))+1e-30))
    if kind!='n':
        if L['extra'] is None:
            while not (L['n']%100==0 and right()>=.99 or L['n']==5000): step()
            L['extra']=0
        while L['extra']<more: step(); L['extra']+=1
    if AT=='end' and tw and L['extra']==0: nudge(net,tw)
    low=right() if kind!='n' else 0.; st=opt.state_dict()['state']; v=math.log2(math.sqrt(sum(st[i]['exp_avg_sq'].sum().item() for i in st))+1e-30) if st else float('nan')
    if kind!='n':
        w=torch.cat([p.detach().flatten() for p in net.parameters()]); far=(w-KEPT['s0']['w']).norm().item()/KEPT['s0']['w'].norm().item() if 's0' in KEPT else 0.; V=L['V']; jolts=[10*(i+1) for i in range(1,len(V)) if V[i]>V[i-1]+1 and 10*(i+1)>150]
        print('PRACTICE start %d state %s stopped %d v %.2f distance_from_s0 %.6f jolts %s'%(S,name,L['n'],v,far,','.join(map(str,jolts)) or '-'),file=open(OUT,'a'),flush=True)
    else: w=None
    KEPT[name]=dict(w=w,net=copy.deepcopy(net.state_dict()),mem=copy.deepcopy(st),n=L['n'],low=low,v=v,y=y); return KEPT[name]
def edit(sd,how):
    top=int(power(sd['out.weight']).argmax())+1
    global TR_; z_=power(sd['out.weight']); TR_=','.join('%d:%.1f'%(int(i)+1,z_[i]/z_.mean()) for i in z_.argsort(descending=True)[:4])
    if how=='-': return top
    kind='rem' if how.startswith('rem') else 'sw'; z=[top if q=='T' else int(q) for q in how[len(kind):].split('-')]; ix=[q-1 for q in z]
    if len(set(z))<len(z): return top   # the strongest wave is already the target
    for n in ('x.weight','out.weight'):
        M=sd[n][cyc]; C=torch.einsum('fsp,pd->fsd',BX[ix],M); M=M-torch.einsum('fsp,fsd->pd',BX[ix],C)
        if kind=='sw': M=M+torch.einsum('fsp,fsd->pd',BX[ix],C.flip(0))
        sd[n]=sd[n].clone(); sd[n][cyc]=M
    return top
X,K=torch.meshgrid(torch.arange(P),torch.arange(1,P),indexing='ij'); X=X.flatten(); K=K.flatten(); LO=K<=8; Y=cyc[X]; ANS=cyc[(X+K)%P]
def direct(run):
    wn,mn,tr,ed,dr=run.split(','); trn=tr; b2=.98; sp,lu=map(int,dr.split(':'))
    WQ=tr[0]=='q'; tr='v'+tr[1:] if WQ else tr; SH=float('.'+tr[1:]) if tr[0]=='k' and tr[1:].isdigit() else 1.
    if tr[0]=='v' and 'b' in tr: tr,z=tr.split('b'); b2=float('.'+z)
    A=practise(wn); sd={n:v.clone() for n,v in A['net'].items()}; top=edit(sd,ed); m=Net().to(next(iter(sd.values())).dtype); m.load_state_dict(sd)
    if SH<1:
        with torch.no_grad():
            for n_,p_ in m.named_parameters():
                if n_!='k.weight': p_.mul_(SH)
    B=None if mn=='0' else practise(mn)
    ps=dict(m.named_parameters()); op=torch.optim.AdamW([{'params':[ps['k.weight']]},{'params':[ps[n] for n in NAMES if n!='k.weight']}],lr=1e-3,weight_decay=float(tr[1:]) if tr[0]=='d' else 1.,betas=(.9,b2)); order=['k.weight']+[n for n in NAMES if n!='k.weight']
    if B and B['mem']:
        q=op.state_dict(); q['state']={i:copy.deepcopy(B['mem'][NAMES.index(n)]) for i,n in enumerate(order)}
        if tr[0]=='v':
            for z in q['state'].values(): z['exp_avg_sq']=z['exp_avg_sq']*4**(float(tr[1:])-B['v'])
        if tr[0] in 'ituh' and tr!='keep':
            f_=4**(float(tr[1:])-B['v']); old={i:(torch.arange(P)<1)[:,None].expand(P,D) if n=='k.weight' else torch.ones_like(ps[n],dtype=torch.bool) for i,n in enumerate(order)}; tot=sum(z['exp_avg_sq'].sum() for z in q['state'].values())*f_; cnt=sum(o.sum() for o in old.values()); r_=torch.Generator().manual_seed(S)
            for i,z in q['state'].items():
                z['exp_avg']=torch.zeros_like(z['exp_avg']); vv=z['exp_avg_sq']*f_; o=old[i]
                if tr[0]=='t': vv=torch.where(o,vv.sum()/o.sum(),0.)
                if tr[0]=='u': vv=torch.where(o,tot/cnt,0.)
                if tr[0]=='h': w_=vv[o]; vv=torch.zeros_like(vv); vv[o]=w_[torch.randperm(len(w_),generator=r_)]
                z['exp_avg_sq']=vv
        op.load_state_dict(q)
        for z in op.param_groups: z['betas']=(.9,b2)
    if tr[0]=='e':
        c_=4**float(tr[1:])/sum(p.numel() for p in m.parameters()); q=op.state_dict(); q['state']={i:{'step':torch.tensor(1000.),'exp_avg':torch.zeros_like(ps[n]),'exp_avg_sq':torch.full_like(ps[n],c_)} for i,n in enumerate(order)}; op.load_state_dict(q)
    N=int(tr[1:]) if tr[0] in 'gfxy' else 0; hi=torch.where(~LO)[0]; hi=hi[torch.randperm(len(hi),generator=torch.Generator().manual_seed(77000+sp))]; a=torch.cat([torch.where(LO)[0],hi[:2000]]); b=hi[2000:]; xa,ka,ya,xt,kt,yt=Y[a],K[a],ANS[a],Y[b],K[b],ANS[b]; n=len(a)
    gen=torch.Generator().manual_seed(1000*S+7*sp+lu); T={}; T1={}; seen=None; t0=time.time(); y=A['y']; left={}; acc=0.
    for i in range(CAP+1):
        if i in (0,25,100,200):
            with torch.no_grad(): q=m(x1,k0,len(y)); left[i]=sum((q[j].argmax(-1)==y[j]).float().mean().item() for j in range(len(y)))/len(y)
        if i%EV==0:
            with torch.no_grad(): o=m(xt,kt,2)[-1]; off=(pos[o.argmax(-1)]-pos[yt])%P; acc=(off==0).float().mean().item(); s_=(m(xa,ka,2)[-1].argmax(-1)==ya).float().mean().item() if seen is None else 1.
            if seen is None and s_>=.95: seen=(i,acc)
            for z in (10,50,80,95):
                if z not in T and acc>=z/100: T[z]=i
            if 95 in T: break
        if i==CAP: break
        j=torch.randperm(n,generator=gen)[:n//2]; op.zero_grad(set_to_none=True); ce(m(xa[j],ka[j],2)[-1],ya[j]).backward()
        if WQ: op.param_groups[1]['weight_decay']=0. if i<500 else 1.
        if N:
            if tr[0]=='g': op.param_groups[1]['lr']=1e-3*min(1.,(i+1)/N)
            elif tr[0] in 'xy':
                z=min(1.,2**((i-N)/68.62)); op.param_groups[1]['lr']=1e-3*z
                if tr[0]=='y': op.param_groups[1]['weight_decay']=1/z
            elif i<N:
                for q in op.param_groups[1]['params']: q.grad=None
        op.step()
    with torch.no_grad(): o=m(xt,kt,2)[-1]; pr=o.gather(1,cyc[(pos[yt][:,None]+torch.arange(P))%P]).mean(0); F=torch.fft.rfft(pr).real[1:].clamp(min=0); F=F/F.sum(); w=F.argsort(descending=True)[:4]
    f=lambda z:T.get(z,'none')
    return 'ORIGIN start %d weights %s memory %s transition %s edit %s split %d luck %d cap %d | pupdates %d plow %.3f v %.2f | t10 %s t50 %s t80 %s jump %s end %.3f | seen95 %s unseen_then %s | left %s | trace %d (%s) | waves %s | time %.0fs'%(S,wn,mn,trn,ed,sp,lu,CAP,A['n'],A['low'],B['v'] if B else float('nan'),f(10),f(50),f(80),f(95),acc,seen[0] if seen else 'none','%.3f'%seen[1] if seen else 'none','/'.join('%.2f'%left[z] for z in sorted(left)),top,TR_,','.join('%d:%.2f'%(int(z)+1,F[z]) for z in w),time.time()-t0)
with open(OUT,'a') as fo:
    for r in RUNS: print(direct(r),file=fo,flush=True)
