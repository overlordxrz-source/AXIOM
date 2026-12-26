import json,re,collections,math
from own import *
import numpy as np
M=P+'MATCH1/'; plan=json.load(open(M+'plan.json'))
def parse(f,arm):
    hit=np.zeros(N,bool); lines={}; short=[]
    for x in json.load(open(M+f)):
        if not x['id'].startswith(arm+'_'): continue
        g=plan['groups'][int(x['id'].split('_')[-1])-1]; got={}
        for ln in str(x['text']).replace('\\n','\n').splitlines():
            m=re.match(r'\D*(\d+)\s*\|(.*)',ln)
            if m: got.setdefault(int(m[1]),[int(z) for z in re.findall(r'\d+',m[2])][:5])
        for j,q in enumerate(g['A']):
            pk=[g['B'][z-1] for z in got.get(j+1,[]) if 1<=z<=len(g['B'])]
            if len(set(pk))<5: short.append((q,len(set(pk))))
            hit[q]=any(right[q][p] for p in pk)
    return hit,short
h={}
for arm,f in(('name','picks_names.json'),('plain','picks.json'),('bare','picks.json')):
    h[arm],s=parse(f,arm); print(arm,'found of 158:',int(h[arm][decs].sum()),'| all',int(h[arm].sum()),'| short lines',[(q,k,'deciding' if q in decs else 'not deciding',{a:bool(h[a][q]) for a in h}) for q,k in s])
for q,k in parse('picks_names.json','name')[1]: print('short',q,{a:bool(h[a][q]) for a in h},Q[q]['card'],Q[q]['shown'])
print('bare/names',links_test(h['bare'],h['name']),'plain/names',links_test(h['plain'],h['name']),'bare/plain',links_test(h['bare'],h['plain']))
tail=lambda u,v:sum(math.comb(u+v,k) for k in range(u,u+v+1))/2**(u+v)
print('one link changed: 20-9 %.4f, 20-10 %.4f, 21-10 %.4f, 22-9 %.4f, 21-8 %.4f'%(tail(20,9),tail(20,10),tail(21,10),tail(22,9),tail(21,8)))
d=np.array(decs); a,b=h['name'][d],h['bare'][d]; print('of 158: both',int((a&b).sum()),'names only',int((a&~b).sum()),'bare only',int((b&~a).sum()),'neither',int((~a&~b).sum())); a,b=h['name'][d],h['plain'][d]; print('plain: both',int((a&b).sum()),'names only',int((a&~b).sum()),'plain only',int((b&~a).sum()))
rng=np.random.default_rng(0)
def boot(x,y,B=20000):
    z=np.array([sum(int(x[i])-int(y[i]) for i in links[c]) for c in dec]); t=z[rng.integers(0,len(z),(B,len(z)))].sum(1)/158*100; return round(z.sum()/158*100,1),np.percentile(t,[2.5,97.5]).round(1),round(float((t>0).mean()),3)
print('bare minus names, points (95%, share above 0)',boot(h['bare'],h['name'])); print('plain minus names',boot(h['plain'],h['name']))
z=np.load('ranks.npz'); print('INNER1 inside minus words bare',boot(z['bare__42']<=5,z['wb'])); print('inside minus words plain',boot(z['plain__42']<=5,z['wp'])); print('inside as written minus mixed bare',boot(z['bare__42']<=5,z['bare_mixed__42']<=5))
x=z['bare__42']<=5; y=z['wb']; print('inside and words bare: both',int((x&y)[d].sum()),'inside only',int((x&~y)[d].sum()),'words only',int((y&~x)[d].sum()))
# bootstrap of the step choice over the 24 links
nd=[c for c in links if c not in dec]; R=np.array([[np.mean([1/z[f'bare__{l}'][i] for i in links[c]]) for c in nd] for l in range(45)]); idx=rng.integers(0,24,(5000,24)); ch=R[:,idx].mean(2).argmax(0); c=collections.Counter(ch.tolist()); print('step chosen in resamples of the 24 links',c.most_common(8))
print('V2 p<=.05 in share of resamples',sum(n for l,n in c.items() if links_test(z[f'bare__{l}']<=5,z[f'bare_mixed__{l}']<=5)[2]<=.05)/5000,'V1',sum(n for l,n in c.items() if links_test(z[f'bare__{l}']<=5,z['wb'])[2]<=.05)/5000)
F=re.compile(r'A holds.*?\\n\\n|Below.*?\\n\\n')
for f in('find.js','find_names.js'): t=open(M+f).read(); i=t.find('Part A holds'); print(f,t[i-20:i+620])
