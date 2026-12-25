# prints numbers only; no passage, no title
import json,re,sys,collections
sys.dont_write_bytecode=True; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/oeis')
try:
    from words import reserved,fields
    S='/private/tmp/claude-501/s/723110316957/scratchpad/links/'
    P=['mathematically equivalent to','mathematically identical to','formally identical to','formally equivalent to','mathematical analogy','formal analogy','can be mapped onto','same mathematical structure']
    ST=[r'mathematic\w*\W+equivalen\w*',r'mathematic\w*\W+identi\w*',r'formal\w*\W+identi\w*',r'formal\w*\W+equivalen\w*',r'mathematic\w*\W+analog\w*',r'formal\w*\W+analog\w*',r'\bmap\w*\W+on\W*to\b|can\W+be\W+map\w*',r'same\W+mathematic\w*\W+structur\w*']
    def text(w):
        d=w.get('abstract_inverted_index') or {}; return re.sub(r'\s+',' ',' '.join(t for _,t in sorted((i,t) for t,I in d.items() for i in I)))
    def rx(ph): return re.compile(r'\b'+re.escape(ph).replace(r'\ ',r'[\s-]+')+r'\b',re.I)
    def passage(w,ph):
        r=rx(ph); t=re.sub(r'<[^>]+>','',w.get('title') or ''); a=re.sub(r'<[^>]+>','',text(w)); Z=re.split(r'(?<=[.!?])\s+(?=[A-Z(])',a)
        for i,z in enumerate(Z):
            if r.search(z): return t,' '.join(Z[max(0,i-1):i+2])
        return (t,a[:300]) if r.search(t) else None
    print('phrase: drawn unique | abstract | no abstract | exact | exact with no abstract (title only) | abstract but not exact | of these with a stem variant | left | multi-phrase papers (exact / stem)')
    tot=collections.Counter(); allids=collections.Counter(); far=collections.defaultdict(list); exids=collections.Counter(); keptids=set()
    for k,ph in enumerate(P):
        W=json.load(open(S+f'draw{k}.json'))['results']; c=collections.Counter()
        c['uniq']=len({w['id'] for w in W})
        for w in W:
            allids[w['id']]+=1; ab=bool(w.get('abstract_inverted_index')); p=passage(w,ph); full=(w.get('title') or '')+' '+text(w)
            c['abs']+=ab; c['noabs']+=not ab; c['exact']+=bool(p); c['exact_noabs']+=bool(p) and not ab
            if ab and not p: c['miss']+=1; c['miss_stem']+=bool(re.search(ST[k],full,re.I))
            if not ab and not p: c['noabs_title_stem']+=bool(re.search(ST[k],full,re.I))
            if p:
                exids[w['id']]+=1; s=p[0]+' . '+p[1]; kept=not reserved(s); c['left']+=kept
                if kept: keptids.add(w['id'])
                far[kept].append(len(fields(s)[0])); c['mx']+=sum(bool(rx(x).search(full)) for x in P)>1; c['ms']+=sum(bool(re.search(x,full,re.I)) for x in ST)>1
        print(k,[c[x] for x in('uniq','abs','noabs','exact','exact_noabs','miss','miss_stem','left','mx','ms')]); tot+=c
    print('sum',dict(tot)); print('papers drawn under two phrases:',sum(v>1 for v in allids.values()),'; with exact passage twice:',sum(v>1 for v in exids.values()))
    for kept in(True,False):
        L=far[kept]; print('kept' if kept else 'removed',len(L),'passages; naming words of >=2 outside fields:',sum(x>=2 for x in L),round(sum(x>=2 for x in L)/len(L),3),'; >=1:',round(sum(x>=1 for x in L)/len(L),3),'; mean',round(sum(L)/len(L),2))
    K=json.load(open(S+'key.json')); acc={'126','127','142','144','179','201'}
    d=[(x['card'] in acc,len(fields(x['title']+' . '+x['passage'])[0])) for x in K if x['kind']=='drawn']; print('kept passages: accepted among those with >=2 outside fields',sum(a for a,f in d if f>=2),'of',sum(f>=2 for a,f in d),'; with <2',sum(a for a,f in d if f<2),'of',sum(f<2 for a,f in d))
    print('kept cards that hit the reserved list again (should be 0):',sum(bool(reserved(x['title']+' . '+x['passage'])) for x in K)); print('cards with an empty passage:',[x['card'] for x in K if not x['passage'].strip()])
    m=[x for x in K if x['kind']=='drawn' and x['times']>1]; print('kept cards with times>1:',[(x['card'],x['times']) for x in m])
except Exception as e: print('error type only:',type(e).__name__)
