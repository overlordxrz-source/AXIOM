import json,re,sys
import os; sys.path.insert(0,'../../../experiments/oeis'); from words import reserved; os.makedirs('/tmp/axiom_recheck',exist_ok=True)
r=json.load(open('result.json')); s=r['set']; d=r['dict']['pairs']
# dictionary: the checker's repair, rows 1 2 5 6 9 10 11 14 18 19 and unsure item 3, shortened
D='''ONE is the question about data arrays, TWO the question about spins.
- A data array | a spin.
- The two memory banks | the two directions, up and down. Which bank goes with which direction does not matter.
- Two arrays of a pair lie in different banks | two spins of a pair are opposite.
- Two arrays of a pair lie in the same bank | two spins of a pair are alike.
- A pair read in the same instruction (cycles saved if in different banks) | a pair with a negative coupling.
- A pair read through one shared address counter (cycles lost if in different banks) | a pair with a positive coupling.
- The number of cycles of a pair | the size of the coupling J without its sign. If a pair changes from same to different, ONE changes by that number once, TWO by twice the size of J.
- A saving missed or a loss suffered | a pair that is not content.
- Net saving of a placement | total energy of a state, with the direction reversed: more net saving means less energy. The two match up to a fixed shift, a factor of 2 and the sign; they are not equal.
- Asked for: the largest net saving | asked for: the lowest total energy.
No partner: no single array belongs to a particular spin; the numbers and the patterns of pairs differ. The zero level differs, too: in ONE a pair in the same bank counts 0, in TWO every pair counts plus or minus J.'''
old=s['far']['solution']; a='Flip one spin and change the signs of all its couplings: every energy term stays the same. The product of signs round a closed chain stays too, since a flipped spin on it alters two of its links. If all links of a chain are content, flipping its down spins makes all signs positive. So a chain with an odd number of negative couplings has at least one violated link.'
assert old.count(a)==1
b='Walk round a closed chain of pairs. If every link is content, the direction changes at each negative coupling and stays at each positive one. Back at the start it must be the direction you began with, so the number of changes is even. A chain with an odd number of negative couplings therefore has at least one violated link.'
s['far']['solution']=old.replace(a,b)
s['false_relative']['source']+=' (the source gives this method only for the case without conflicts)'
out={k:s[k] for k in('problem','far','near','false_relative')}; out['dictionary']=D
json.dump(out,open('/tmp/axiom_recheck/set.json','w'),indent=1)
for k,v in out.items():
    for f in(('question','solution') if k!='dictionary' else (None,)):
        t=v[f] if f else v; print(k,f or '',len(t.split()),'words, reserved:',reserved(t))
# own check: read the numbers out of the question texts and try every case
import itertools
def pairs(t,sign): return [(x,y,sign*int(n)) for x,y,n in re.findall(r'\b([A-L])-([A-L]) (\d+)',t)]
for k in('problem','near'):
    q=out[k]['question']; i=q.index('Cycles lost'); E=pairs(q[:i],1)+pairs(q[i:],-1); V=sorted({x for e in E for x in e[:2]}); best=max((sum(w for x,y,w in E if m[x]!=m[y]),c) for c in itertools.product((0,1),repeat=len(V)-1) for m in [dict(zip(V,(0,)+c))])[0]; print(k,len(V),'arrays',len(E),'pairs, best',best,'stated',out[k]['answer'])
E=[(x,y,int(n)) for x,y,n in re.findall(r'\b([ab]\d)-([ab]\d) ([+-]\d+)',out['far']['question'])]; V=sorted({x for e in E for x in e[:2]}); print('far',len(V),'spins',len(E),'pairs, lowest',min(sum(-J if m[x]==m[y] else J for x,y,J in E) for c in itertools.product((0,1),repeat=len(V)) for m in [dict(zip(V,c))]),'stated',out['far']['answer'])
