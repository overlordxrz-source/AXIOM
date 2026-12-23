"""reviewer's own replay. core.py FIELD B ENGINE.gz OUT.npz ARMSET [opts]"""
import sys, re, gzip, time, numpy as np, scipy.sparse as sp
ROOT='/Users/overlord/Projects/AXIOM/'; Z=np.load(ROOT+'results/X18/record.npz')
S,Sp,D,Dp,fam,copy,mod=[Z[k] for k in ('S','Sp','D','Dp','fam','copy','mod')]
G=int(sys.argv[1]); B=int(sys.argv[2]); eng=sys.argv[3]; outf=sys.argv[4]; armset=sys.argv[5]; opt=sys.argv[6:] 
names=[l.rstrip('\n') for l in open('/private/tmp/claude-501/s/973041216138/scratchpad/loop3/names.txt')]
PRE={'theirs':r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)','strict':r'^$','noLean':r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal)','wide':r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*|.*\.inst[A-Z]\w*|inst[A-Z]\w*)'}
filt=next((o[5:] for o in opt if o.startswith('filt=')),'theirs'); own=re.compile(PRE[filt]); DROPLATEFREE='droplate' in opt
need_=lambda i: D[Dp[i]:Dp[i+1]]
proofs={}; free=set(); tried=set(); latefree=set()
for l in gzip.open(eng,'rt'):
    u=l.rstrip('\n').split('\t'); i,k,e=u[0].split(':'); i=int(i)
    if fam[i]!=G: continue
    tried.add(i)
    if u[1]!='1': continue
    if k=='none': latefree.add(i)
    if len(u)<6 or u[3]!='kernel': continue
    if any(x and not own.match(x) for x in u[5].split(',')): continue
    if k=='none': free.add(i); continue
    loc={names[j]:j for j in need_(i).tolist()}; us={loc[x] for x in u[4].split(',') if x in loc}
    proofs.setdefault(i,[]).append(frozenset(us) if us else frozenset(need_(i).tolist()))
if DROPLATEFREE: free|=latefree
for i in proofs: proofs[i]=sorted(dict.fromkeys(proofs[i]),key=len)
T=sorted(tried); q=[i for i in T if Dp[i+1]-Dp[i]>=2 and not copy[i] and i not in free]; Q=set(q); th=len(q)//3; c1,c2=q[th],q[2*th]; top=T[-1]+1
print(f'field {G} B {B} filt {filt}: tried {len(T)} free {len(free)} (closed late without facts {len(latefree-free)}) provable {len(proofs)} scored {len(q)} closable {len(Q&set(proofs))}',flush=True)
A=sp.csr_matrix((np.ones(Sp[top]),S[:Sp[top]],Sp[:top+1]),shape=(top,S.max()+1)); AT=A.tocsc(); AT.sort_indices(); nS=A.shape[1]
len_=np.diff(Sp)[:top].astype(float)
def topk(v,k,tie=None):
    if tie is not None: v=v+1e-7*tie
    k=min(k,len(v)); o=np.argpartition(-v,k-1)[:k] if k<len(v) else np.arange(len(v)); return o[np.argsort(-v[o],kind='stable')]
def fill(orders,pat,B,i,mode='skip'):
    inb={}; pt={k:0 for k in pat}; t=0; lim=min(B,i)
    if mode=='block':   # quota: S first its share, then the others
        n=len(pat); 
        for k in dict.fromkeys(pat):
            want=len(inb)+B*pat.count(k)//n
            for x in orders[k]:
                if len(inb)>=min(want,lim): break
                inb[int(x)]=1
        for x in orders['S']:
            if len(inb)>=lim: break
            inb[int(x)]=1
        return inb
    while len(inb)<lim and any(pt[k]<len(orders[k]) for k in pt):
        k=pat[t%len(pat)]; t+=1; o=orders[k]
        if mode=='uses':
            if pt[k]<len(o): inb[int(o[pt[k]])]=1; pt[k]+=1
            continue
        while pt[k]<len(o) and int(o[pt[k]]) in inb: pt[k]+=1
        if pt[k]<len(o): inb[int(o[pt[k]])]=1
    return inb
class Mem:
    def __init__(s): s.ids=[]; s.p={}; s.cnt=np.zeros(top); s.last=np.full(top,-1.)
    def add(s,i,p): p=list(p); s.ids.append(i); s.p[i]=p; s.cnt[p]+=1; s.last[p]=i
    def cut(s,n):
        m=Mem()
        for j in (s.ids[-n:] if n else []): m.add(j,s.p[j])
        return m
def Cscore(m,i):
    cn=m.cnt[:i]; la=m.last[:i]; r=np.where(la>=0,1/(1+i-la),0); return .5*cn/max(cn.sum(),1)+.5*r/max(r.sum(),1e-12)
def Lscore(m,i,sim,nn=100,deal=None):
    ls=np.zeros(i)
    if m.ids:
        ids=np.array(m.ids); v=sim[ids]; o=np.argsort(-v,kind='stable')[:nn]; src=ids if deal is None else deal.permutation(ids)
        for j,w in zip(src[o],v[o]):
            if w>0: ls[m.p[int(j)]]+=w
    return ls
# arm: dict(pat, S=resemblance name, mem=own|none|all|first1|first2|latest, X letters, mode)
def arm(pat='S',S='sim',mem='own',mode='skip',L='sim',tie='C',left='C'): return dict(pat=pat,S=S,mem=mem,mode=mode,L=L,tie=tie,left=left)
SETS={}
SETS['base']={'none':arm(mem='none'),'links':arm('SSSL'),'counts':arm('SSSC'),'dummy':arm('SSSX'),'first1':arm('SSSL',mem='first1'),'first2':arm('SSSL',mem='first2'),'latest':arm('SSSL',mem='latest'),'links-all':arm('SSSL',mem='all')}
SETS['shares']={'SL7:1':arm('SSSSSSSL'),'SL5:1':arm('SSSSSL'),'SL4:1':arm('SSSSL'),'SL2:1':arm('SSL'),'SL3:2':arm('SSLSL'),'SL1:1':arm('SL'),'SL1:3':arm('SLLL'),'SCL111':arm('SCL'),'SCL211':arm('SCSL'),'SC1:1':arm('SC')}
SETS['fill']={'links uses':arm('SSSL',mode='uses'),'counts uses':arm('SSSC',mode='uses'),'dummy uses':arm('SSSX',mode='uses'),'links block':arm('SSSL',mode='block'),'counts block':arm('SSSC',mode='block'),'links Lfirst':arm('LSSS'),'links leftS':arm('SSSL',left='S'),'links notie':arm('SSSL',tie='0')}
RES=['near tie','cos now','contain','bm','raw','half','nbr']
SETS['resem']={f'none {r}':arm(S=r,mem='none') for r in RES}
SETS['nomem']={'S:N':arm('SSSN',mem='none'),'S:M':arm('SSSM',mem='none'),'S:nbr':arm('SSSK',mem='none'),'S:contain':arm('SSSH',mem='none'),'S:raw':arm('SSSW',mem='none'),'S:N 1:1':arm('SN',mem='none'),'S:M 1:1':arm('SM',mem='none')}
SETS['own4']={'none':arm(mem='none'),'counts':arm('SC'),'links':arm('SCL'),'dummy':arm('SCX'),'counts-all':arm('SC',mem='all'),'links-all':arm('SCL',mem='all'),'first1':arm('SCL',mem='first1'),'first2':arm('SCL',mem='first2'),'latest':arm('SCL',mem='latest')}
SETS['fam']={f'f:{p}:{k}:{kd}':arm(S=f'f:{p}:{k}:{kd}',mem='none') for p in (1,2) for k in ('.3','1','3') for kd in ('len','norm')}
SETS['locmem']={'recent':arm('SSSR'),'recent file':arm('SSSF'),'file links':arm('SSSG'),'file counts':arm('SSSO')}
GIVEN={}
g=next((o[6:] for o in opt if o.startswith('given=')),None)
if g:
    z=np.load(g); GIVEN={k:set(z[k].tolist()) for k in z.files}
dump=next((o[5:] for o in opt if o.startswith('dump=')),None); DW={k:[] for k in ('i','a','facts')}
seed=next((int(o[5:]) for o in opt if o.startswith('seed=')),7)
AR={}
for s in armset.split('+'):
    if s in SETS: AR.update(SETS[s])
    else: AR.update(eval('{'+s+'}'))
ADAPT='adaptive' in opt
M={a:Mem() for a in AR}; X={a:np.zeros(len(q),bool) for a in AR}; rng=np.random.default_rng(seed); size=None; frz=np.zeros(top); pos={i:n for n,i in enumerate(q)}
MIXN=['S','SSSC','SSSL','SCSL','SC','SL','SCL']; AD={}
if ADAPT:
    for nme in ('ad own','ad random'): AD[nme]=dict(x=np.zeros(len(q),bool),m=Mem(),rec=[],rng=np.random.default_rng(6),v=np.zeros(7),t=np.zeros(7),hit=0,nw=0,multi=0,tr=[])
t0=time.time(); K=2*B; need_S={d['S'] for d in AR.values()}|{d['L'] for d in AR.values()}; letters=set(''.join(d['pat'] for d in AR.values()))
allidf_done=0
def frozen(j):   # norm of j with the document frequencies of its own time
    s=S[Sp[j]:Sp[j+1]]; return np.sqrt(sum(np.log((j+1)/(np.searchsorted(AT.indices[AT.indptr[x]:AT.indptr[x+1]],j)+1))**2 for x in s))+1e-9
for j in range(top): frz[j]=frozen(j)
modt=mod[:top]
for i in T:
    if i in free: continue
    if i>=c1 and size is None and 'first1' in AR: size=len(M['first1'].ids)
    sy=S[Sp[i]:Sp[i+1]]; acc=np.zeros(i); raw=np.zeros(i)
    for x in sy:
        r=AT.indices[AT.indptr[x]:AT.indptr[x+1]]; r=r[:np.searchsorted(r,i)]; w=np.log((i+1)/(len(r)+1)); acc[r]+=w*w; raw[r]+=w
    sim=acc/(frz[:i]*frz[i]); R_={'sim':sim}; near=np.arange(i)/i
    if letters&set('HWK') or {x for x in need_S if not x.startswith('f')}-{'sim','near tie','bm'}:
        df=np.asarray((AT.indptr[1:]-AT.indptr[:-1]))*0
        R_['raw']=acc; R_['contain']=acc/np.maximum(frz[:i],1e-9)**2; R_['half']=acc/np.sqrt(np.maximum(frz[:i],1e-9)); R_['bm']=acc/(1+len_[:i]/max(len_[:i].mean(),1)*1.0)
        R_['cos now']=acc/np.maximum(frz[:i],2.)   # a floor on the norm: very short common statements no longer win
        o=np.argsort(-sim,kind='stable')[:100]; o=o[sim[o]>0]; # neighbours' own statements: facts resembling the statements that resemble this one
        idf=np.zeros(nS); prof=np.asarray((sp.csr_matrix(sim[o]/frz[o])@A[o]).todense()).ravel() if len(o) else np.zeros(nS)
        nz=np.nonzero(prof)[0]; dfz=np.array([np.searchsorted(AT.indices[AT.indptr[x]:AT.indptr[x+1]],i) for x in nz]); idf[nz]=np.log((i+1)/(dfz+1))**2
        R_['nbr']=(A[:i]@(prof*idf))/frz[:i]
    R_['near tie']=sim
    for nm_ in need_S:
        if nm_.startswith('f'):   # f:p:kappa:kind   sum of idf^p over shared symbols / (kappa + size/mean size)
            _,p_,kp,kd=nm_.split(':'); z=acc if p_=='2' else raw if p_=='1' else raw15
            szv=len_[:i] if kd=='len' else frz[:i]; R_[nm_]=z/(float(kp)+szv/max(szv.mean(),1e-9))
    if 'bm' not in R_: R_['bm']=acc/(1+len_[:i]/max(len_[:i].mean(),1)*1.0)
    sf=np.nonzero(modt[:i]==modt[i])[0]
    cacheN=np.arange(i-1,max(-1,i-1-K),-1)
    samef=np.zeros(i); samef[sf]=1
    for a,d in AR.items():
        if i not in Q and d['mem'] in ('none','all'):
            if d['mem']=='all' and i in proofs: M[a].add(i,proofs[i][0])
            continue
        m=M[a]
        if d['mem']=='latest' and size is not None: m=m.cut(size)
        if d['mem'].startswith('win:'): m=m.cut(int(d['mem'][4:]))
        if d['mem'].startswith('rnd:') and len(m.ids)>int(d['mem'][4:]):
            m2=Mem(); [m2.add(int(j),m.p[int(j)]) for j in np.sort(rng.choice(m.ids,int(d['mem'][4:]),replace=False))]; m=m2
        if d['mem'].startswith('old:') and len(m.ids)>int(d['mem'][4:]):   # everything except the latest N
            m2=Mem(); [m2.add(j,m.p[j]) for j in m.ids[:-int(d['mem'][4:])]]; m=m2
        if d['mem']=='otherfile':
            m2=Mem(); [m2.add(j,m.p[j]) for j in m.ids if modt[j]!=modt[i]]; m=m2
        if d['mem']=='samefile':
            m2=Mem(); [m2.add(j,m.p[j]) for j in m.ids if modt[j]==modt[i]]; m=m2
        C=Cscore(m,i) if d['mem'] not in ('none','reach') else np.zeros(i); P=d['pat']; rs=R_[d['S']]; tie=near if d['S']=='near tie' else (C if d['tie']=='C' else None)
        O={'S':topk(rs,K,tie)}
        for k in set(P)-{'S'}:
            if k=='C': O[k]=topk(C,K,sim)
            elif k in 'LX':
                ls=Lscore(m,i,R_[d['L']],deal=rng if k=='X' else None); O[k]=topk(ls,K,C)
                if d['left']=='S': O[k]=[x for x in O[k] if ls[x]>0]
            elif k=='N': O[k]=cacheN
            elif k=='M': O[k]=topk(sim*samef+1e-3*samef*near,min(K,max(len(sf),1)))        # most resembling facts of the same file, no proofs
            elif k=='Z': O[k]=topk(sim,K,near)
            elif k=='K': O[k]=topk(R_['nbr'],K)
            elif k=='H': O[k]=topk(R_['contain'],K,near)
            elif k=='W': O[k]=topk(R_['raw'],K,near)
            elif k in 'RF':   # facts of the latest own proofs, newest proof first (F: same file first)
                ids=m.ids[::-1][:400]
                if k=='F': ids=[j for j in ids if modt[j]==modt[i]]+[j for j in ids if modt[j]!=modt[i]]
                o=dict.fromkeys(x for j in ids for x in m.p[j]); O[k]=list(o)[:K]
            elif k=='G':
                mm=[j for j in m.ids if modt[j]==modt[i]]; ls=np.zeros(i)
                for j in mm: ls[m.p[j]]+=sim[j]
                O[k]=topk(ls,K,C)
            elif k=='O':
                ls=np.zeros(i)
                for j in m.ids[-2000:]:
                    if modt[j]==modt[i]: ls[m.p[j]]+=1
                O[k]=topk(ls,K,C)
        b=fill(O,P,B,i,d['mode'])
        if i in Q: assert len(b)==min(B,i) or d['mode']!='skip' or len(O['S'])<B, (a,i,len(b))
        p=next((p for p in proofs.get(i,()) if all(x in b for x in p)),None)
        if i in Q: X[a][pos[i]]=p is not None
        if dump and i in Q: DW['i'].append(i); DW['a'].append(a); DW['facts'].append(list(b)+[-1]*(B-len(b)))
        if d['mem'].startswith('given:'):
            if i in GIVEN[d['mem'][6:]]: M[a].add(i,proofs[i][0])
            continue
        if d['mem']=='all':
            if i in proofs: M[a].add(i,proofs[i][0])
        elif p is not None and d['mem']!='none' and not(d['mem']=='first1' and i>=c1) and not(d['mem']=='first2' and i>=c2): M[a].add(i,proofs[i][0] if 'storebest' in opt else p)
    for nme,W in AD.items():
        m=W['m']; val=np.sum(W['rec'][-500:],0) if W['rec'] else np.zeros(7); c=int(np.argmax(val+1e-9*(np.arange(7)==0))); pi=np.full(7,.1/7); pi[c]+=.9
        if nme=='ad random': pi=np.full(7,1/7)
        if len(W['rec'])>=500 and len(W['rec'])%50==0: W['nw']+=1; W['hit']+=int(c==int(np.argmax(np.sum(W['tr'][-500:],0))))
        b_=int(W['rng'].choice(7,p=pi)); C=Cscore(m,i); O={'S':topk(sim,K,C),'C':topk(C,K,sim),'L':topk(Lscore(m,i,sim),K,C)}; bs=[fill(O,x,B,i) for x in MIXN]
        pr=proofs.get(i,()); inn=np.array([[all(x in b for x in p) for b in bs] for p in pr]).reshape(len(pr),7); tr=inn.any(0) if len(pr) else np.zeros(7,bool); v=np.zeros(7); p=None
        if len(pr) and tr[b_]: n_=int(np.argmax(inn[:,b_])); p=pr[n_]; has=inn[n_]; v=has/pi[has].sum(); W['multi']+=int((inn.sum(0)>1).any()); m.add(i,p)
        W['rec'].append(v); W['tr'].append(tr.astype(float)); W['v']+=v; W['t']+=tr
        if i in Q: W['x'][pos[i]]=p is not None
if dump: np.savez_compressed(dump,i=np.array(DW['i']),a=np.array(DW['a']),facts=np.array(DW['facts']))
if ADAPT:
    for nme in AD: X[nme]=AD[nme]['x']; print(nme, AD[nme]['x'].sum(), 'estimated value of each mixture (sum of v)', np.round(AD[nme]['v'],0).tolist(), 'true (with the same memory)', AD[nme]['t'].tolist(), 'windows of 500 in which the estimated best is the true best', AD[nme]['hit'], 'of', AD[nme]['nw'], 'problems with v_k>0 for a mixture holding >1 proof', AD[nme]['multi'])
np.savez_compressed(outf,T=np.array(T),free=np.array(sorted(free)),prov=np.array(sorted(proofs)),plen=np.array([len(proofs[i][0]) for i in sorted(proofs)]),**{'ids_'+a:np.array(M[a].ids,int) for a in AR if AR[a]['mem']=='reach'},q=np.array(q),f=mod[q],**{'X_'+a:X[a] for a in X})
for a in AR: x=X[a]; print(f'{a:18s} {x.sum():5d}  thirds {x[:th].sum()} {x[th:2*th].sum()} {x[2*th:].sum()}  kept {len(M[a].ids)}')
print('seconds',round(time.time()-t0))