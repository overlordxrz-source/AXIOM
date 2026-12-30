"""One fixed collection. Predictions first, direct verification second."""
import hashlib,json,re,time
from collections import Counter
import sympy as s
from read import records,texts,EQ,DER,parse,Skip
from maps import transport,predict,degree,direct,x

def words(t):
    return Counter(re.findall('[a-z]+',t.lower()))


def cosine(a,b):
    return sum(a[k]*b[k] for k in a)/(sum(v*v for v in a.values())*sum(v*v for v in b.values()) or 1)**.5


def emit(tag,*args):
    print(json.dumps([tag,*args],ensure_ascii=False,default=str),flush=True)


def collect():
    docs={d:(title,author,url,digest) for d,title,author,url,digest in records()}
    stats=Counter()
    laws={}
    donor={}
    for d,txt in texts(set(docs)|{834,6383}):
        if d in (834,6383):
            donor[d]=txt
            continue
        stats['docs']+=1
        title,author,url,digest=docs[d]
        assert hashlib.sha256(txt.encode()).hexdigest()==digest
        for match in EQ.finditer(txt):
            f=match[1] or match[2] or ''
            if '=' not in f or not re.search(DER,f):
                continue
            stats['candidates']+=1
            try:
                law=parse(f)
            except Skip as exc:
                stats['skip '+str(exc)]+=1
                continue
            stats['accepted']+=1
            laws.setdefault(law,(d,title))
            emit('source',d,match.start(),f,law,title,url)
    assert 'v=v_0+at' in donor[834] and r'y(t) = y_0 \, e^{-\kappa t}' in donor[6383]
    assert stats['docs']==len(docs) and stats['candidates']==sum(v for k,v in stats.items() if k.startswith('skip ') or k=='accepted')
    emit('funnel',stats,len(laws))
    return laws


def main():
    start=time.perf_counter()
    laws=collect()
    split=time.perf_counter()
    hist=Counter()
    predictions=[]
    for law,(doc,title) in laws.items():
        w=words(title)
        rival='exp' if cosine(w,words('Forward Euler Method'))>cosine(w,words('Motion Equations for Constant Acceleration in One Dimension')) else 'line'
        kind,h,c=transport(law)
        hist[kind]+=1
        affine=not law.diff(x,2)
        assert not affine or h is not None
        emit('map',doc,law,kind,h,c,degree(h) if h is not None else None,rival,bool(affine))
        if h is None:
            continue
        hist['words']+=rival==kind
        hist['affine']+=int(affine)
        hist['nonaffine '+kind]+=int(not affine)
        predictions.append((law,h,c,kind))
    solved=time.perf_counter()
    tests=[]
    for law,h,c,kind in predictions:
        params={a:s.Integer(2+i) for i,a in enumerate(sorted(law.free_symbols-{x},key=str))}
        f,g,k=[v.subs(params) for v in (law,h,c)]
        for p in range(1,13):
            vals=[v.subs(x,p) for v in (f,g,k,g.diff(x))]
            if all(t.is_Rational for t in vals) and all(vals[i]!=0 for i in [0,2,3]):
                pred=predict(kind,g,k,p)
                tests.append((f,p,pred))
                emit('prediction',law,f,p,pred)
                break
        else:
            emit('skip-evaluation',law)
    fixed=time.perf_counter()
    for f,p,pred in tests:
        assert direct(f,p)==pred,(f,p,pred,direct(f,p))
    stop=time.perf_counter()
    yes=len(predictions)
    gate=(min(hist['nonaffine exp'],hist['nonaffine line'])>0 and yes<len(laws)
          and yes>max(hist['words'],hist['exp'],hist['line']) and len(tests)==yes)
    emit('scores',hist,'predictions',len(tests),'of',yes,'gate',gate)
    emit('seconds',*[round(b-a,5) for a,b in zip([start,split,solved,fixed],[split,solved,fixed,stop])])
    print('PASS')

if __name__=='__main__':
    main()
