import re,statistics as st
from collections import Counter,defaultdict
from math import comb
f=open('/Users/overlord/Projects/AXIOM/results/DING2/hist/fresh.txt').read().splitlines()
print(Counter(l.split()[0] for l in f), 'errors', sum('rror' in l or 'nan' in l for l in f))
S=[];T=[]
for l in f:
    if l.startswith('SWAP'):
        n=re.findall(r'-?\d+\.?\d*',l); d,ds,dw,r,rs,rw,no,m,pv,bm,bv,oth,un,sh=map(float,n); S.append((int(d),int(ds),int(dw),int(r),int(rs),int(rw),no,int(m),pv,int(bm),bv,oth,un,sh))
    if l.startswith('TRANSFER'):
        a=l.split('|'); h=a[0].split(); T.append((int(h[2]),int(h[4]),int(h[7]),list(map(int,a[1].split(':')[1].split()[1:])),list(map(int,a[2].split()[2:])),int(a[3].split()[-1])))
mean=st.mean
def row(n,s): print(n,len(s),'hit',sum(x[7]==x[9] for x in s),'pred %.3f median %.2f min %.2f max %.2f'%(mean(x[8] for x in s),st.median(x[8] for x in s),min(x[8] for x in s),max(x[8] for x in s)),'none %.3f other %.3f untr %.3f shuf %.3f'%tuple(mean(x[i] for x in s) for i in(6,11,12,13)),'max none/untr/shuf',max(x[6] for x in s),max(x[12] for x in s),max(x[13] for x in s))
D=[x for x in S if x[0]!=x[3]];E=[x for x in S if x[0]==x[3]]
row('diff',D);row('same',E)
print([x for x in S if x[7]!=x[9]])
for a in(1,7,11):
    for b in(1,7,11): row((a,b),[x for x in S if x[0]==a and x[3]==b])
k={(x[0],x[1],x[3],x[4]):x[8] for x in S}
g=[abs(v-k[(q[2],q[3],q[0],q[1])]) for q,v in k.items()]; print('mean |A->B - B->A| %.3f'%mean(g), 'mean worse dir %.3f'%mean(min(v,k[(q[2],q[3],q[0],q[1])]) for q,v in k.items()))
W=sum(x[2]==x[5] for x in S); print('same strongest wave pairs',W,'mean %.3f'%mean(x[8] for x in S if x[2]==x[5]))
for nm,cond in(('near',lambda t:t[2]==2*t[0]),('unrelated',lambda t:t[2]!=2*t[0])):
    t=[x for x in T if cond(x)]; print(nm,len(t),'old size: practised median',st.median(x[3][0] for x in t),'scratch',st.median(x[4][0] for x in t),'practised faster',sum(x[3][0]<x[4][0] for x in t),'| best: practised',st.median(min(x[3]) for x in t),'scratch',st.median(min(x[4]) for x in t),'scratch <=',sum(min(x[4])<=min(x[3]) for x in t),'scratch <',sum(min(x[4])<min(x[3]) for x in t))
print('all scratch median old',st.median(x[4][0] for x in T),'best',st.median(min(x[4]) for x in T),'cap',sum(3000 in x[3]+x[4] for x in T))
print('best size index practised',Counter(x[3].index(min(x[3])) for x in T),'scratch',Counter(x[4].index(min(x[4])) for x in T))
inv=lambda a:pow(a,-1,59); fo=lambda x:min(x%59,59-x%59)
print('inv 7',inv(7),'inv 11',inv(11)); 
for mu in(7,11): print(mu,[fo(inv(mu)*w) for w in(3,4,5)])
print('NET',[l for l in f if l.startswith('NET')])
