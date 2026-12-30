"""Narrow grammar for exploratory extraction. Review source notation manually. Library text is data, never Python."""
import re,sqlite3,zlib
from pathlib import Path
import sympy as s
from maps import x

DER=r'\\[dt]?frac\s*\{\s*d\s*([a-zA-Z])\s*\}\s*\{\s*d\s*([a-zA-Z])\s*\}'
EQ=re.compile(r'\\\[(.*?)\\\]|\\\((.*?)\\\)',re.S)
db=Path(__file__).resolve().parents[3]/'AXIOM-Library/data/pass.db'


def records():
    c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
    for doc,title,author,url,digest in c.execute(
            "select id,title,author,url,digest from docs where kind='textbook' and field='math'"):
        yield doc,title,author,url,digest


def texts(ids):
    c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
    last=None
    for doc,start,blob in c.execute("select doc,start,text from spans order by id"):
        if doc not in ids:
            continue
        if doc!=last:
            if last is not None:
                yield last,t
            last=doc
            t=''
        assert len(t)==start
        t+=zlib.decompress(blob).decode()
    if last is not None:
        yield last,t


class Skip(Exception):
    pass


def require(test,reason='grammar'):
    if not test:
        raise Skip(reason)


def parse(form, *, return_names=False):
    hits=list(re.finditer(DER,form))
    require(len(hits)==1 and form.count('=')==1,'multiple')
    y,t=hits[0].groups()
    require(y!=t and len(form)<=144,'scope')
    require('@' not in form,'notation')
    require(not re.search(r'\d(?:\s|\\[,;! ])+\d',form),'notation')
    f=re.sub(DER,'@',form)
    f=re.sub(r'\\(?:label|tag)\{[^{}]*\}|\\(?:nonumber|displaystyle|left|right)\b|\\[,;! ]','',f)
    f=re.sub(r'\\(?:cdot|times)\b','*',f).replace('−','-').replace(' ','').strip().rstrip('.,')
    f=f.replace(y+'('+t+')',y)
    f=re.sub(r'\\[dt]?frac\b','#',f)
    require('#' not in form)
    require(t not in f,'time-or-command')
    require(re.fullmatch(r'[#@a-zA-Z0-9=(){}+*^/\s-]+',f) is not None,'notation')
    require(not re.search(r'[a-zA-Z]{3}|[a-zA-Z]\(|[a-zA-Z]d|d[a-zA-Z]',f),'function')
    deriv=s.Symbol('D0')
    variables={y:x,'@':deriv}
    tokens=re.findall(r'\d+|\S',f)+['!']
    require(len(tokens)<65 and f.count('^')<=4,'size')
    def take():
        return tokens.pop(0)
    def atom(allow_power=True):
        a=take()
        if a=='#':
            require(tokens[0]=='{')
            num=atom(False)
            require(tokens[0]=='{')
            den=atom(False)
            require(den!=0 and not den.has(deriv),'denominator')
            v=num/den
        elif a in '({':
            v=expr()
            require(take()==(')' if a=='(' else '}'))
        elif a.isdigit():
            require(len(a)<=4,'size')
            v=s.Integer(a)
        else:
            require(a.isalpha() or a=='@')
            if a not in variables:
                variables[a]=s.Symbol('a'+str(len(variables)-2))
            v=variables[a]
        if allow_power and tokens[0]=='^':
            take()
            brace=tokens[0]=='{'
            if brace:
                take()
            sign=-1 if brace and tokens[0]=='-' and take() else 1
            e=take()
            require(e.isdigit() and (brace or len(e)==1) and 1<=int(e)<=6,'power')
            if brace:
                require(take()=='}')
            require(not v.has(deriv) and s.count_ops(v)<7,'power')
            v=v**(sign*int(e))
        return v
    def term():
        v=atom()
        while tokens[0] not in '+-=)}!':
            if tokens[0]=='/':
                take()
                den=atom()
                require(den!=0 and not den.has(deriv),'denominator')
                v=v/den
                require(tokens[0] in '+-=)}!','slash')
            else:
                if tokens[0]=='*':
                    take()
                v*=atom()
        return v
    def expr():
        sign=take() if tokens[0] in '+-' else '+'
        v=term()
        if sign=='-':
            v=-v
        while tokens[0] in '+-':
            op=take()
            w=term()
            v=v+w if op=='+' else v-w
        return v
    lhs=expr()
    require(take()=='=')
    rhs=expr()
    require(tokens==['!'])
    g=lhs-rhs
    coeff=g.diff(deriv)
    require(coeff!=0 and not coeff.has(deriv),'not-linear')
    law=s.cancel(-g.subs(deriv,0)/coeff)
    require(law!=0 and not law.has(s.zoo,s.nan),'zero')
    require(max(s.degree(p,x) for p in law.as_numer_denom())<=8 and
            len(law.free_symbols-{x})<=3,'size')
    if return_names:
        return law,{symbol:key for key,symbol in variables.items() if key!='@'}
    return law
