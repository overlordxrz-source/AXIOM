"""Recount from saved bodies+embeddings with own code, then D, E, margins, gaps, bar, oracle fairness."""
from lib import *
from itertools import combinations
L=[json.loads(l) for l in open(ROOT+'X4b/main/run.jsonl')]; Fi=[r for r in L if r['kind']=='fit']; Em=np.load(ROOT+'X4b/main/embeddings.npz'); OWN=dict(add='sum',neg='neg',sub='diff'); TS=(5401,5402); LW=('sum','neg','diff')
print('bodies',sum(r['kind']=='body' for r in L),'valid',sum(r.get('valid',0) for r in L),'fits',len(Fi))
M={}; OK={}; bad=0; V={}
for r in Fi:
    b=(r['law'],r['body']); M.setdefault(b,None) or M.__setitem__(b,load(B4(*b))); E=torch.tensor(Em[f"{b[0]}_{b[1]}_{r['table']}_{r['target']}_{r['start']}"]); ok=whole(M[b],[E]*3)==table(r['table'],r['target']).reshape(-1)
    f,val,te,un,g=parts(r['target']); k=(r['law'],r['i'],r['table'],r['target'],r['start']); OK[k]=ok; V[k]=r
    bad+=any(abs(ok[ix].mean()-r[n])>1e-6 for ix,n in ((un,'unmirrored'),(te,'held'),(val,'val'),(f,'fit')))
print('mismatches',bad)
U={k:V[k]['unmirrored'] for k in V}; best=lambda l,i,t,s:max(range(3),key=lambda j:(V[l,i,t,s,j]['val'],-j))
B={(t,l):np.array([np.mean([U[l,i,t,s,best(l,i,t,s)] for s in TS]) for i in range(8)]) for t in OWN for l in LW}
for t in OWN: print(t,{l:round(B[t,l].mean(),4) for l in LW},'gap',round(B[t,OWN[t]].mean()-max(B[t,l].mean() for l in LW if l!=OWN[t]),3),'worst own - best other',round(B[t,OWN[t]].min()-max(B[t,l].max() for l in LW if l!=OWN[t]),3))
print('isotope: max val',max(r['val'] for r in Fi if r['table']=='isotope'),'mean held',np.mean([r['held'] for r in Fi if r['table']=='isotope']))
ev=lambda k:max(v for s,v in V[k]['curve'] if s<=500); acc=lambda tries:max(tries,key=ev)
pb=[];po=[];p3=[]
from itertools import product
for t in OWN:
    pb.append(np.mean([U[acc([(l,i,t,s,j) for l in LW for j in range(3)])] for i in range(8) for s in TS]))
    po.append(np.mean([U[acc([(OWN[t],i,t,s,j) for i in q for j in range(3)])] for q in((0,1,2),(3,4,5)) for s in TS]))
    p3.append(np.mean([U[acc([(OWN[t],i,t,s,j) for j in range(3)])] for i in range(8) for s in TS]))
print('mixed',np.round(pb,3),np.mean(pb),'oracle 9 matching tries, bodies 0-5',np.round(po,3),np.mean(po),'matching body alone, its 3 tries',np.round(p3,3),np.mean(p3))
a6=[np.mean([U[acc([(OWN[t],i,t,s,j) for i in q for j in range(3)])] for q in combinations(range(8),3) for s in TS]) for t in OWN]; print('oracle over all 56 triples',np.round(a6,3),np.mean(a6))
g=np.array([[max(ev((l,i,t,s,j)) for j in range(3)) for l in LW] for t in OWN for i in range(8) for s in TS]).reshape(3,16,3)
for n,t in enumerate(OWN):
    o=LW.index(OWN[t]); w=np.delete(g[n],o,1); print('early val by table',t,'matching min/med',g[n][:,o].min().round(3),np.median(g[n][:,o]).round(3),'wrong max',w.max().round(3),'per-relabeling matching min',[g[n][k::2,o].min().round(3) for k in (0,1)])
print('wrong-law single fits max val (final)',max(V[k]['val'] for k in V if k[2] in OWN and k[0]!=OWN[k[2]]),'wrong chosen mean by table',{t:[round(B[t,l].max(),3) for l in LW if l!=OWN[t]] for t in OWN})
print('--- E conjugates')
for t in OWN:
    for s in TS:
        f,val,te,un,G0=parts(s); T=table(t,s); fs=np.zeros((N,N),bool); fs.reshape(-1)[f]=True
        x,y=un//N,un%N; z=T[x,y]
        conj=dict(add=[],neg=[(x,z,y),(z,x,y),(y,z,x),(z,y,x)],sub=[(x,z,y)])[t]
        for a,b,c in conj: assert (T[a,b]==c).all()
        if not conj: continue
        cg=np.any([G0[a,b] for a,b,c in conj],0); cf=np.any([fs[a,b] for a,b,c in conj],0)
        R=lambda l:(np.mean([OK[l,i,t,s,j][un][cf].mean() for i in range(8) for j in [best(l,i,t,s)]]),np.mean([OK[l,i,t,s,j][un][~cg].mean() for i in range(8) for j in [best(l,i,t,s)]]))
        print(t,s,'scored',len(un),'share with a conjugate given %.3f in fit part %.3f'%(cg.mean(),cf.mean()),{l:'conj in fit %.3f / none given %.3f'%R(l) for l in LW})
print('--- D rule')
def rule(T,g):
    x,y=np.nonzero(g); z=T[x,y]; q=lambda a,b,c:(np.sum(g[a,b]),np.sum(g[a,b]&(T[a,b]==c)))
    nd=x!=y; n1,h1=q(x[nd],y[nd],z[nd]) if 0 else (np.sum(g[y,x]&nd),np.sum(g[y,x]&nd&(T[y,x]==z))); n2,h2=q(x,z,y); com=h1/n1>.5; inv=h2/n2>.5
    return ('neg' if inv else 'sum') if com else ('diff' if inv else 'none'),n1,n2
for t in ('add','neg','sub','isotope'):
    print(t,[rule(table(t,s),parts(s)[4]) for s in TS],'200 fresh seeds right',np.mean([rule(table(t,s),parts(s)[4])[0]==dict(OWN,isotope='none')[t] for s in range(7000,7200)]))
def small(T,g,k,r): h=np.zeros(N*N,bool); h[r.choice(np.nonzero(g.reshape(-1))[0],k,False)]=True; return rule(T,h.reshape(N,N))[0]
import warnings; warnings.filterwarnings('ignore')
for k in (50,100,200,400): print('rule with only',k,'known entries',{t:np.mean([small(table(t,s),parts(s)[4],k,np.random.default_rng(s))==dict(OWN,isotope='none')[t] for s in range(7000,7200)]) for t in ('add','neg','sub','isotope')})
print('--- exact tied solutions: f affine k*x+c mod 48, fraction of table satisfied, best over k,c and all three laws (k coprime)')
from math import gcd
la=dict(sum=lambda a,b:(a+b)%N,neg=lambda a,b:-(a+b)%N,diff=lambda a,b:(a-b)%N)
for l in la: print(l,{t:max(float((la[l](*np.meshgrid((k*I+c)%N,(k*I+c)%N,indexing='ij'))==((k*raw(t,0)+c)%N)).mean()) for k in range(N) if gcd(k,N)==1 for c in range(N)) for t in OWN})
