"""Small LaTeX subset to exact polynomials. No evaluation of source code."""
from pathlib import Path
import hashlib,sqlite3,zlib,re
import sympy as s
from collections import Counter

FIELDS=set('math.DS math-ph physics.class-ph physics.flu-dyn eess.SY math.AP math.OC physics.optics math.NA astro-ph.EP cond-mat.soft physics.plasm-ph math.CA'.split())
DB=Path(__file__).resolve().parents[3]/'AXIOM-Library/data/pass.db'
GREEK='alpha beta gamma delta epsilon varepsilon eta theta kappa lambda mu nu xi pi rho sigma tau phi varphi omega'.split()
# No subscript, explicit time dependence or implicit numerical parameters.
DER=r"(?:\\dot\s*(?:\{\s*([A-Za-z])\s*\}|([A-Za-z]))|([A-Za-z])\s*(?:'|\\prime|\^\{\\prime\})|\\[dt]?frac\s*\{\s*d\s*([A-Za-z])\s*\}\s*\{\s*d\s*([A-Za-z])\s*\})"
HEAD=re.compile(DER+r'(?:\s*\(\s*t\s*\))?\s*=')
MATH=re.compile(r'(?<!\\)\$([^$]{1,1400})(?<!\\)\$')
TOKEN=re.compile(r'\\[A-Za-z]+|(?:\d+\.\d+|\.\d+|\d+)|[a-zA-Z]|[^\s]')


class Skip(Exception):
    pass


def need(test,why='unsupported'):
    if not test:
        raise Skip(why)


def rhs(text,states,time):
    need(not re.search(r'\d(?:\s|\\[,!; ])+\d',text))
    text=re.sub(r'\\(?:,|!|;|:| )',' ',text)
    text=re.sub(r'\\(?:cdot|times)\b','*',text)
    text=text.replace('−','-')
    text=re.sub(r'\\(?:left|right)\b','',text)
    need(not re.search(r'[a-zA-Z]{4,}',re.sub(r'\\[a-zA-Z]+',' ',text)))
    need(not re.search(r'(?i)sin|cos|tan|ln|exp|log',text))
    for st in states:
        text=re.sub(r'(?<![A-Za-z\\])'+st+r'\(\s*'+time+r'\s*\)',st,text)
    need(not re.search(r'[a-zA-Z]\s*\(\s*[a-zA-Z]\s*\)',text))
    tokens=TOKEN.findall(text)
    need(len(tokens)<=72 and text.count('^')<=6,'size')
    tokens.append('END')
    def take():
        return tokens.pop(0)
    def atom(power=True):
        a=take()
        if a in ('{','(','['):
            v=expression()
            need(take()=={'(':')','{':'}','[':']'}[a])
        elif a in (r'\frac',r'\dfrac',r'\tfrac'):
            need(tokens[0]=='{')
            num=atom(False)
            need(tokens[0]=='{')
            den=atom(False)
            need(den.is_Rational and den!=0,'division')
            v=num/den
        elif a[0].isdigit() or a[0]=='.':
            need(len(a)<=8 and a!='.')
            v=s.Rational(a)
        else:
            need((len(a)==1 and a.isalpha() and a!=time) or
                 (a.startswith('\\') and a[1:] in GREEK),'symbol')
            v=s.Symbol(a.lstrip('\\'))
        if power and tokens[0]=='^':
            take()
            group=tokens[0]=='{'
            if group:
                take()
            e=take()
            need(e in '123456' and len(e)==1 and (v.is_Symbol or v.is_Rational),'power')
            if group:
                need(take()=='}')
            v=v**int(e)
        return v
    def term():
        v=atom()
        while tokens[0] not in ('END','}',')',']','+','-'):
            if tokens[0]=='/':
                take()
                den=atom()
                need(den.is_Rational and den!=0 and tokens[0] in ('END','}',')',']','+','-'),'division')
                v/=den
            else:
                if tokens[0]=='*':
                    take()
                v*=atom()
        return v
    def expression():
        neg=take() if tokens[0] in ('+','-') else '+'
        v=term()
        if neg=='-':
            v=-v
        while tokens[0] in ('+','-'):
            op=take()
            b=term()
            v=v+b if op=='+' else v-b
        return v
    v=expression()
    need(tokens==['END'])
    need(v!=0 and len(v.free_symbols)<=7 and s.count_ops(v)<45,'size')
    v=v.expand()
    need(len(s.Add.make_args(v))<=16,'size')
    return v


def parse(block):
    q=re.sub(r'\\begin\{(?:array|aligned|alignedat|cases|split|matrix|align\*?|equation\*?)\}(?:\[\])?(?:\{[lcr0-9 ]+\})?',' ',block)
    q=re.sub(r'\\end\{(?:array|aligned|alignedat|cases|split|matrix|align\*?|equation\*?)\}',' ',q)
    q=re.sub(r'\\(?:label|tag)\{[^{}]*\}|\\(?:displaystyle|nonumber|notag|quad|qquad)\b',' ',q)
    q=re.sub(r'\\(?:left|right)(?:\\[{}]|\.)',' ',q)
    q=q.replace('&','').strip()
    hits=list(HEAD.finditer(q))
    need(len(hits) in (2,3),'count')
    need(not q[:hits[0].start()].strip(),'prefix')
    letters=[next(v for v in m.groups()[:4] if v is not None) for m in hits]
    need(len(set(letters))==len(hits),'repeat')
    times={m.group(5) or 't' for m in hits}
    need(len(times)==1 and not times.intersection(letters),'clock')
    time=times.pop()
    values=[]
    for j,m in enumerate(hits):
        part=q[m.end():hits[j+1].start() if j+1<len(hits) else len(q)]
        need(not re.search(r'\\dot\b|\\[dt]?frac\s*\{d[A-Za-z]\}|[A-Za-z]\s*\'',part),'extra')
        part=re.sub(r'(?:\s|[,.;]|\\{2,}(?:\[[^\]]{0,8}\])?)+$','',part)
        values.append(rhs(part,letters,time))
    X=list(map(s.Symbol,letters))
    for a in X:
        reach={a}
        for _ in X:
            for z,f in zip(X,values):
                if z in reach:
                    reach.update(f.free_symbols.intersection(X))
        need(len(reach)==len(X),'disconnected')
    return X,values


def blocks(txt):
    group=[]
    for m in MATH.finditer(txt):
        if group and (m.start()-group[-1].end()>22 or
                      not re.fullmatch(r'[\s,;:]*',txt[group[-1].end():m.start()])):
            yield group[0].start(),group[-1].end(), ' , '.join(z[1] for z in group)
            group=[]
        group.append(m)
    if group:
        yield group[0].start(),group[-1].end(), ' , '.join(z[1] for z in group)


def source():
    db=sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)
    ids={d:(field,ref,dg) for d,field,ref,dg in db.execute(
        "select id,field,ref,digest from docs where kind='full' and id>49134")
         if field in FIELDS or field.startswith('nlin.')}
    last=None
    for doc,start,b in db.execute('select doc,start,text from spans order by id'):
        if doc not in ids:
            continue
        if doc!=last:
            if last is not None:
                yield last,*ids[last],txt
            txt=''
            last=doc
        assert len(txt)==start
        txt+=zlib.decompress(b).decode()
    yield last,*ids[last],txt


def corpus(stats):
    for d,field,ref,dg,txt in source():
        assert hashlib.sha256(txt.encode()).hexdigest()==dg
        stats['docs']+=1
        for start,end,block in blocks(txt):
            if block.count('=')<2 or len(re.findall(DER,block))<2:
                continue
            stats['raw']+=1
            try:
                X,F=parse(block)
            except Skip as exc:
                stats['skip '+str(exc)]+=1
                continue
            stats['accepted']+=1
            yield [d,field,ref,start,end],X,F
