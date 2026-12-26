# exploratory, after the void reading: where does the head start of dealt-anew laws come from?
import sys,json,os,numpy as np
R='/Users/overlord/Projects/AXIOM/'; sys.path.insert(0,R+'experiments/inner'); import inner3 as J, inner2 as I
from match1 import stems; from layer1 import flip; from sklearn.feature_extraction.text import TfidfVectorizer
new,oldf=sys.argv[1:3]; KEEP=J.KEEP; ST=J.STEP
S,law0,f0,_,_=I.material(); L1=json.load(open(J.R+'LAYER1/plan.json')); O=[L1['situations'][i] for i in S]; T0=[json.load(open(J.R+'LAYER1/texts.json'))[i] for i in S]; P0=np.load(oldf+'/i2_plain.npy',mmap_mode='r')[S].astype(float)
X,M=J.situations(); at=[x['at'] for x in X]; T1=[json.load(open(J.R+'INNER3/texts.json'))[i] for i in at]; P1=np.load(new+'/i3_plain.npy').astype(float)[at]
n,m=len(X),len(S); law=np.array([x['law'] for x in X]); fld=np.array([x['field'] for x in X]+[x['field'] for x in O]); N=[set(stems(x['name'])) for x in X]
order=J.known_order(); near=np.zeros((n,m),bool)
for a in range(n): near[a]=np.isin(law0,[order[k-1] for k in M[law[a]]['near']])
other=fld[:n,None]!=fld[None]; same=np.zeros((n,n+m),bool); same[:,:n]=law[:,None]==law[None]; stem=np.zeros((n,n+m),bool); stem[:,:n]=[[bool(a&b) for b in N] for a in N]
g=np.random.default_rng(1)
def sim(k,own=False):
    a,b=P0[:,k].mean(0),P0[:,k].std(0)+1e-6
    Z0=(P0[:,k]-a)/b; Z1=(P1[:,k]-(P1[:,k].mean(0) if own else a))/b; Z=np.concatenate([Z1,Z0]); Z/=np.linalg.norm(Z,axis=1,keepdims=True); return Z[:n]@Z.T
V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T1+T0); W=(V[:n]@V.T).toarray()
def place(A,right,pool,q): A=A+g.random(A.shape)*1e-9; return np.array([1+int((A[i][pool[i]]>A[i][right[i]].max()).sum()) for i in q],float)
def world(l,cand):
    s=np.zeros_like(same); s[:,:n]=l[:,None]==l[None]; r=s&other; 
    if l is law: r=r&~stem
    p=other&(~s|r); p[:,n:]&=~near; p&=cand; q=np.where(r.any(1))[0]; return r,p,q
def deal(across=False):
    l=law.copy()
    if across: return g.permutation(l)
    for w in np.unique(fld[:n]): k=np.where(fld[:n]==w)[0]; l[k]=l[g.permutation(k)]
    return l
al=np.ones((n,n+m),bool); on=al.copy(); on[:,n:]=False
A={'shared words':W,'step 0':sim(KEEP.index(0)),'step 29':sim(KEEP.index(ST)),'step 29, new texts centred on themselves':sim(KEEP.index(ST),True)}
for nm,c in(('old and new candidates',al),('only new candidates',on)):
    r,p,q=world(law,c); bl=np.array([(p[i].sum()+1)/(r[i].sum()+1) for i in q]); ls=np.unique(law[q]); per=lambda x:np.array([x[law[q]==v].mean() for v in ls])
    print('==',nm,'| candidates',p[q].sum(1).min(),'to',p[q].sum(1).max(),'| blind',round(per(bl).mean(),1)); H={}
    for k,B in A.items():
        H[k]=place(B,r,p,q); D=[]
        for across in(False,True):
            z=[]
            for _ in range(60): rr,pp,qq=world(deal(across),c); z.append((place(B,rr,pp,qq)/np.array([(pp[i].sum()+1)/(rr[i].sum()+1) for i in qq])).mean())
            D.append(np.mean(z))
        print(f"  {k:42s} mean tries {per(H[k]).mean():6.1f} geometric {np.exp(per(np.log(H[k])).mean()):5.1f} | dealt anew within fields {D[0]:.2f}, across all {D[1]:.2f} of blind")
    for k in('step 29','step 29, new texts centred on themselves'):
        for b in('shared words','step 0'):
            d=per(np.log(H[b]))-per(np.log(H[k])); se=d.std(ddof=1)/len(d)**.5; print(f"  {k} against {b}: divided by {np.exp(d.mean()):.2f} ({np.exp(d.mean()-1.96*se):.2f} to {np.exp(d.mean()+1.96*se):.2f}) p {flip(d):.5f}")
