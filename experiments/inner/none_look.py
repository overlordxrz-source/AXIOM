"""A look, no verdict: can a likeness of inner states REJECT, or only propose? Texts and states of INNER2 (used before; step 29 was picked on them).
A) 'none of these': the best candidate's likeness with the partners in the pool against the same question with every partner taken out. AUC .5 = cannot tell, 1 = always.
B) the look-alike: among other-field situations of an UNRELATED law, the one sharing most words with the question, against the partner. Words lose B by construction: no comparison with words is meant.
Laws named as related by either sorter (LAYER1) are taken out of the pool in both. python3 -B none_look.py FOLDER_WITH_STATES"""
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'..','known'),os.path.join(H,'..','layer')]
import numpy as np, inner2 as I; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
S,law,f,right,pool=I.material(); n=len(S); P=json.load(open(I.R+'LAYER1/families.json'))['pairs']; rel=np.zeros((law.max()+1,)*2,bool)
for p in P:
    for a,b in p: rel[a,b]=rel[b,a]=True
far=pool&~right&~rel[law][:,law]; q=np.where(right.any(1))[0]; laws=np.unique(law[q]); w=np.array([1/(law[q]==law[i]).sum() for i in q])/len(laws)
def sim(A): A=A.astype(float); A=A-A.mean(0); A=A/(A.std(0)+1e-6); A=A/np.linalg.norm(A,axis=1,keepdims=True); return A@A.T
def auc(x,y): return float(sum(wi*(np.sum(w*(xi>y))+.5*np.sum(w*(xi==y))) for wi,xi in zip(w,x)))
def look(M,W,right=right):
    far_=far&~right; out=[]
    for i in q:
        r=M[i][right[i]].max(); d=np.sort(M[i][far_[i]])[::-1]; z=lambda t:(t-d.mean())/d.std(); a=[max(r,d[0]),d[0]]; g=[max(r,d[0])-(d[0] if r>d[0] else max(r,d[1])),d[0]-d[1]]; c=np.where(far_[i],W[i],-1).argmax(); out.append((a[0],a[1],z(a[0]),z(a[1]),g[0],g[1],r>d[0],r>M[i,c]))
    o=np.array(out,float); first=o[:,6]>0
    def at(x,y,fa=.1): o_=np.argsort(-y); t=y[o_][np.searchsorted(np.cumsum(w[o_]),fa)]; return float((w*((x>t)&first)).sum())
    return dict(auc_top=auc(o[:,0],o[:,1]),auc_z=auc(o[:,2],o[:,3]),auc_gap=auc(o[:,4],o[:,5]),first=float((w*first).sum()),right_at_10pc_false=max(at(o[:,k],o[:,k+1]) for k in(0,2,4)),beats_lookalike=float((w*o[:,7]).sum()))
T=json.load(open(I.R+'LAYER1/texts.json')); V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform([T[i] for i in S]); W=(V@V.T).toarray(); A=np.load(sys.argv[1]+'/i2_plain.npy',mmap_mode='r')[S]
print('questions',len(q),'laws',len(laws),'unrelated other-field candidates',far[q].sum(1).min(),'to',far[q].sum(1).max(),'| related pairs of laws',int(rel.sum()/2)); show=lambda k,h:print(f'{k:34s}',' '.join(f'{a} {b:.3f}' for a,b in h.items()),flush=True)
show('shared words',look(W+np.random.default_rng(5).random(W.shape)*1e-9,W)); sims={s:sim(A[:,i]) for i,s in enumerate(I.KEEP)}
for s,M in sims.items(): show(f'step {s}',look(M,W))
g=np.random.default_rng(3); R=[]      # control: a made-up partner, any unrelated other-field situation
for _ in range(20):
    rr=np.zeros_like(right)
    for i in q: rr[i,g.choice(np.where(far[i])[0],right[i].sum())]=True
    R.append(look(sims[29],W,rr))
show('control, partners drawn by lot, 29',{k:float(np.mean([r[k] for r in R])) for k in R[0]}); C=sims[29].copy(); C[right]+=.6; show('control, partners pushed up by .6',look(C,W))
