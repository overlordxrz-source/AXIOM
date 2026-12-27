from common import *
A=np.load('/private/tmp/claude-501/s/723110316957/scratchpad/shelf3/three1.npy').astype(float); print(A.shape); ST=(0,8,15,29); n=38; kd=np.array([k for k,_ in FK]); K=list(dict.fromkeys(kd))
nr={key(x):x['text'] for x in NEAR}; QT={'A':[nr[k] for k in FK],'B':[S[k]['story']+' '+S[k]['rules'][v]+' '+S[k]['later'] for k,v in FK]}; FT=[f['text'] for f in FAR]
T=np.eye(n,dtype=bool); SA=kd[:,None]==kd; H=SA&~T; F=~SA
def sh(M,g,b,per='kind'):
    r=np.array([before(M[i][g[i]],M[i][b[i]]) if b[i].any() else np.nan for i in range(n)])
    return np.array([np.nanmean(r[kd==k]) if (~np.isnan(r[kd==k])).any() else np.nan for k in K]) if per=='kind' else r
bk=lambda a:a-np.stack([a[kd==k].mean(0) for k in kd]); gm=lambda a:a-a.mean(0)
def alone(q,f):
    sd=np.concatenate([gm(q),gm(f)]).std(0)+1e-6; return dc(unit(gm(q)/sd)@unit(gm(f)/sd).T)
def alt(q,f): return unit(bk(q))@unit(bk(f)).T
def qonly(q,f): return unit(bk(q))@unit(gm(f)).T          # shelf not told which notes are sisters
def qonly_sd(q,f): sd=np.concatenate([gm(q),gm(f)]).std(0)+1e-6; return unit(bk(q)/sd)@unit(gm(f)/sd).T
def perm(M,reps=4000,seed=0):
    r=np.random.default_rng(seed); ob=sh(M,T,H).mean(); c=0; idx=[np.where(kd==k)[0] for k in K]
    B={k:M[np.ix_(i,i)] for k,i in zip(K,idx)}; v=[]
    for _ in range(reps):
        z=[]
        for k in K:
            m=B[k]; p=r.permutation(len(m)); z.append(np.mean([before(m[a,p[a]],np.delete(m[a],p[a])) for a in range(len(m))]))
        v.append(np.mean(z))
    v=np.array(v); return '%.4f (mean of shuffles %.3f, spread %.3f)'%(((v>=ob-1e-12).sum()+1)/(reps+1),v.mean(),v.std())
for z,q in enumerate('AB'):
    tq,tf=tfidf(QT[q]+FT,QT[q],FT); w0=tq@tf.T; hard=F&(w0>w0[T][:,None]); easy=F&~hard
    hc=hard.sum(1); print(f'\n=== {q}: misleading notes per question: middle {np.median(hc):.0f}, 0 for {(hc==0).sum()} questions, all {hc.sum()} of {F.sum()} foreign pairs; kinds with any {len(set(kd[hc>0]))}; middle shared-word score of the true note {np.median(w0[T]):.3f}, of the misleading {np.median(w0[hard]):.3f}')
    sig={'words':(dc(w0),alt(tq,tf),qonly(tq,tf))}
    for i,s in enumerate(ST): a,f=A[z*n:(z+1)*n,i],A[2*n:,i]; sig[f'step {s}']=(alone(a,f),alt(a,f),qonly(a,f))
    for s,(M1,M2,M3) in sig.items():
        print(f'{s:8s} alone t>h {ci(sh(M1,T,H))} | t>foreign {ci(sh(M1,T,F))} | h>f {ci(sh(M1,H,F))} | t>misleading {ci(sh(M1,T,hard))} | t>other foreign {ci(sh(M1,T,easy))} | h>misleading {ci(sh(M1,H,hard))}'); print(f'         alternatives both sides {ci(sh(M2,T,H))} | question side only {ci(sh(M3,T,H))}; true among first six of all 38 then {np.mean([(M3[i]>M3[i,i]).sum()<6 for i in range(n)]):.2f}, t>foreign {ci(sh(M3,T,F))}')
    M1,M2,M3=sig['step 29']; W1,W2,W3=sig['words']; Z1,Z2,_=sig['step 0']
    print('step 29 less words: alone',ci(sh(M1,T,H)-sh(W1,T,H)),'| alt',ci(sh(M2,T,H)-sh(W2,T,H)),'| t>foreign',ci(sh(M1,T,F)-sh(W1,T,F)),'| t>misleading',ci(sh(M1,T,hard)-sh(W1,T,hard)))
    print('step 29 less step 0: alone',ci(sh(M1,T,H)-sh(Z1,T,H)),'| alt',ci(sh(M2,T,H)-sh(Z2,T,H)),'| t>foreign',ci(sh(M1,T,F)-sh(Z1,T,F)),'| t>misleading',ci(sh(M1,T,hard)-sh(Z1,T,hard)))
    print('alternatives less alone: step 29',ci(sh(M2,T,H)-sh(M1,T,H)),'| step 0',ci(sh(Z2,T,H)-sh(Z1,T,H)),'| words',ci(sh(W2,T,H)-sh(W1,T,H)))
    print('shuffling which sister is true: alone',perm(M1),'| alt',perm(M2),'| words alone',perm(W1),'| words alt',perm(W2),'| step 0 alt',perm(Z2))
    print('per question (38 as unit) alone %.3f alt %.3f; perfect kinds alone %d alt %d'%(np.mean(sh(M1,T,H,0)),np.mean(sh(M2,T,H,0)),(sh(M1,T,H)==1).sum(),(sh(M2,T,H)==1).sum()))
    top=lambda M:(np.mean([(M[i]>M[i,i]).sum()<6 for i in range(n)]),np.mean([sum((M[i]>M[i,j]).sum()<6 for j in np.where(H[i])[0]) for i in range(n)]))
    t6=top(M1); print('first six, step 29 alone: true %.2f half %.2f foreign %.2f; best possible foreign %.2f; nearest note is true %.2f, half %.2f, foreign %.2f'%(*t6,6-sum(t6),6-1-H.sum(1).mean(),np.mean([M1[i].argmax()==i for i in range(n)]),np.mean([H[i,M1[i].argmax()] for i in range(n)]),np.mean([F[i,M1[i].argmax()] for i in range(n)])))
    lo=[(k,ci(np.delete(sh(M1,T,H),j))[:22],ci(np.delete(sh(M2,T,H),j))[:22]) for j,k in enumerate(K)]; print('leave one kind out, lower ends: alone min',min(l[1] for l in lo),'alt min',min(l[2] for l in lo)); sel=[j for j,k in enumerate(K) if k not in('news','walk')]; print('without news and walk: alone',ci(sh(M1,T,H)[sel],2.262),'alt',ci(sh(M2,T,H)[sel],2.262))
# rule sentence only, words
RT=[S[k]['rules'][v] for k,v in FK]; a,f=tfidf(RT+FT,RT,FT); print('\nrule sentence alone against far note, shared words: alone',ci(sh(dc(a@f.T),T,H)),'alt',ci(sh(alt(a,f),T,H)))
# random vectors
r=np.random.default_rng(5); res={k:[] for k in('alone','alt','alt with a kind part','alone with a kind part','q only')}; lab={'alone':0,'alt':0}
for _ in range(400):
    d=1024 if _<100 else 40; q,f=r.normal(size=(n,d)),r.normal(size=(n,d)); c=r.normal(size=(12,d))[[K.index(k) for k in kd]]
    for nm,v in (('alone',sh(alone(q,f),T,H)),('alt',sh(alt(q,f),T,H)),('alt with a kind part',sh(alt(q+c,f+c),T,H)),('alone with a kind part',sh(alone(q+c,f+c),T,H)),('q only',sh(qonly(q,f),T,H))):
        res[nm].append(v.mean())
        if nm in lab: lab[nm]+= v.mean()>=.65 and v.mean()-2.201*v.std(ddof=1)/12**.5>.5
print('random vectors, 400 draws: ',{k:(round(np.mean(v),3),'spread %.3f'%np.std(v),'95%% %.3f'%np.quantile(v,.95)) for k,v in res.items()},'share that would read TELLS',{k:v/400 for k,v in lab.items()})
