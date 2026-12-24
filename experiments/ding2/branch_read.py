"""python3 branch_read.py FILES : share of the variance of log2(jump update) that lies between trunks (one-way intraclass), misses at the cap; visible state at U against the trunk mean."""
import re,sys,statistics as S
from math import log2
CAP=8000
def rk(v):
    o=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v); i=0
    while i<len(v):
        j=i
        while j+1<len(v) and v[o[j+1]]==v[o[i]]: j+=1
        for z in range(i,j+1): r[o[z]]=(i+j)/2
        i=j+1
    return r
D={};V={};gone=0
for f in sys.argv[1:]:
    for l in open(f):
        if 'already' in l: gone+=1; continue
        m=re.match(r'TRUNK (\d+) U (\d+) branch \d+ unseen (\S+) heldloss (\S+) margin (\S+) trainloss (\S+) norm (\S+) \| jump (\S+)',l)
        if m: D.setdefault(int(m[1]),[]).append(log2(CAP if m[8]=='none' else max(50,int(m[8])))); V[int(m[1])]=list(map(float,m.group(3,4,5,6,7)))
T=sorted(D); k=min(map(len,D.values())); n=len(T); M=[S.mean(D[t][:k]) for t in T]; msb=k*S.variance(M); msw=S.mean(S.variance(D[t][:k]) for t in T)
icc=(msb-msw)/(msb+(k-1)*msw)
for t in T: print('trunk',t,[round(2**x) for x in D[t]],'visible: unseen %.3f held loss %.2f margin %.2f train loss %.3f norm %.1f'%tuple(V[t]))
print(f'trunks {n} copies {k} already jumped {gone} | between-trunk share {icc:.2f} | spread between trunk means {S.stdev(M):.2f}, inside a trunk {msw**.5:.2f} (log2)')
if n>3: print('rank correlation of visible state with trunk mean:',{a:round(S.correlation(rk([V[t][i] for t in T]),rk(M)),2) for i,a in enumerate(('unseen','heldloss','margin','trainloss','norm')) if len({V[t][i] for t in T})>1})
