"""X4b recount: re-run saved bodies on saved embeddings, rebuild tables and splits here, rescore with separate code. Post hoc lines labelled."""
import json, itertools, numpy as np, torch
from experiments import x2_groups as G, x2_run as X
R=[json.loads(l) for l in open('results/X4b/main/run.jsonl')]; F=[r for r in R if r['kind']=='fit']; E=np.load('results/X4b/main/embeddings.npz'); N=48; I=np.arange(N)
RAW=dict(add=np.add.outer(I,I)%N,neg=-np.add.outer(I,I)%N,sub=np.subtract.outer(I,I)%N); RAW['isotope']=X.isotope(RAW['add'],np.random.default_rng(5401+77),False)
OWN=dict(add='sum',neg='neg',sub='diff')
def tab(t,s):
    p=np.random.default_rng(s*10+list(RAW).index(t)).permutation(N); T=np.zeros((N,N),int); T[np.ix_(p,p)]=p[RAW[t]]; return T
def given(s): i=np.random.default_rng(s+1).permutation(N*N); g=np.zeros(N*N,bool); g[i[:int(.4*N*N)]]=True; return g.reshape(N,N)
x,y=np.divmod(np.arange(N*N),N); bodies={}; bad=0; U={}; V={}
for r in F:
    b=(r['law'],r['body'])
    if b not in bodies: m=G.Net(N); m.load_state_dict(torch.load(f'results/X4b/main/body_{b[0]}_{b[1]}.pt')); bodies[b]=m.eval()
    with torch.no_grad(): p=bodies[b](torch.tensor(x),torch.tensor(y),torch.tensor(E[f"{b[0]}_{b[1]}_{r['table']}_{r['target']}_{r['start']}"])).argmax(1).numpy().reshape(N,N)
    g=given(r['target']); a=(p==tab(r['table'],r['target'])); k=(r['law'],r['i'],r['table'],r['target'],r['start'])
    U[k]=a[~g&~g.T].mean(); bad+=abs(U[k]-r['unmirrored'])>1e-6 or abs(a[~g].mean()-r['held'])>1e-6; V[k]=r
print('fits',len(F),'mismatches with log',bad)
L=('sum','neg','diff'); TS=(5401,5402)
def best(l,i,t,s): return U[(l,i,t,s,max(range(3),key=lambda j:V[l,i,t,s,j]['val']))]
B={(t,l):np.array([np.mean([best(l,i,t,s) for s in TS]) for i in range(8)]) for t in OWN for l in L}
for k,v in B.items(): print('body mean',k,round(v.mean(),3),'range',round(v.min(),3),round(v.max(),3))
def perm(a,b): v=np.r_[a,b]; return np.mean([v[list(c)].sum()>=a.sum()-1e-12 for c in itertools.combinations(range(16),8)])
for t in OWN: print(t,'p',{l:float('%.2g'%perm(B[t,OWN[t]],B[t,l])) for l in L if l!=OWN[t]})
ev=lambda k,c=500:max(v for q,v in V[k]['curve'] if q<=c)
def mix(c,starts=range(3),comb=None):
    ok=[];res=[];mar=[]
    for t in OWN:
        for s in TS:
            for q in (comb or [(i,i,i) for i in range(8)]):
                for js in ([(j,) for j in range(3)] if starts==1 else [tuple(range(3))]):
                    K=[(l,q[n],t,s,j) for n,l in enumerate(L) for j in js]; w=max(K,key=lambda k:ev(k,c)); ok.append(w[0]==OWN[t]); res.append(U[w])
                    mar.append(max(ev(k,c) for k in K if k[0]==OWN[t])-max(ev(k,c) for k in K if k[0]!=OWN[t]))
    return len(ok),round(np.mean(ok),3),round(np.mean(res),3),round(min(mar),3)
print('registered choice: n, right, accuracy, smallest margin',mix(500))
print('post hoc, all 512 cross-set combinations',mix(500,comb=list(itertools.product(range(8),repeat=3))))
print('post hoc, one start per body',mix(500,1)); print('post hoc, three starts, step 250 only',mix(250)); print('post hoc, one start, step 250 only',mix(250,1))
f={t:[U[k] for k in U if k[2]==t and k[0]==OWN[t]] for t in OWN}; print('single matching fits >=.9:',{t:(sum(np.array(v)>=.9),len(v)) for t,v in f.items()},'mean',{t:round(np.mean(v),3) for t,v in f.items()})
off=[U[k] for k in U if k[2] in OWN and k[0]!=OWN[k[2]]]; print('wrong-law fits max',round(max(off),3),'n',len(off))
print('post hoc bar: best of nine early validation, matching-law tries per table/set vs wrong-law tries vs isotope')
ow=[max(ev((OWN[t],i,t,s,j)) for j in range(3)) for t in OWN for i in range(8) for s in TS]; wr=[max(ev((l,i,t,s,j)) for l in L if l!=OWN[t] for j in range(3)) for t in OWN for i in range(8) for s in TS]; iso=[max(ev((l,i,'isotope',5401,j)) for l in L for j in range(3)) for i in range(8)]
for n,v in (('matching',ow),('wrong laws',wr),('isotope',iso)): print('  ',n,'min %.3f median %.3f max %.3f'%(min(v),np.median(v),max(v)))
mx=[max(((l,i,t,s,j) for l in L for j in range(3)),key=ev) for t in OWN for i in range(8) for s in TS]; print('post hoc, final validation vs accuracy of choices: below .9 final val',sum(V[k]['val']<.9 for k in mx),'of 48; corr %.3f'%np.corrcoef([V[k]['val'] for k in mx],[U[k] for k in mx])[0,1])
full=[max(((l,i,t,s,j) for l in L for j in range(3)),key=lambda k:V[k]['val']) for t in OWN for i in range(8) for s in TS]; print('post hoc, run all nine to the end: accuracy %.3f right %d/48'%(np.mean([U[k] for k in full]),sum(k[0]==OWN[k[2]] for k in full)),{t:round(np.mean([U[k] for k in full if k[2]==t]),3) for t in OWN},'steps %.0f'%np.mean([sum(V[l,i,t,s,j]['ran'] for l in L for j in range(3)) for t in OWN for i in range(8) for s in TS]))
q=[r for r in F if OWN.get(r['table'])==r['law'] and r['law']!='diff']; print('Q7 misses:'); [print('  ',r['law'],r['body'],r['target'],r['start'],'freq',r['freq'],'share %.2f val %.3f unm %.3f'%(r['share'],r['val'],r['unmirrored'])) for r in q if r['share']>=.5 and np.gcd(r['freq'],N)==1 and r['unmirrored']<.9]
print('sum/neg own fits >=.9 not meeting the frequency condition',sum(r['unmirrored']>=.9 for r in q if not(r['share']>=.5 and np.gcd(r['freq'],N)==1)))
A=RAW['isotope']; rows=lambda T:len({tuple((T[i]-T[0])%N) for i in range(N)}); print('source steps by law',{l:sum(r['ran'] for r in R if r['kind']=='body' and r['law']==l) for l in L},'mean per three-law set %.0f'%(sum(r['ran'] for r in R if r['kind']=='body')/8))
ts=[r['t'] for r in R]; print('wall seconds: whole run',ts[-1],'bodies (log gap before each body line, includes competence check)',sum(R[n]['t']-R[n-1]['t'] for n in range(1,len(R)) if R[n]['kind']=='body'))
def isotopic(T):
    """Principal isotope of T at (0,0): relabel rows by T[x,0], columns by T[0,y]. T is isotopic to Z_48 iff this loop is a cyclic group."""
    r=np.argsort(T[:,0]); c=np.argsort(T[0]); P=T[np.ix_(r,c)]; e=T[0,0]; ass=all((P[P[a]]==P[a][P]).all() for a in range(N))
    def order(g):
        k,v=1,g
        while v!=e: v=P[v,g]; k+=1
        return k
    return bool(ass) and max(order(g) for g in range(N))==N if ass else False
print('isotopic to Z48:',{t:isotopic(T) for t,T in RAW.items()},'control D24:',isotopic(X.tables(5401)['D24']) if 'D24' in X.tables(5401) else 'absent')
