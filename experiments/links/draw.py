"""LINKS1: counts and random draws from OpenAlex, passages cut out and filtered blindly. python3 -B draw.py SCRATCH practice|draw|cards
Raw answers and passages stay in SCRATCH (outside the repository). Printed: counts only. No key, no name, one request at a time, at most 2 MB over the wire in all."""
import sys,json,re,os,time,random,urllib.parse,subprocess,collections
S,what=sys.argv[1:3]; os.makedirs(S,exist_ok=True); sys.path.insert(0,'../oeis'); from words import reserved
P=['mathematically equivalent to','mathematically identical to','formally identical to','formally equivalent to','mathematical analogy','formal analogy','can be mapped onto','same mathematical structure']
SEED,N,CAP=20261225,70,2_000_000; B=S+'/bytes.json'
def get(url,f):
    if os.path.exists(f): return json.load(open(f))
    used=json.load(open(B)) if os.path.exists(B) else 0; assert used<CAP-150_000,('limit of bytes near',used)
    r=subprocess.run(['curl','-sS','-m','60','--compressed','-A','research-reader/1.0','-w','%{http_code} %{size_download}','-o',f+'.part',url],capture_output=True,text=True); code,size=r.stdout.split(); json.dump(used+int(size),open(B,'w'))
    assert code=='200',('refused',code); os.rename(f+'.part',f); time.sleep(1.5); return json.load(open(f))
def draw(ph,n,tag):
    q=urllib.parse.quote(f'title_and_abstract.search:"{ph}"',safe=':'); return get(f'https://api.openalex.org/works?filter={q}&sample={n}&seed={SEED}&per-page={n}&select=id,doi,title,abstract_inverted_index,publication_year,primary_topic',f'{S}/{tag}.json')
def count(ph,tag): 
    q=urllib.parse.quote(f'title_and_abstract.search:"{ph}"',safe=':'); return get(f'https://api.openalex.org/works?filter={q}&per-page=1&select=id',f'{S}/{tag}_n.json')['meta']['count']
def text(w):
    d=w.get('abstract_inverted_index') or {}; L=[(i,t) for t,I in d.items() for i in I]; return re.sub(r'\s+',' ',' '.join(t for _,t in sorted(L)))
def passage(w,ph):   # -> title + sentence with the phrase + one on each side, or None
    r=re.compile(r'\b'+re.escape(ph).replace(r'\ ',r'[\s-]+')+r'\b',re.I); t=re.sub(r'<[^>]+>','',w.get('title') or ''); a=re.sub(r'<[^>]+>','',text(w)); Z=re.split(r'(?<=[.!?])\s+(?=[A-Z(])',a)
    for i,z in enumerate(Z):
        if r.search(z): return t,' '.join(Z[max(0,i-1):i+2])
    return (t,a[:300]) if r.search(t) else None
def look(phrases,n,tag):
    out=[]; print('phrase | papers in the catalogue | drawn | with an abstract | exact phrase found | left after the reserved words')
    for k,ph in enumerate(phrases):
        c=count(ph,f'{tag}{k}'); W=draw(ph,n,f'{tag}{k}')['results']; ex=[(w,passage(w,ph)) for w in W]; ex=[(w,p) for w,p in ex if p]; ok=[(w,p) for w,p in ex if not reserved(p[0]+' . '+p[1])]
        hit=collections.Counter(f for w,p in ex for f in reserved(p[0]+' . '+p[1])); print(f'{ph} | {c} | {len(W)} | {sum(bool(w.get("abstract_inverted_index")) for w in W)} | {len(ex)} | {len(ok)}   lost to: {dict(hit.most_common(4))}',flush=True)
        for w,p in ok:
            full=(w.get('title') or '')+' '+text(w); m=sum(bool(re.search(r'\b'+re.escape(x).replace(r'\ ',r'[\s-]+')+r'\b',full,re.I)) for x in phrases)
            out.append(dict(id=w['id'],doi=w.get('doi'),phrase=k,times=max(1,m),N=c,n=len(W),title=p[0],passage=p[1],year=w.get('publication_year')))
    print('bytes over the wire:',json.load(open(B))); json.dump(out,open(f'{S}/{tag}_rows.json','w')); return out
if what=='practice': look(['bears a formal resemblance to'],20,'practice')
if what=='draw': look(P,N,'draw')
if what=='cards':
    R=json.load(open(S+'/draw_rows.json')); L=[]; seen={}
    for r in R:
        if r['id'] in seen: continue
        seen[r['id']]=1; L.append(dict(kind='drawn',**r))
    L+=[dict(kind='planted '+k,title=t,passage=p) for k,t,p in json.load(open('planted.json'))]
    for x in L:
        if x['kind']!='drawn': assert not reserved(x['title']+' . '+x['passage']),(x['title'],reserved(x['title']+' . '+x['passage']))
    random.Random(77).shuffle(L); key=[]
    with open(S+'/cards.txt','w') as h:
        for i,x in enumerate(L): x['card']=str(100+i); key.append(x); h.write(f"### CARD {x['card']}\nTITLE: {x['title']}\nPASSAGE: {x['passage']}\n\n")
    json.dump(key,open(S+'/key.json','w')); print('cards:',collections.Counter(x['kind'] for x in L),'characters',os.path.getsize(S+'/cards.txt'))
