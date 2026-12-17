"""Our own check of the X5 review's main claims. Exploratory; uses saved bodies, symbols and the reviewer's saved positions, no training on targets."""
import json, itertools, numpy as np, torch
src=open('results/X5/audit.py').read().split("bad=0; out=[]")[0].replace("D=sys.argv[1]; sh=range(int(sys.argv[2]))","D='results/X5/main'; sh=range(2)"); exec(src)
wrap=lambda U:torch.tensor(np.asarray(U,dtype=np.float32))
def ans(b,c,U,src='rotor'):
    q,rel=body(b,src)
    with torch.no_grad(): return answer(q,rel['back'],c,q.table(wrap(U)))
def given(s): g=np.zeros(N*N,bool); g[np.random.default_rng(s+1).permutation(N*N)[:int(.4*N*N)]]=True; return g.reshape(N,N)
# 1 ceilings: (i,j) -> 2j+i, raw symbol = 24i+j
i,j=I//24,I%24; f=2*j+i; zz=24*((i[:,None]+i)%2)+(j[:,None]+j)%24
print('1 Z2xZ24 map one-to-one',len(set(f))==N,'cells right',(f[zz]==(f[:,None]+f)%N).mean(),'| right by (i,i\') block',[[float((f[zz]==(f[:,None]+f)%N)[np.ix_(i==a,i==b)].mean()) for b in (0,1)] for a in (0,1)])
def isot_group(T):                                             # principal loop isotope is a group iff T is isotopic to a group; full associativity, all triples
    inv_r=np.argsort(T[:,0]); inv_c=np.argsort(T[0]); L=T[inv_r][:,inv_c]; return bool((L[L]==L[:,L]).all())
for t,k in (('Z2xZ24',1),('D24',3)):
    for s in (5601,5602):
        T=tab(t,s); v,u=split(s); print('  ',t,s,'isotopic to a group',isot_group(T),end=' ')
        if t=='Z2xZ24':
            p=np.random.default_rng(s*10+k).permutation(N); U=np.empty(N); U[p]=f/N; print('validation through 8 bodies',[round(float((ans(b,'none',U)==T)[v].mean()),3) for b in range(5500,5508)],end='')
        print()
# 2 the accepted near miss, rebuilt here from its description
s=7701; raw=np.add.outer(I,I)%N; R2=raw.copy()
for c in np.random.default_rng(s+2).permutation(576)[:2]:
    a,b=c//24,c%24; w=R2[a,b],R2[a,b+24]; R2[a,b],R2[a,b+24]=w[1],w[0]; R2[a+24,b],R2[a+24,b+24]=w[0],w[1]
p=np.random.default_rng(s*10+7).permutation(N); T0=np.empty((N,N),int); T=T0.copy(); T0[np.ix_(p,p)]=p[raw]; T[np.ix_(p,p)]=p[R2]; v,u=split(s); g=given(s); d=T!=T0
print('2 altered cells',d.sum(),'Latin',all(len(set(r))==N for r in T) and all(len(set(r))==N for r in T.T),'isotopic to a group: altered',isot_group(T),'clean control',isot_group(T0),'| altered cells in fit',(d&g&~v).sum(),'validation',(d&v).sum())
for l in open('results/X5/review_scratch/near2.jsonl'):
    r=json.loads(l)
    if r['name'] in ('add','add~2') and r['pol']>=.95: A=ans(r['body'],'none',r['U']); Q=T if '~' in r['name'] else T0; print('  accepted',r['name'],r['body'],r['start'],'validation',round((A==Q)[v].mean(),3),'logged',round(r['pol'],3),'| agrees with all given entries',round((A==Q)[g].mean(),4),'misses',(A!=Q)[g].sum(),'| altered given cells answered as given',(A==Q)[g&d].tolist())
# 3 a repaired rule: validation >= .95 AND no given entry contradicted, on the registered fits
F=[r for r in R if r['kind']=='fit']; cell={}
for r in F: cell.setdefault((r['rel'],r['table'],r['target'],r['body']),[]).append(r)
n={}; miss=[]
for k,c in cell.items():
    if k[0]!='back' or k[1] not in OK: continue
    ok=0; old=0
    for r in c:
        if r['polished']['val']<.95: continue
        old=1; m=int((ans(r['body'],r['comp'],Z[f"{r['body']}_{r['table']}_{r['target']}_{r['rel']}_{r['comp']}_{r['start']}_U"])!=tab(r['table'],r['target']))[given(r['target'])].sum()); miss.append(m); ok|=m==0
    n.setdefault(k[1],[0,0]); n[k[1]][0]+=old; n[k[1]][1]+=ok
print('3 true cases accepted [registered rule, also no given entry contradicted]',n,'| given entries contradicted in the 59 accepted tries',sorted(miss))
# 4 paired p, no-relation figure
for t in ('sub','neg'):
    m={}
    for nm,rel,c in (('undo','back',OK[t]),('half','half',OK[t]),('none','back','none')): m[nm]=np.array([np.mean([max((r for r in cell[rel,t,s,b] if r['comp']==c),key=lambda r:(r['val'],-r['start']))['unmirrored'] for s in (5601,5602)]) for b in range(5500,5508)])
    e=m['undo']-m['half']; q=np.mean([(np.array(z)*e).sum()>=e.sum()-1e-12 for z in itertools.product((1,-1),repeat=8)]); print('4',t,{a:round(float(b.mean()),3) for a,b in m.items()},'paired sign-flip p',q)
# 5 no-training baseline, our own method: grow f from f(a)=1-type seeds by deduction over the given entries
def deduce(T,g,law):
    """f known on symbols as multiples of unknown unit: fix one symbol's value k in Z48 and one more if needed; propagate sign rule; reject on contradiction."""
    S=dict(add=(1,1,1),sub=(1,-1,1),neg=(1,1,-1))[law]; E=[(x,y,T[x,y]) for x,y in np.argwhere(g)]
    by=[[] for _ in range(N)]
    for e in E:
        for w in set(e): by[w].append(e)
    for s0 in range(6):
        for s1 in [(s0+q)%N for q in (1,2,3,4)]:
            for val in range(N):                              # f(s0)=1 without loss only if s0 is a generator, hence the loop over s0
                f={s0:1,s1:val}; st=[s0,s1]; ok=True
                while st and ok:
                    w=st.pop()
                    for x,y,z in by[w]:
                        kn=[q in f for q in (x,y,z)]
                        if sum(kn)==3: ok=(S[0]*f[x]+S[1]*f[y]-S[2]*f[z])%N==0
                        elif sum(kn)==2:
                            if not kn[2]: f[z]=S[2]*(S[0]*f[x]+S[1]*f[y])%N; st.append(z)
                            elif not kn[0]: f[x]=S[0]*(S[2]*f[z]-S[1]*f[y])%N; st.append(x)
                            else: f[y]=S[1]*(S[2]*f[z]-S[0]*f[x])%N; st.append(y)
                        if not ok: break
                if ok and len(f)==N and len(set(f.values()))==N:
                    h=np.array([f[q] for q in range(N)]); b=np.argsort(h); return b[(S[2]*(S[0]*h[:,None]+S[1]*h))%N]
    return None
import time
for nm,T,s in [(t,tab(t,s),s) for t in ('add','sub','neg','D24','Z2xZ24','isotope') for s in (5601,5602)]+[('near miss, 8 cells',T,7701),('its clean table',T0,7701)]:
    t0=time.time(); v,u=split(s); o={}
    for law in OK: P_=deduce(T,given(s),law); o[law]=None if P_ is None else float((P_==T)[u].mean())
    print('5',nm,s,o,f'{time.time()-t0:.2f}s')
