"""Reader for CROSS1. python3 cross1_read.py FOLDER   or   --selftest
Files p{0,1}/s*_l*.txt . Outcome log2(update of the jump), misses at the cap 8000."""
import re,sys,glob,random,statistics as S
from math import log2
CAP=8000
VIS=('heldloss0','margin0','trainloss0','norm0','pupdates')
def load(d):
    D={};V={}
    for f in sorted(glob.glob(d+'/*.txt')):
        for l in open(f):
            if not l.startswith('CELL'): print('NOT A RESULT LINE:',f,l[:120]); continue
            w=l.replace('|',' ').split(); q=dict(zip(w[1::2],w[2::2])); i,j,k=int(q['state']),int(q['split']),int(q['luck'])
            D[i,j,k]=log2(CAP if q['jump']=='none' else max(50,int(q['jump']))); V.setdefault(i,[]).append([float(q[a]) for a in VIS]+[float(q['plow'])])
    return D,{i:[S.mean(c) for c in zip(*v)] for i,v in V.items()}
def shares(D,A,B,C):
    a,b,c=len(A),len(B),len(C); T=[[[D[i,j,k] for k in C] for j in B] for i in A]
    ce=[[sum(x)/c for x in r] for r in T]; ra=[sum(r)/b for r in ce]; rb=[sum(ce[i][j] for i in range(a))/a for j in range(b)]; g=sum(ra)/a
    msa=b*c*sum((x-g)**2 for x in ra)/(a-1); msb=a*c*sum((x-g)**2 for x in rb)/(b-1)
    msi=c*sum((ce[i][j]-ra[i]-rb[j]+g)**2 for i in range(a) for j in range(b))/((a-1)*(b-1)); mse=sum((x-ce[i][j])**2 for i in range(a) for j in range(b) for x in T[i][j])/(a*b*(c-1))
    v=[max(0,(msa-msi)/(b*c)),max(0,(msb-msi)/(a*c)),max(0,(msi-mse)/c),mse]; t=sum(v) or 1e-12
    return [x/t for x in v]+[t**.5]
def boot(D,A,B,C,N=2000,seed=1):
    r=random.Random(seed); o=sorted(shares(D,[r.choice(A) for _ in A],B,C)[0] for _ in range(N)); return o[int(.05*N)],o[int(.95*N)]
def rk(v):
    o=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v); i=0
    while i<len(v):
        j=i
        while j+1<len(v) and v[o[j+1]]==v[o[i]]: j+=1
        for z in range(i,j+1): r[o[z]]=(i+j)/2
        i=j+1
    return r
def rho(a,b): return S.correlation(rk(a),rk(b)) if len(set(a))>1 and len(set(b))>1 else 0.
def report(D,name):
    A=sorted({k[0] for k in D}); B=sorted({k[1] for k in D}); C=sorted({k[2] for k in D}); assert len(D)==len(A)*len(B)*len(C),(name,len(D),len(A),len(B),len(C))
    s=shares(D,A,B,C); lo,hi=boot(D,A,B,C); miss=sum(x>=log2(CAP) for x in D.values())
    print(f'{name}: networks {len(A)} sets {len(B)} lucks {len(C)} misses {miss} of {len(D)} median jump {2**S.median(D.values()):.0f}')
    print('  shares: network %.2f [90%% %.2f, %.2f] question set %.2f pairing %.2f luck %.2f | sd %.2f'%(s[0],lo,hi,s[1],s[2],s[3],s[4]))
    N=[i for i in A if all(D[i,j,k]<log2(CAP) for j in B for k in C)]
    if len(N)>4: print('  only networks without a miss (%d): network share %.2f'%(len(N),shares(D,N,B,C)[0]))
    F={k:float(x>log2(2500)) for k,x in D.items()}
    if len(set(F.values()))>1: print('  fast or slow (cut 2,500): network share %.2f, slow %.2f'%(shares(F,A,B,C)[0],S.mean(F.values())))
    return {i:S.mean(D[i,j,k] for j in B for k in C) for i in A},s[0],lo
def self():
    r=random.Random(5)
    for sn,name in((1.3,'made data, true network share about .85'),(0.,'made data, true network share 0')):
        D={}
        for i in range(24):
            u=r.gauss(0,sn)
            for j in range(3):
                p=r.gauss(0,.35)
                for k in(0,1): D[i,j,k]=10+u+p+r.gauss(0,.4)
        report(D,name)
if __name__=='__main__':
    if sys.argv[1]=='--selftest': self(); sys.exit()
    d=sys.argv[1]; P,VP=load(d+'/p1'); Q,VQ=load(d+'/p0'); mp,sp,lp=report(P,'with practice'); mq,sq,lq=report(Q,'without practice')
    A=sorted(mp); assert A==sorted(mq); x=[mp[i] for i in A]; y=[mq[i] for i in A]; print('least accuracy at the end of practice, over all networks: %.3f'%min(v[-1] for v in VP.values()))
    r=random.Random(3); b=sorted(rho([x[i] for i in q],[y[i] for i in q]) for q in([r.randrange(len(A)) for _ in A] for _ in range(4000))); print('order of the networks, with against without practice: rank correlation %.2f [90%% %.2f, %.2f]'%(rho(x,y),b[200],b[3800]))
    d_=[a-c for a,c in zip(x,y)]; print('practice changes the jump by a factor %.2f (geometric mean), earlier in %d of %d networks'%(2**S.mean(d_),sum(z<0 for z in d_),len(A)))
    for nm,m,V in(('with practice',mp,VP),('without practice',mq,VQ)):
        c=[rho([V[i][z] for i in A],[m[i] for i in A]) for z in range(5)]; t=sorted(max(abs(rho([V[i][z] for i in A],s)) for z in range(5)) for s in(r.sample([m[i] for i in A],len(A)) for _ in range(1000)))
        print('visible at the start,',nm,{a:round(q,2) for a,q in zip(VIS,c)},'| largest by chance (95%%) %.2f'%t[950])
    print('| network | with | without |'); [print('|',i,'|',round(2**mp[i]),'|',round(2**mq[i]),'|') for i in A]
