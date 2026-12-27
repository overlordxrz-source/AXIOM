"""Reviewer: words under other treatments (A, C), ranges for C, price and gain for A5. Reads only."""
import json, sys, itertools as I, numpy as np
D="/private/tmp/claude-501/s/723110316957/scratchpad/"; R=D+"review_shelf4/repo/"; sys.path[:0]=[R+"experiments/"+d for d in ("shelf3","hole","inner","known")]
import long as l; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer; from sklearn.decomposition import TruncatedSVD
K,N,Z,kind,TX=l.texts(); n,P=12,38; nk=np.array([K.index(x["kind"]) for x in N]); own=np.arange(n)[:,None]==nk[None]; rng=np.random.default_rng(5); unit=lambda z:z/(np.linalg.norm(z,axis=1,keepdims=True)+1e-12)
def T(d,s=1): m=d.mean(); h=2.201*d.std(ddof=1)/len(d)**.5; return (m,m-h,m+h)
fac=lambda d:"%.2f [%.2f, %.2f]"%tuple(10**x for x in T(d)); pts=lambda d:"%+.3f [%+.3f, %+.3f]"%T(d)
def cen(a,div=True,q=None,sh=None): 
    q=a[:n].mean(0) if q is None else q; sh=a[n:].mean(0) if sh is None else sh; s=a[n:].std(0)+1e-6 if div else 1; return unit((a[:n]-q)/s)@unit((a[n:]-sh)/s).T
def pl(M): lot=M[:,P+8:]; return 1+np.stack([(lot>M[:,[j]]).sum(1)+.5*(lot==M[:,[j]]).sum(1) for j in range(P+8)],1)
def m_own(M): p=np.log10(pl(M)[:,:P]); return np.array([p[i][own[i]].mean() for i in range(n)]),np.array([p[i][own[i]].mean()-p[i][~own[i]].mean() for i in range(n)]),10**p
V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(TX); W=V.toarray(); S=np.load(D+"shelf3/long_states.npy",mmap_mode="r")[:,3].astype(float); mu,sd=S[n:].mean(0),S[n:].std(0)+1e-6
sv=TruncatedSVD(200,random_state=0).fit_transform(V); MM={"step 29 registered":cen(S),"words plain":W[:n]@W[n:].T,"words centred apart, not scaled (theirs)":cen(W,False),"words, only the stories centred":unit(W[:n]-W[:n].mean(0))@W[n:].T,"words in 200 joint directions, plain":unit(sv[:n])@unit(sv[n:]).T,"words in 200 directions, centred + scaled like step 29":cen(sv),"step 29 uncentred":cen(S,True,mu,mu)}
r={}
print("A: words under other treatments, shelf of 4,000")
for q,M in MM.items(): r[q]=m_own(M); p=r[q][2]; print(f"  {q:56s} own mid {np.median(p[own]):6.0f} other {np.median(p[~own]):6.0f} own/other {fac(r[q][1])}  own in first 100 {np.mean(p[own]<=100):.2f}")
for q in list(MM)[1:-1]: print("    step 29 registered against",q,fac(r["step 29 registered"][0]-r[q][0]))
grp=np.array([0,0,0,1,2,2,2,2]); zi=np.array([K.index(k) for k,_ in Z])
for q in ("step 29 registered","step 29 uncentred","words plain"):
    G=np.log(pl(MM[q])[:,P:]); s=G[zi,np.arange(8)].mean(); z=[G[np.array(a)[grp],np.arange(8)].mean() for a in I.permutations(range(n),3)]; print(f"A4 {q}: places {np.exp(G[zi,np.arange(8)]).round().astype(int).tolist()} geometric mean {np.exp(s):.0f}; stories dealt anew, as good {np.mean(np.array(z)<=s+1e-12):.3f}")
# C
print("C: 38 notes, first six"); Y=np.load(D+"hole1/far_states.npy")[:,4].astype(float); far=np.concatenate([np.arange(n),np.arange(n,n+P)]); w=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform([TX[i] for i in far]).toarray()
def allc(a,div): s=a.std(0)+1e-6 if div else 1; return unit((a[:n]-a[:n].mean(0))/s)@unit((a[n:]-a[n:].mean(0))/s).T
C={"step 29":allc(Y,True),"step 29 uncentred":unit((Y[:n]-Y.mean(0))/(Y.std(0)+1e-6))@unit((Y[n:]-Y.mean(0))/(Y.std(0)+1e-6)).T,"words plain":w[:n]@w[n:].T,"words centred apart":allc(w,False),"words centred apart and scaled":allc(w,True)}
H={}
for q,M in C.items(): H[q]=np.array([(M[nk[j]]>M[nk[j],j]).sum()+.5*((M[nk[j]]==M[nk[j],j]).sum()-1)<6 for j in range(P)]).astype(float); pr=[np.mean([(M[g[nk[j]]]>M[g[nk[j]],j]).sum()<6 for j in range(P)]) for g in (rng.permutation(n) for _ in range(4000))]; print(f"  {q:32s} {H[q].sum():.0f} of 38 = {H[q].mean():.2f}; stories dealt anew {np.mean(pr):.2f}, as good {np.mean(np.array(pr)>=H[q].mean()):.4f}")
by=lambda h:np.array([h[nk==i].mean() for i in range(n)])
for q in list(C)[1:]:
    d=H["step 29"]-H[q]; b=[]; 
    for _ in range(20000): c=rng.integers(0,n,n); x=np.concatenate([d[nk==i] for i in c]); b.append(x.mean())
    print(f"  step 29 less {q:30s} {d.mean():+.2f}; only step 29 {int((d>0).sum())}, only the other {int((d<0).sum())}; kinds drawn anew {np.quantile(b,.025):+.2f} to {np.quantile(b,.975):+.2f}; kinds equal weight, t {pts(by(d))}; rules as units {d.mean()-1.96*d.std(ddof=1)/P**.5:+.2f} to {d.mean()+1.96*d.std(ddof=1)/P**.5:+.2f}")
print("  step 29 alone, kinds as units",pts(by(H["step 29"])),"against .158; by kind",dict(zip(K,by(H["step 29"]).round(2))),"words",dict(zip(K,by(H["words plain"]).round(2))))
# A5
print("A5: price and gain"); RR=R+"results/HOLE1/"; CA=json.load(open(RR+"cases.json")); O=json.load(open(RR+"outcomes.json")); g={(o["case"],o["arm"]):float(o["out"]=="solved") for o in O}; note={(x["kind"],x["version"]):j for j,x in enumerate(N)}; reg=r["step 29 registered"][2]; F=json.load(open(RR+"far_orders.json"))["step 29"]
c=range(len(CA)); key=[(CA[i]["kind"],CA[i]["version"]) for i in c]; front=np.array([reg[K.index(k),note[k,v]]<=100 for k,v in key]); view=np.array([note[k,v] in F[k][:6] for k,v in key]); ag=np.array([g[i,"again"] for i in c]); inn=np.array([g[i,"inner"] for i in c]); kk=np.array([K.index(k) for k,_ in key])
print("  cases",len(CA),"in view in HOLE1",view.sum(),"front 100",front.sum(),"both",(view&front).sum(),"| again/inner where both",ag[view&front].sum(),inn[view&front].sum()); 
def boot(f,m=20000):
    o=[]
    for _ in range(m):
        idx=np.concatenate([np.where(kk==i)[0] for i in rng.integers(0,n,n)]); o.append(f(idx))
    return np.nanquantile(o,[.025,.975]).round(3)
f=lambda ix:(inn[ix][view[ix]].mean()-ag[ix][view[ix]].mean()) if view[ix].any() else np.nan
print("  gain of the note over one asking, in view",round(f(np.arange(77)),3),"kinds drawn anew",boot(f))
D1={k:[i for i in c if key[i]==k] for k in set(key)}
for name,(wt,pull) in {"first+second":(1,1),"second, pulled":(0,1),"second, hardly":(0,.1)}.items():
    ch=np.array([(wt*(6-len(D1[k]))+ag[D1[k]].sum()+pull*.43)/(wt*6+len(D1[k])+pull) for k in key]); m=lambda t:1-(1-ch)**t
    e=lambda ix:(inn[ix][view[ix]].mean()-m(1.4)[ix][view[ix]].mean()) if view[ix].any() else np.nan
    A_=np.where(front&view,inn,ag); print(f"  {name}: 41 in view: note .537 against 1.4 askings {m(1.4)[view].mean():.2f}, difference {e(np.arange(77)):+.2f} kinds drawn anew {boot(e)}; ALL 77: note route with a perfect picker {A_.mean():.2f} at 1.4 askings, askings alone 1.4: {m(1.4).mean():.2f}, scaled to the seen .43 at one: {.43+m(1.4).mean()-m(1).mean():.2f}")
for p in (1,.75,.5): x=np.where(front&view,p*inn+(1-p)*ag,ag).mean(); print(f"  if the second reader hands over the right one of 100 with chance {p}: all 77 solved {x:.3f}")
