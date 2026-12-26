import sys,numpy as np,json; sys.path[:0]=['experiments/known','experiments/inner','experiments/layer']
from match1 import Q,clean,near,test; from inner1 import texts
O='/private/tmp/claude-501/s/723110316957/scratchpad/inner/'; _,D=texts(); f=np.array([q['field'] for q in Q]); law=[('181' if q['card']=='007' else q['card']) for q in Q]; law=np.array(law); o=f[:,None]!=f[None]; same=(law[:,None]==law[None])&o; C=clean(); K={i for i,q in enumerate(Q) if q['card'] in C}
def found(X,div):
    X=X-X.mean(0); X=X/(X.std(0)+1e-6) if div else X; X=X/np.linalg.norm(X,axis=1,keepdims=True); M=np.where(o,X@X.T,-9); return {i for i in range(206) if same[i][np.argsort(-M[i])[:5]].any()}
W={k:{q for q,p in near(D[k],D[k])[1].items() if same[q][p].any()} for k in('bare','plain')}
for k in('bare','plain','bare_mixed','plain_mixed','name'):
    A=np.load(O+k+'.npy',mmap_mode='r')
    for l in(22,30,36,42): a,b=(found(np.array(A[:,l]),d) for d in(0,1)); w=W['plain' if 'plain' in k else 'bare']; print(k,l,'plain cosine',len(a&K),'| divided by the spread',len(b&K),'| words',len(w&K),'| divided against words: links %d to %d, p %.4f'%test(b&K,w&K))
