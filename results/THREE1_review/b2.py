from common import *
src=open('results/THREE1_review/b.py').read().split("for z,q in enumerate('AB'):")[0]; exec(src)
# ties: how the published program counts shared words among sisters (ties as losses) against ties as halves
RT=[S[k]['rules'][v] for k,v in FK]; a,f=tfidf([S[k]['story']+' '+S[k]['unknown']+' '+S[k]['first'] for k in S]+FT+RT,RT,FT); W=a@f.T
strict=np.array([np.mean(W[i,i]>W[i,H[i]]) for i in range(n)]); half_=np.array([before(W[i,i],W[i,H[i]]) for i in range(n)]); print('rule and note, shared words among sisters: ties lose %.3f, ties half %.3f, share of ties %.3f'%(np.mean([strict[kd==k].mean() for k in K]),np.mean([half_[kd==k].mean() for k in K]),np.mean([np.mean(W[i,i]==W[i,H[i]]) for i in range(n)])))
for z,q in enumerate('AB'):
    tq,tf=tfidf(QT[q]+FT,QT[q],FT); w0=tq@tf.T; hard=F&(w0>w0[T][:,None]); cnt=np.array([[len(set(toks(x))&set(toks(y))) for y in FT] for x in QT[q]])
    print(q,'different word stems shared with the question, mean: true %.1f half %.1f misleading %.1f other foreign %.1f'%(cnt[T].mean(),cnt[H].mean(),cnt[hard].mean(),cnt[F&~hard].mean()))
    a,f=A[z*n:(z+1)*n,3],A[2*n:,3]; M=alone(a,f)
    # the single foreign note that shares most words
    best=np.zeros_like(F); 
    for i in range(n): j=np.where(F[i])[0]; best[i,j[w0[i,j].argmax()]]=True
    print('  step 29: true before the ONE foreign note sharing most words',ci(sh(M,T,best)),'| half before it',ci(sh(M,H,best)))
    mx=np.array([np.where(F[i],M[i],-9).max() for i in range(n)]); print('  true note before ALL foreign notes: %.2f of questions; before all misleading: %.2f'%(np.mean(M[T]>mx),np.mean([M[i,i]>M[i,hard[i]].max() if hard[i].any() else np.nan for i in range(n) if hard[i].any()])))
    for nm,B in (('no centring at all (cosine)',unit(a)@unit(f).T),('mean of the shelf taken off both',unit(a-f.mean(0))@unit(f-f.mean(0)).T),('means apart, no last double centring',unit(a-a.mean(0))@unit(f-f.mean(0)).T),('as registered',M)): print('  ',nm,'t>h',ci(sh(B,T,H)),'t>foreign',ci(sh(B,T,F)),'t>misleading',ci(sh(B,T,hard)))
print('told stories of one kind differ only in the rule: share of words in the rule sentence %.2f'%np.mean([len(S[k]['rules'][v].split())/len(QT['B'][i].split()) for i,(k,v) in enumerate(FK)]))
