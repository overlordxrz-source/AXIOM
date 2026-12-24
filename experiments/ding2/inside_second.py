# with equal memory (size 6): does the strength of the second wave in the tables, before the first direct question, go along with the time? exploratory, uses the hidden circle. python3 experiments/ding2/inside_second.py FILE KIND [STATE FOLDER]
import sys,re,torch,math,numpy as np; from scipy.stats import spearmanr
P=59; FR=torch.arange(1,30).float()*2*math.pi/P; t=torch.arange(P).float(); BX=torch.stack([torch.cos(FR[:,None]*t),torch.sin(FR[:,None]*t)],1); BX=BX/BX.norm(dim=-1,keepdim=True)
pw=lambda M,cyc:(BX@M[cyc]).pow(2).sum((1,2)).numpy(); rows=[]
for l in open(sys.argv[1]):
    m=re.match(r'ORIGIN start (\d+) weights s0 memory s0 transition v6 edit - .*\| t10 (\S+) t50 (\S+) t80 (\S+) jump (\S+) end.*trace (\d+) \| waves (\d+):([\d.]+),(\d+):([\d.]+)',l)
    if not m: continue
    s=int(m[1]); B=torch.load(f'scratch/ding2/states/state{s}_p1.pt'); o=pw(B['net']['out.weight'],B['cyc']); x=pw(B['net']['x.weight'],B['cyc']); xo=np.sqrt(x*o)
    T=2000 if m[5]=='none' else int(m[5]); g=lambda v:np.sort(v)[::-1]; k=g(xo); share=k[1]/k[0]; neff=(xo.sum()**2/(xo**2).sum())
    rows.append((s,T,math.log2(T),k[1]/k[0],g(o)[1]/g(o)[0],g(x)[1]/g(x)[0],neff,int(m[6]),int(m[7]),float(m[8]),int(m[9]),float(m[10]),np.argsort(-xo)[1]+1))
r=np.array(rows,float)
for i,n in ((3,'second/first in x*out'),(4,'second/first in out'),(5,'second/first in x'),(6,'number of waves in x*out'),(9,'share of the winner at the end'),(11,'share of the second at the end')): c=spearmanr(r[:,i],r[:,2]); print('%-32s rank correlation with the time %.2f p %.4f'%(n,c[0],c[1]))
for q in sorted(rows,key=lambda q:q[1]): print(int(q[0]),'time',q[1],'| before: strongest %d second %d, second/first x*out %.2f out %.2f x %.2f | at the end: %d:%.2f %d:%.2f'%(q[7],q[12],q[3],q[4],q[5],q[8],q[9],q[10],q[11]))
