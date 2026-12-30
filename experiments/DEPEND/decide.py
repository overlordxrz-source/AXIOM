"""Surface evidence for variation. No labels or corpus metadata as features."""
import json,re,sys,time


def plain(t):
    t=re.sub(r'\\[dt]?frac\s*\{\s*d\s*(\w)\s*\}\s*\{\s*d\s*(\w)\s*\}',r' d\1/d\2 ',t)
    t=re.sub(r'\\(?:left|right|nonumber|displaystyle)\b|\\[][()]',' ',t)
    t=re.sub(r'\s+',' ',t)
    return t


def classify(a,mask=False):
    # The equation is hidden from the evidence search. Keep a slot for
    # a following "where ..." or a preceding "constant ..." declaration.
    t,y,params=a['time'],a['state'],a['other']
    if not params:
        return 'F','F','F',{}
    context='' if mask else plain(a['before']+' [EQUATION] '+a['after'])
    adjacent='F' if re.search(r'(?i)\bconstant\b',context) else 'U'
    reasons={}
    binding=True
    for v in params:
        name=r'\b'+v+r'\b'
        const=r'(?i:constant|fixed|unchanging)'
        bound=(name+r'\s+(?i:is|being|denotes|represents|remains|is assumed to be)\s+'
               r'(?:(?i:a|an|the|positive|negative|nonzero|given|real)\s+)*'+const+r'\b')
        bind=bool(re.search(bound,context))
        binding &= bind
        yes=[('binding',bound),
             ('named',r'\b'+const+r'\s+'+name+r'(?!\s*\()'),
             ('numeric',name+r'\s*=\s*[+-]?[0-9]+(?:\.[0-9]+)?(?=\s*[,.;)]|\s+(?:and|is|in|for)\b)'),
             ('held',r'(?i:hold|holding|keeping|kept)\s+'+name+r'\s+'+const+r'\b'),
             ('group',r'(?i:constants)\s+'+name+r'\s*(?:,|and\b)')]
        no=[('function',name+r'\s*\(\s*['+t+y+r']\s*\)'),
            ('derivative',r'\bd'+v+r'\s*/\s*d['+t+y+r']\b(?!\s*=\s*0\b)'),
            ('definition',name+r'\s*=\s*[^.,;=\n\]]{0,32}?\b['+t+y+r']\b'),
            ('variable',name+r'\s+(?i:varies|changes|depends|is a function)\b')]
        evidence=[k for k,p in no if re.search(p,context)]
        allow=[k for k,p in yes if re.search(p,context)]
        reasons[v]=('V',evidence) if evidence else ('F',allow) if allow else ('U',[])
    labels={v[0] for v in reasons.values()}
    return 'V' if 'V' in labels else 'U' if 'U' in labels else 'F','F' if binding else 'U',adjacent,reasons


def control():
    data=dict(time='s',state='y',other='a',before='',after='')
    for t,want in [(r'where \(a\) is a positive constant.', 'F'),
                   (r'for a constant \(a\).','F'),
                   (r'where \(a=s+\xi\).','V'),
                   (r'where \(b\) is a constant.', 'U'),
                   (r'where \(a\) is a constant but \(a(s)\) is shown.','V'),
                   (r'\(\frac{da}{ds}=-a\)','V')]:
        case=dict(data,after=t)
        assert classify(case)[0]==want and classify(case,True)[0]=='U',t
    assert classify(dict(data,other='ab',after='a is constant.'))[0]=='U'


if __name__=='__main__':
    control()
    start=time.perf_counter()
    n=0
    with open(sys.argv[1]) as f:
        for line in f:
            a=json.loads(line)
            label,bind,anywhere,reasons=classify(a)
            masked=classify(a,True)[0]
            assert masked==('U' if a['other'] else 'F')
            print(json.dumps([a['doc'],a['start'],a['field'],a['key'],a['other'],
                              label,bind,anywhere,masked,reasons]))
            n+=1
    assert n==110
    print('PASS',n,'seconds',round(time.perf_counter()-start,5))
