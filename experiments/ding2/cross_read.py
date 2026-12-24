"""python3 cross_read.py FOLDER CAP : shares of the variance of log2(jump) for network, question set, both together (interaction), luck. Balanced table; misses at the cap."""
import re,sys,glob,random,statistics as S
from math import log2
CAP=float(sys.argv[2]); D={}
for f in glob.glob(sys.argv[1]+'/*.txt'):
    for l in open(f):
        m=re.match(r'CELL state (\d+) split (\d+) luck (\d+) .*jump (\S+)',l)
        if m: D[int(m[1]),int(m[2]),int(m[3])]=log2(CAP if m[4]=='none' else max(50,int(m[4])))
A=sorted({k[0] for k in D}); B=sorted({k[1] for k in D}); C=sorted({k[2] for k in D}); a,b,c=map(len,(A,B,C)); assert len(D)==a*b*c,(len(D),a,b,c)
def shares(D):
    g=S.mean(D.values()); ra={i:S.mean(D[i,j,k] for j in B for k in C) for i in A}; rb={j:S.mean(D[i,j,k] for i in A for k in C) for j in B}; ce={(i,j):S.mean(D[i,j,k] for k in C) for i in A for j in B}
    msa=b*c*sum((x-g)**2 for x in ra.values())/(a-1); msb=a*c*sum((x-g)**2 for x in rb.values())/(b-1); msi=c*sum((ce[i,j]-ra[i]-rb[j]+g)**2 for i in A for j in B)/((a-1)*(b-1)); mse=sum((D[i,j,k]-ce[i,j])**2 for i in A for j in B for k in C)/(a*b*(c-1)) if c>1 else 0
    vi=(msi-mse)/c if c>1 else msi; va=(msa-msi)/(b*c); vb=(msb-msi)/(a*c); return (va,vb,vi,mse),ra,rb
v,ra,rb=shares(D); p=[max(0,x) for x in v]; t=sum(p); print(f'networks {a} question sets {b} lucks {c} misses',sum(x>=log2(CAP) for x in D.values()),'| median jump %.0f'%2**S.median(D.values()))
print('shares: network %.2f question set %.2f pairing%s %.2f luck %.2f | total sd %.2f (log2)'%(p[0]/t,p[1]/t,' (with luck)' if c==1 else '',p[2]/t,p[3]/t,t**.5))
rnd=random.Random(1); n=0; N=2000
for _ in range(N):   # shuffle networks inside each question set
    E={}
    for j in B:
        q=A[:]; rnd.shuffle(q)
        for i,z in zip(A,q):
            for k in C: E[i,j,k]=D[z,j,k]
    n+=shares(E)[0][0]>=v[0]
print('network share under shuffling: p = %.4f'%((n+1)/(N+1)))
print('networks:',{i:round(2**x) for i,x in ra.items()}); print('question sets:',{j:round(2**x) for j,x in rb.items()})
