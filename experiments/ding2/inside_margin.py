# exploratory: could two waves do what one cannot (two hands of a clock)? margin of a mix of waves against the time with equal memory. python3 experiments/ding2/inside_margin.py
import sys,re,torch,math,numpy as np; from scipy.stats import spearmanr
P=59; FR=torch.arange(1,30).float()*2*math.pi/P; t=torch.arange(P).float(); BX=torch.stack([torch.cos(FR[:,None]*t),torch.sin(FR[:,None]*t)],1); BX=BX/BX.norm(dim=-1,keepdim=True)
pw=lambda M,cyc:(BX@M[cyc]).pow(2).sum((1,2)).numpy(); f=np.arange(1,30); d=np.arange(1,59); G=1-np.cos(2*np.pi*f[:,None]*d/59)  # 29 x 58
marg=lambda p:(p@G).min()/p.sum()
print('margin of one wave alone %.4f'%marg(np.eye(29)[3])); 
best=sorted([(marg(np.eye(29)[a]*.5+np.eye(29)[b]*.5),a+1,b+1) for a in range(29) for b in range(a)],reverse=True)
print('pairs, equal shares: best',[(round(q[0],3),q[2],q[1]) for q in best[:4]],'median %.3f'%np.median([q[0] for q in best]),'| (3,4) %.3f (2,4) %.3f (2,3) %.3f (4,5) %.3f (2,13) %.3f (3,13) %.3f (4,13) %.3f'%tuple(marg(sum(np.eye(29)[z-1] for z in pr)) for pr in ((3,4),(2,4),(2,3),(4,5),(2,13),(3,13),(4,13))))
rows=[]
for l in open('results/DING2/inside/origin/v6_set11.txt'):
    m=re.match(r'ORIGIN start (\d+) weights s0 memory s0 transition v6 edit - .*jump (\S+) end.*trace (\d+) \| waves (\S+)',l)
    if not m: continue
    s=int(m[1]); B=torch.load(f'scratch/ding2/states/state{s}_p1.pt'); o=pw(B['net']['out.weight'],B['cyc']); x=pw(B['net']['x.weight'],B['cyc']); e=np.zeros(29)
    for z in m[4].split(','): a,b=z.split(':'); e[int(a)-1]=float(b)
    rows.append([s,math.log2(int(m[2])),marg(e)]+[marg(np.sqrt(x*o)**q) for q in (1,2,4,8,16)]+[marg(o**q) for q in (1,2,4,8,16)])
r=np.array(rows)
for i,n in enumerate(['margin of the mix at the end']+['margin of the mix before, x*out strength to the power %d'%q for q in (1,2,4,8,16)]+['margin before, out strength to the power %d'%q for q in (1,2,4,8,16)]): c=spearmanr(r[:,2+i],r[:,1]); print('%-60s rank correlation with the time %.2f p %.4f'%(n,*c))
