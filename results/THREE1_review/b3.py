from common import *
src=open('results/THREE1_review/b.py').read().split("for z,q in enumerate('AB'):")[0]; exec(src)
print('How much of the result comes from the treatment.  "own kind left out": means over questions, spreads and the note\'s mean closeness are taken from questions of OTHER kinds only, as for one new question with a background of other questions')
def one(q,f,sdq=True,double=True):
    M=np.zeros((n,n))
    for k in K:
        o=kd!=k; mq=q[o].mean(0); sd=np.concatenate([q[o]-mq,gm(f)]).std(0)+1e-6 if sdq else 1.; C=unit((q-mq)/sd)@unit(gm(f)/sd).T; m=C[kd==k]; M[kd==k]=m-(C[o].mean(0) if double else 0)
    return M
for z,q in enumerate('AB'):
    tq,tf=tfidf(QT[q]+FT,QT[q],FT); w0=tq@tf.T; hard=F&(w0>w0[T][:,None])
    for i,s in ((0,'step 0'),(3,'step 29')):
        a,f=A[z*n:(z+1)*n,i],A[2*n:,i]; sd=np.concatenate([gm(a),gm(f)]).std(0)+1e-6
        for nm,B in (('as registered',alone(a,f)),('means apart and spreads, no double centring',unit(gm(a)/sd)@unit(gm(f)/sd).T),('means apart, double centring, no spreads',dc(unit(gm(a))@unit(gm(f)).T)),('own kind left out',one(a,f)),('own kind left out, no double centring',one(a,f,True,False))):
            t=np.mean([(B[j]>B[j,j]).sum()<6 for j in range(n)]); print(q,s,f'{nm:45s} t>h',ci(sh(B,T,H)),'t>foreign',ci(sh(B,T,F)),'t>misleading',ci(sh(B,T,hard)),'true in first six %.2f'%t)
    W=w0-np.stack([w0[kd!=k].mean(0) for k in kd]); print(q,'words, own kind left out   t>h',ci(sh(W,T,H)),'t>foreign',ci(sh(W,T,F)),'| raw words t>h',ci(sh(w0,T,H)),'t>foreign',ci(sh(w0,T,F)))
