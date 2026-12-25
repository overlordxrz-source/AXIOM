# reads only the final texts, parses the numbers back and tries every case
import json,re,itertools
from gen import free
from words import reserved
S=json.load(open('set.json'))
def parse(t):
    a=re.search(r'Cycles saved.*?: (.*)\.',t).group(1);b=re.search(r'Cycles lost.*?: (.*)\.',t).group(1)
    f=lambda s:[(x[0],x[1],int(x[2])) for x in re.findall(r'(\w)-(\w) (\d+)',s)]
    return f(a),f(b)
def two(sv,ls,names):
    v={}
    for bits in itertools.product((0,1),repeat=len(names)-1):
        s=dict(zip(names,(0,)+bits));t=sum(w for a,b,w in sv if s[a]!=s[b])-sum(w for a,b,w in ls if s[a]!=s[b]);v.setdefault(t,[]).append(s)
    return v
def anyn(sv,ls,names):
    i={x:k for k,x in enumerate(names)};E={}
    for a,b,w in sv:E[(i[a],i[b])]=w
    for a,b,w in ls:E[(i[a],i[b])]=-w
    r=free(len(names),E);return r[0]
def loops(sv,ls,chain):
    d={frozenset((a,b)):1 for a,b,w in sv};d.update({frozenset((a,b)):0 for a,b,w in ls})
    return sum(d[frozenset(x)] for x in zip(chain,chain[1:]+chain[0]))
for k,n in (('problem',12),('near',9),('false_relative',10)):
    sv,ls=parse(S[k]['question']);nm='ABCDEFGHIJKL'[:n]
    assert set(nm)=={x for t in sv+ls for x in t[:2]}
    v=two(sv,ls,nm);m=max(v);f=anyn(sv,ls,nm);ok=(f if k=='false_relative' else m)==int(S[k]['answer'])
    print(k,'pairs',len(sv),len(ls),'savings',sum(w for *_,w in sv),'two banks',m,'reached by',len(v[m]),'of',2**(n-1),'any number of banks',f,'stated',S[k]['answer'],'OK' if ok else 'WRONG')
    print('  distinct values',len(v),'group',''.join(sorted(x for x,y in v[m][0].items() if y)),'top values',sorted(v)[-12:])
    for c in re.findall(r'\b[A-L]{3,6}\b',S[k]['solution']): print('  chain',c,loops(sv,ls,c))
t=S['far']['question'];J=[(a,b,int(c)) for a,b,c in re.findall(r'([ab]\d)-([ab]\d) ([+-]\d+)',t)];nm=sorted({x for j in J for x in j[:2]})
en={}
for bits in itertools.product((1,-1),repeat=10):
    s=dict(zip(nm,bits));en.setdefault(-sum(c*s[a]*s[b] for a,b,c in J),[]).append(s)
m=min(en);print('far',len(J),'strengths',sum(abs(j[2]) for j in J),'lowest',m,'reached by',len(en[m]),'of 1024','stated',S['far']['answer'],'OK' if m==int(S['far']['answer']) else 'WRONG',[x for x,y in en[m][0].items() if y==1])
# link: weight = -J, energy = sum(w) - 2*cut
W=[(a,b,-c) for a,b,c in J];cut=max(sum(w for a,b,w in W if s[a]!=s[b]) for ss in en.values() for s in ss);print('link check',sum(w for *_,w in W)-2*cut==m)
for k,v in S.items():
    for f in ('question','solution'): print(k,f,'reserved',reserved(v[f]))
