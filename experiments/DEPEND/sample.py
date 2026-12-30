"""Reconstruct local windows. No textbook prose in committed results."""
from pathlib import Path
import hashlib,json,re,sys,sqlite3
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'RELAY'))
from read import db,DER,EQ,parse,Skip,texts


def variables(f):
    y,t=re.search(DER,f).groups()
    g=re.sub(DER,'',f)
    g=re.sub(r'\\(?:label|tag)\{[^{}]*\}|\\[a-zA-Z]+','',g)
    return y,t,''.join(sorted(set(re.findall('[a-zA-Z]',g))-{y,t}))


def windows():
    c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
    ids=dict(c.execute("select id,field from docs where kind='textbook' and field in ('phys','geo','eng','stats')"))
    base=Path(__file__).resolve().parents[2]/'results/RELAY/scan.log'
    dev={(a[1],a[2]) for line in base.read_text().splitlines() if line.startswith('["source"') for a in [json.loads(line)]}
    found=set()
    for doc,txt in texts(set(ids)|{d for d,i in dev}):
        for m in EQ.finditer(txt):
            f=m[1] or m[2] or ''
            if '=' not in f or not re.search(DER,f):
                continue
            try:
                law=parse(f)
            except Skip:
                continue
            y,t,params=variables(f)
            assert len(params)==sum(s.name!='x' for s in law.free_symbols),(doc,m.start(),f,law)
            if doc not in ids:
                assert (doc,m.start()) in dev
                found.add((doc,m.start()))
            elif not params:
                continue
            before=txt[max(0,m.start()-600):m.start()]
            after=txt[m.end():m.end()+600]
            key=hashlib.sha256(repr((before,f,after)).encode()).hexdigest()[:16]
            yield dict(doc=doc,start=m.start(),field=ids.get(doc,'dev'),key=key,
                       before=before,formula=f,after=after,state=y,time=t,other=params)
    assert found==dev and len(found)==48


if __name__=='__main__':
    records=list(windows())
    unique={a['key']:a for a in records if a['field']!='dev'}
    with open(sys.argv[1],'x') as out:
        for a in records:
            print(json.dumps(a,ensure_ascii=False),file=out)
    with open(sys.argv[2],'x') as out:
        for k,a in unique.items():
            print(json.dumps({tag:a[tag] for tag in ['key','before','formula','after','state','time','other']},ensure_ascii=False),file=out)
    print('all',len(records),'transfer unique',len(unique))
