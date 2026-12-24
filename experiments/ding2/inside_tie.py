# is a slow practised network one in which two waves are equally strong in the tables? exploratory (uses the hidden circle). python3 experiments/ding2/inside_tie.py
import warnings; warnings.simplefilter("ignore")
import torch,glob,re,numpy as np,math
from scipy.stats import spearmanr
P=59; FR=torch.arange(1,30).float()*2*math.pi/P; t=torch.arange(P).float(); BX=torch.stack([torch.cos(FR[:,None]*t),torch.sin(FR[:,None]*t)],1); BX=BX/BX.norm(dim=-1,keepdim=True)
pw=lambda M,cyc:(BX@M[cyc]).pow(2).sum((1,2)).numpy()
J={}
for f in glob.glob('results/DING2/cross1/p1/*.txt'):
    for l in open(f):
        m=re.match(r'CELL state (\d+) split (\d+) luck (\d+).*jump (\S+)',l); s,q,k=map(int,m.groups()[:3]); v=m.group(4); J.setdefault(s,[]).append(math.log2(8000 if v=='none' else int(v)))
rows=[]
for s in range(201,225):
    B=torch.load(f'scratch/ding2/states/state{s}_p1.pt'); n=B['net']; cyc=B['cyc']; o=pw(n['out.weight'],cyc); x=pw(n['x.weight'],cyc); xo=x*o
    def gap(v): z=np.sort(v)[::-1]; return math.log(z[0]/z[1])
    ho=o/o.sum(); hx=x/x.sum(); hp=xo/xo.sum(); ent=lambda h:math.exp(-(h*np.log(h)).sum())
    rows.append((s,np.mean(J[s]),gap(o),gap(x),gap(xo),o.max()/o.mean(),xo.max()/xo.mean(),ent(ho),ent(hp),B.get('pupdates',0), int(o.argmax()+1),int(x.argmax()+1),float(o.argmax()!=x.argmax())))
r=np.array(rows,float); names='gap_out gap_x gap_xo top_out top_xo neff_out neff_xo pupdates'.split()
for i,nm in enumerate(names): c=spearmanr(r[:,2+i],r[:,1]); print('%-9s rank correlation with the time %.2f p %.3f'%(nm,c[0],c[1]))
print('mean log2 time when the strongest wave of x and out agree %.2f (%d), disagree %.2f (%d)'%(r[r[:,12]==0,1].mean(),(r[:,12]==0).sum(),r[r[:,12]==1,1].mean(),(r[:,12]==1).sum()))
for q in sorted(rows,key=lambda q:q[1]): print('%d time %5.0f | gap out %.2f x %.2f xo %.2f | top out %.1f | strongest out %d x %d'%(q[0],2**q[1],*q[2:6],q[10],q[11]))
print('TWINS of 212')
for i in range(1,10):
    B=torch.load(f'scratch/ding2/twins/s212_n{i}.pt'); n=B['net']; cyc=B['cyc']; o=pw(n['out.weight'],cyc); x=pw(n['x.weight'],cyc)
    T=[re.search(r'jump (\S+)',l).group(1) for l in open(f'scratch/ding2/twins/s212_n{i}.txt')]
    print(i,T,'practice',B['pupdates'],'| out 3/4: %.2f x 3/4: %.2f xo 3/4 %.2f'%(o[2]/o[3],x[2]/x[3],x[2]*o[2]/x[3]/o[3]),'norms',' '.join('%s %.2f'%(k,v.norm()) for k,v in n.items()))
