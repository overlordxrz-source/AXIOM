import glob,statistics as S
from math import comb
from collections import defaultdict
R=defaultdict(dict); bill={}; n=0
for f in sorted(glob.glob('results/DING2/depth/reg/s*.txt')):
    for l in open(f):
        c=[x.strip() for x in l.split('|')]; n+=1
        sd=int(c[1].split()[1]); assert f.endswith('s%d.txt'%sd)
        key=(c[0],c[4].split()[1],int(c[5].split()[1]),int(c[6].split()[1]),int(c[7].split()[1]),c[2],c[3])
        acc=[float(x) for x in c[8].split()[1:]]; same=float(c[9].split()[-1]); w=c[10].split(); oth=float(w[6]); ch=float(w[8].strip(')'))
        b=c[11].split(); assert sd not in R[key]; R[key][sd]=(acc,same,oth,ch,[float(x) for x in c[12].split()[5:]]); bill[key]=(int(b[3].strip(',')),b[5])
print(n,'lines',len(R),'arms',set(tuple(sorted(v)) for v in R.values()))
for k,v in R.items():
    x=[v[s][0][-1] for s in sorted(v)]
    print(k,'\n   med4 %.4f min %.3f max %.3f solved %d med3 %.3f same %.3f other %.3f chance %.3f'%(S.median(x),min(x),max(x),sum(y>=.95 for y in x),S.median(z[0][1] for z in v.values()),*(S.median(z[i] for z in v.values()) for i in (1,2,3))),bill[k],x)
A={(k[0],k[1],k[2],k[3],k[4]):v for k,v in R.items()}
R3=A['a5','rec',3,256,15000];W1=A['a5','rec',1,768,15000];F3=A['a5','ff',3,256,15000];O3=A['a5','once',3,256,15000];L1=A['a5','rec',1,256,45000]
for nm,a,b in (('D1',R3,W1),('D2',O3,W1),('D3',F3,W1),('D4',R3,L1),('R3vF3',R3,F3),('O3vR3',O3,R3)):
    d=[a[s][0][-1]-b[s][0][-1] for s in range(101,111)]; w=sum(x>0 for x in d); m=sum(x!=0 for x in d); print(nm,w,m,'p=%.5f'%(sum(comb(m,i) for i in range(w,m+1))/2**m))
print('W1 last two curve points',[W1[s][4][-2:] for s in range(101,111)])
print('mean same-after-shuffle R1 pooled other/chance', )
