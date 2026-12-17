"""B: no fitting. Symbol maps written down by hand from the known isotopy, through each body's own (deterministically retrained) encoder."""
from lib import *
from experiments import x4b_run as R, x4_src as S, x2_run as X
def source(law,seed):
    old=S.Sensors.compose; S.Sensors.compose=lambda self,u,v:R.LAWS[law][1](u,v)
    try: return S.train('rotor',seed,5000,stop=.98)
    finally: S.Sensors.compose=old
p1,p2,q=iso_maps(5401); RC=dict(add=(I,I,I),neg=(I,I,-I%N),sub=(I,-I%N,I),isotope=(p1,p2,q))      # table = q[(r[x]+c[y]) mod 48]
for t,(r,c,o) in RC.items(): assert (o[np.add.outer(r,c)%N]==raw(t,5401)).all()
SG=dict(sum=(1,1,1),neg=(1,1,-1),diff=(1,-1,1))
for law,seeds in (('sum',range(5100,5108)),('neg',(5200,5201)),('diff',(5300,5301))):
    for seed in seeds:
        m=source(law,seed); b=load(B4(law,seed)); same=all(torch.equal(x,y) for x,y in zip(m.net.body_parameters(),b.body_parameters()))
        with torch.no_grad(): e=m.table(torch.tensor(I/48.,dtype=torch.float32))
        a,bb,cc=SG[law]; out={}
        for t,(r,c,o) in RC.items():
            inv=np.argsort(o); Es=[e[(a*r)%N],e[(bb*c)%N],e[(cc*inv)%N]]; ok=whole(b,Es)==raw(t,5401).reshape(-1); out[t]=(round(float(ok.mean()),3),round(float((whole(b,[e]*3)==raw(t,5401).reshape(-1)).mean()),3))
        print(law,seed,'body equals saved',same,'{table: (three hand maps, one natural map)}',out,flush=True)
