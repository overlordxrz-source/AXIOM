from core import *
from collections import Counter
n=5;N=32;W=worlds(views(n),n);price=Pricer(n);rng=np.random.default_rng(7);F=[]
while len(F)<1500:
    f=rng.integers(0,2,N).astype(np.uint8)
    if 0<f.sum()<N:F.append(f)
key=[];num=[];best=[]
for f in F:
    p=np.concatenate([price(f[W[i:i+8000]].astype(np.int16)) for i in range(0,len(W),8000)]);b=p==p.min();best.append(b);num.append(b.sum());key.append((p.min(),tuple(np.unique(p,return_counts=True)[1])))
num=np.array(num);R=json.load(open(A+r"\ONEVIEW\pairs_5.json"));use=[];ok=0;same=0;alls=[]
for i in range(300):
    d=np.array([abs(np.log(num[j]/num[i])) if key[j]!=key[i] else 9 for j in range(300,1500)]);j=300+int(np.argmin(d));use.append(j);same+=key[j][0]==key[i][0]
    c=int((best[i]&best[j]).sum());ok+=(num[i]==R[i]['nf'])and(num[j]==R[i]['near'])and c==R[i]['control'][0] and int((best[i]&best[300+i]).sum())==R[i]['lot'][0]
    t=np.flatnonzero(d<d.min()+1e-9)+300;alls.append(np.mean([(best[i]&best[q]).any() for q in t]))
c=Counter(use);print('replay matches',ok,'distinct controls',len(c),'most used',c.most_common(4),'same best price',same,'share averaged over all tied controls',np.mean(alls),'kinds among 300',len(set(key[:300])))
