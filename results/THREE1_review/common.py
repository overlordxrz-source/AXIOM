import json,re,numpy as np,collections
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS as SW
ROOT='/Users/overlord/Projects/AXIOM/'; R=ROOT+'results/HOLE1/'
S=json.load(open(R+'stories.json'));NEAR=json.load(open(R+'notes.json'));FAR=json.load(open(R+'far.json'))
key=lambda x:(x['kind'],x['version'])
FK=[key(f) for f in FAR]; KINDS=list(S)
def st(w): return re.sub(r'(ations?|ings?|ed|es|s|ly|al|ity)$','',w) if len(w)>5 else re.sub(r's$','',w)
toks=lambda t:[st(w) for w in re.findall(r'[a-z]{3,}',t.lower()) if w not in SW]
def tfidf(fit,*sets):
    df=collections.Counter(w for t in fit for w in set(toks(t))); voc={w:i for i,w in enumerate(sorted(df))}; n=len(fit)
    idf=np.array([np.log((1+n)/(1+df[w]))+1 for w in voc]); out=[]
    for T in sets:
        M=np.zeros((len(T),len(voc)))
        for i,t in enumerate(T):
            for w,c in collections.Counter(toks(t)).items():
                if w in voc: M[i,voc[w]]=(1+np.log(c))*idf[voc[w]]
        out.append(M/np.maximum(np.linalg.norm(M,axis=1,keepdims=True),1e-12))
    return out
def ci(v,t=None):
    v=np.asarray(v,float); v=v[~np.isnan(v)]; n=len(v); t=2.201 if t is None else t; h=t*v.std(ddof=1)/n**.5
    return '%.3f [%.3f, %.3f] n=%d'%(v.mean(),v.mean()-h,v.mean()+h,n)
def dc(m): return m-m.mean(0)-m.mean(1,keepdims=True)+m.mean()
def before(g,b):
    g=np.atleast_1d(g); return np.mean([(x>b).mean()+.5*(x==b).mean() for x in g])
unit=lambda a:a/np.linalg.norm(a,axis=1,keepdims=True)
