"""Exploratory rational search on frozen planar formulas. No dynamic evaluation."""
from pathlib import Path
import sqlite3,zlib,json,sys,time,itertools
import sympy as s
from extract import DB,blocks,parse
from find import lie


def inputs():
    rows=[json.loads(line) for line in (Path(__file__).resolve().parents[2]/'results/KEEP/scan.log').read_text().splitlines() if line.startswith('[[')]
    c=sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)
    papers={}
    seen=set()
    for (doc,_,ref,i,j),row in rows:
        key=tuple(row['X']+row['F'])
        if key in seen:
            continue
        seen.add(key)
        if doc not in papers:
            papers[doc]=''.join(zlib.decompress(b).decode() for (b,) in
                              c.execute('select text from spans where doc=? order by start',(doc,)))
        [(a,b,text)]=list(blocks(papers[doc][i:j]))
        assert (a,b)==(0,j-i)
        X,F=parse(text)
        assert list(map(str,F))==row['F'] and list(map(str,X))==row['X']
        if len(X)==2 and all(v.free_symbols<=set(X) for v in F):
            yield ref,i,X,F,row
    assert len(seen)==31


def search(X,F):
    x,y=X
    f,g=F
    def deg(p):
        return int(s.Poly(p,x,y).total_degree())
    factors={}
    for v in (f,g,f*f+g*g):
        for p,m in s.factor_list(v,x,y)[1]:
            if p not in factors and deg(p)<=4:
                co,rem=s.div(lie(p,X,F),p,x,y,domain='QQ')
                if rem==0:
                    factors[p]=co
    mon=[x**k*y**(d-k) for d in range(5) for k in range(d+1)]
    derivatives=[lie(a,X,F) for a in mon]
    def candidates(q=1,co=0,start=0):
        yield q,co
        for i,(p,c) in enumerate(factors.items()):
            if i>=start and deg(q)+deg(p)<=4:
                yield from candidates(q*p,co+c,i)
    hits={}
    count=0
    base=False
    for Q,R in candidates():
        count+=1
        cols=[s.Poly(d-h*R,x,y).as_dict() for h,d in zip(mon,derivatives)]
        rows=sorted(set().union(*cols))
        A=s.Matrix([[c.get(e,0) for c in cols] for e in rows])
        for v in A.nullspace():
            rat=s.cancel(sum(a*b for a,b in zip(v,mon))/Q)
            if not rat.free_symbols:
                continue
            if Q==1:
                base=True
            assert s.cancel(lie(rat,X,F))==0
            assert all(s.cancel(rat.diff(a))!=0 for a in X)
            assert s.cancel(lie(rat,X,[f,-g]))!=0
            d=max(map(deg,rat.as_numer_denom()))
            hits[str(rat)]=d
    return dict(factors=list(map(str,factors)),tried=count,base=base,
                best=min(((deg,k) for k,deg in hits.items()),default=None))


def controls():
    x,y=s.symbols('x y')
    for f,g,want in [(x**2-y**2,2*x*y,2),
                     ((x-2)**3-3*(x-2)*y*y,3*(x-2)**2*y-y**3,4),
                     (y,-x,2),(x,s.Integer(1),None)]:
        row=search([x,y],[f,g])
        print(row)
        assert (row['best'][0] if row['best'] else None)==want
    h=y/(x*x+y*y)
    assert s.cancel(lie(h,[x,y],[x**2-y**2,2*x*y+1]))!=0


if __name__=='__main__':
    if sys.argv[1:]==['controls']:
        controls()
    else:
        t=time.perf_counter()
        for ref,offset,X,F,old in inputs():
            r=search(X,F)
            assert r['base']==(old['degree']<5)
            print(json.dumps([ref,offset,old['sign'],r]),flush=True)
        print('seconds',round(time.perf_counter()-t,5))
    print('PASS')
