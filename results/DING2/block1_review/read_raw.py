import re,glob,itertools,math
R={}
for f in sorted(glob.glob('results/DING2/block1/s*.txt')):
    for l in open(f):
        p=[x.strip() for x in l.split('|')]; h=p[0].split(); d={'right':float(p[1].split()[1]),'state':{x.split(':')[0]:float(x.split(':')[1]) for x in p[2].split()[1:]}}
        for x in p[3:]:
            y=x.split()
            if y[1]=='table': d[y[0],'table']=float(y[2])
            else: d[y[0],y[2]]=(None if y[4]=='None' else int(y[4]),float(y[6]))
        assert (h[1],h[3]) not in R; R[h[1],h[3]]=d
print('lines',len(R),'min share of own block',min(R[k]['state'][k[0]] for k in R))
G={b:[R[k] for k in sorted(R) if k[0]==b and R[k]['right']>=.95] for b in '345'}
for b in '345':
    print(b,'solved',len(G[b]),'tables',min(min(d['5pt','table'],d['6pt','table']) for d in G[b]))
    for t in('5pt','6pt'):
        for s in('0.001','0.003'): v=[d[t,s] for d in G[b]]; print('  ',t,s,sum(x[0] is not None for x in v),'of',len(v),sorted(x[0] for x in v if x[0]),'ends of the others',sorted(x[1] for x in v if not x[0]))
def rank(x,y):   # full enumeration
    z=x+y; r=[sum(b<a for b in z)+(sum(b==a for b in z)+1)/2 for a in z]; t=sum(r[:len(x)]); n=c=0
    for S in itertools.combinations(range(len(z)),len(x)): n+=1; c+=sum(r[i] for i in S)<=t+1e-9
    return c,n,c/n
v=lambda b,t:[d[t,'0.001'][0] or 3001 for d in G[b]]
print('B1a',rank(v('4','5pt'),v('3','5pt'))); print('B1b (unregistered look)',rank(v('4','5pt'),v('5','5pt'))); print('B2 (unregistered look)',rank(v('5','6pt'),v('4','6pt')))
C=math.comb; print('block 3 v 5 solved, one-sided Fisher',sum(C(12,k)*C(12,15-k) for k in range(12,13))/C(24,15))
unsolved=[(k,R[k]['right'],R[k]['5pt','0.001'],R[k]['6pt','0.001']) for k in sorted(R) if R[k]['right']<.95]; print('unsolved',*unsolved,sep='\n  ')
