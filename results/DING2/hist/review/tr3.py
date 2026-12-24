from tr import *
from math import comb
t0=time.time(); X=[prac(s) for s in range(305,325)]; cap=1500; print('fresh starts 305-324; practice cost median',st.median(x[4] for x in X),'min',min(x[4] for x in X))
A={'scratch':[(.003,0,1.5),(.006,0,1.5),(.01,0,1),(.01,.1,1),(.001,.1,1)],'wiped':[(.015,.1,.6),(.01,0,.6),(.003,.1,1),(.001,.1,1)],'kept':[(.001,.1,1)]}
Z={}
for a,l in A.items():
    for s in l:
        Z[a,s]=r=[run(x[0] if a=='scratch' else x[1],x[2] if a=='kept' else None,x[3],2,*s,cap) for x in X]; print(a,'size,decay,scale',s,'median',st.median(r),'range',min(r),max(r),'cap',sum(v>cap for v in r),flush=True)
def cmp(n,a,b):
    w=sum(x<y for x,y in zip(a,b)); l=sum(x>y for x,y in zip(a,b)); n_=w+l; pv=min(1,2*sum(comb(n_,i) for i in range(max(w,l),n_+1))/2**n_); print(n,'practised faster',w,'slower',l,'sign test p %.4f'%pv)
cmp('chosen on 301-304: practised',Z['wiped',(.015,.1,.6)],Z['scratch',(.003,0,1.5)])
cmp('second choice of scratch: practised',Z['wiped',(.015,.1,.6)],Z['scratch',(.006,0,1.5)])
cmp('old settings: practised',Z['wiped',(.001,.1,1)],Z['scratch',(.001,.1,1)])
mp=[min(Z[k][i] for k in Z if k[0]=='wiped') for i in range(20)]; ms=[min(Z[k][i] for k in Z if k[0]=='scratch') for i in range(20)]
print('best afterwards per start: practised',st.median(mp),'scratch',st.median(ms)); cmp('best afterwards: practised',mp,ms)
for m2,n in ((58,'steps of -1: same circle, none of the answers seen in practice'),(3,'steps of 3'),(14,'steps of 14')):
    r=[run(x[1],None,x[3],m2,.001,.1,1,3000) for x in X[:12]]; q=[run(x[0],None,x[3],m2,.001,.1,1,3000) for x in X[:12]]; print(n,'old settings: practised median',st.median(r),'scratch',st.median(q),'faster',sum(a<b for a,b in zip(r,q)),'of 12',flush=True)
print('sec %.0f'%(time.time()-t0))
