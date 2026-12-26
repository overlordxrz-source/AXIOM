"""Reviewer's own counts for INNER1 (no project function used)."""
import numpy as np, json, re, math, collections, sys
P='/Users/overlord/Projects/AXIOM/results/'; I='/private/tmp/claude-501/s/723110316957/scratchpad/inner/'
Q=json.load(open(P+'STRIP1/questions2.json'))['Q']; T=json.load(open(P+'MATCH1/texts.json')); N=len(Q); assert N==206
STOP=None
def words(t):
    from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS as W
    out=[]
    for w in re.findall('[a-z]{3,}',t.lower()):
        if w in W: continue
        w=re.sub(r'(ations?|ings?|ed|es|s|ly|al|ity)$','',w) if len(w)>5 else re.sub('s$','',w)
        out.append(w)
    return out
field=[q['field'] for q in Q]; card=[('L' if q['card'] in('007','181') else q['card']) for q in Q]
oth=np.array([[field[i]!=field[j] for j in range(N)] for i in range(N)]); right=np.array([[card[i]==card[j] and i!=j for j in range(N)] for i in range(N)])&oth
links=collections.defaultdict(list)
for i,q in enumerate(Q): links[q['card']].append(i)
assert all(len(v)==2 for v in links.values())
dec=[c for c,(a,b) in links.items() if not set(words(Q[a]['shown']))&set(words(Q[b]['shown']))]
decs=[i for c in dec for i in links[c]]; devs=[i for i in range(N) if i not in set(decs)]
def place(M):
    Z=np.where(oth,M,-np.inf); b=np.where(right,Z,-np.inf).max(1); return (Z>b[:,None]).sum(1)+1
def cos(X):
    X=X-X.mean(0); X=X/np.linalg.norm(X,axis=1,keepdims=True); return X@X.T
def tfidf(L):
    d=[collections.Counter(words(t)) for t in L]; df=collections.Counter(w for x in d for w in x); V={w:i for i,w in enumerate(df)}
    M=np.zeros((N,len(V)))
    for i,x in enumerate(d):
        for w,n in x.items(): M[i,V[w]]=(1+math.log(n))*(math.log((1+N)/(1+df[w]))+1)
    M/=np.maximum(np.linalg.norm(M,axis=1,keepdims=True),1e-12); return M@M.T
def links_test(a,b):
    """a,b boolean arrays over 206 sides"""
    u=v=0
    for c in dec:
        d=sum(int(a[i])-int(b[i]) for i in links[c]); u+=d>0; v+=d<0
    n=u+v; return u,v,sum(math.comb(n,k) for k in range(u,n+1))/2**n
if __name__=='__main__':
    print('links deciding',len(dec),'sides',len(decs),'choice sides',len(devs))
    A={k:np.load(I+k+'.npy',mmap_mode='r') for k in('bare','plain','name','bare_mixed','plain_mixed')}
    r={(k,l):place(cos(np.array(A[k][:,l],dtype=np.float64))) for k in A for l in range(45)}
    m=[np.mean(1/r['bare',l][devs]) for l in range(45)]; L=int(np.argmax(m)); print('step',L,'mrr',round(m[L],4),'next best',sorted(((round(x,4),l) for l,x in enumerate(m)),reverse=True)[:8])
    f={k:r[k,L]<=5 for k in A}; f['step0']=r['bare',0]<=5
    wb,wp=place(tfidf(T['bare']))<=5,place(tfidf(T['plain']))<=5
    for k,v in list(f.items())+[('words bare',wb),('words plain',wp)]: print(k,int(v[decs].sum()),'of',len(decs),'| all',int(v.sum()))
    print('V1',links_test(f['bare'],wb),'V2',links_test(f['bare'],f['bare_mixed']),'plain/words',links_test(f['plain'],wp),'plain order',links_test(f['plain'],f['plain_mixed']))
    print('every step: l, bare, mixed, V1 (u,v,p), V2 (u,v,p)')
    for l in range(45):
        b,x=r['bare',l]<=5,r['bare_mixed',l]<=5; a,c=links_test(b,wb),links_test(b,x); print(l,int(b[decs].sum()),int(x[decs].sum()),a[0],a[1],round(a[2],3),'|',c[0],c[1],round(c[2],4))
    np.savez('/private/tmp/claude-501/s/723110316957/scratchpad/review_inner1/ranks.npz',wb=wb,wp=wp,**{f'{k}__{l}':v for (k,l),v in r.items()})
