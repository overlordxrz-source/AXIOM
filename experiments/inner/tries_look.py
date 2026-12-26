"""A look, no verdict: if every link tried costs its own experiment, how many tries until the first true relative? Texts and states of INNER2 (used before; step 29 was picked on them).
Order the candidates (situations of other fields, no twins) by likeness; count the place of the first true partner. Blind order: (candidates+1)/(partners+1), exact. python3 -B tries_look.py FOLDER_WITH_STATES"""
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'..','known'),os.path.join(H,'..','layer')]
import numpy as np, inner2 as I; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
S,law,f,right,pool=I.material(); q=np.where(right.any(1))[0]; laws=np.unique(law[q]); g=np.random.default_rng(1)
def sim(A): A=A.astype(float); A=A-A.mean(0); A=A/(A.std(0)+1e-6); A=A/np.linalg.norm(A,axis=1,keepdims=True); return A@A.T
def place(M):   # place of the first right one, ties broken by lot
    M=M+g.random(M.shape)*1e-9; return np.array([1+int((M[i][pool[i]]>M[i][right[i]].max()).sum()) for i in q],float)
def per_law(x): return np.array([x[law[q]==l].mean() for l in laws])
T=json.load(open(I.R+'LAYER1/texts.json')); V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform([T[i] for i in S]); W=(V@V.T).toarray(); A=np.load(sys.argv[1]+'/i2_plain.npy',mmap_mode='r')[S]
cand=np.array([pool[i].sum() for i in q]); part=np.array([right[i].sum() for i in q]); blind=(cand+1)/(part+1)
print('questions',len(q),'laws',len(laws),'candidates',cand.min(),'to',cand.max(),'partners, mean',part.mean().round(2))
O={'blind (exact)':blind,'blind (by lot, control)':np.mean([place(g.random(W.shape)) for _ in range(50)],0),'shared words':place(W)}
for s,k in enumerate(I.KEEP): O[f'step {k}']=place(sim(A[:,s]))
r=lambda M:np.argsort(np.argsort(M,1),1).astype(float); O['words and step 29, places added']=place(r(W)+r(sim(A[:,I.KEEP.index(29)])))
D=sim(A[:,I.KEEP.index(29)]).copy(); D[right]+=2; O['partners pushed up (control)']=place(D)
base=per_law(blind); boot=np.array([g.integers(0,len(laws),len(laws)) for _ in range(4000)])
for k,x in O.items():
    m=per_law(x); lg=per_law(np.log(x)); sp=base[boot].mean(1)/m[boot].mean(1); print(f"{k:34s} mean tries {m.mean():6.1f}  geometric {np.exp(lg.mean()):6.1f}  half of the questions within {np.median(x):5.0f}  blind/this {base.mean()/m.mean():.2f} (95% {np.quantile(sp,.025):.2f} to {np.quantile(sp,.975):.2f})  over 100 tries: {np.mean(x>100):.2f}")
a,b=per_law(O['shared words']),per_law(O['step 29']); d=a[boot].mean(1)/b[boot].mean(1); print('words / step 29:',(a.mean()/b.mean()).round(2),np.quantile(d,[.025,.975]).round(2))
