"""Gate K2 of research/designs/WIPE.md, section 6.  python3 -I experiments/laws_ways.py scratch/laws/full_entries.json [split]   split (added after the first count): numbered files are not merged"""
import sys,json,re,collections,numpy as np
d=json.load(open(sys.argv[1])); n=4694; ix=lambda s:int(re.fullmatch(r'Equation(\d+)',s)[1])-1; big=lambda *a:max(a)>=n
print('kinds of entry',collections.Counter((k,e['proven'],v.get('finite') if isinstance(v,dict) else None) for e in d for k,v in e['variant'].items()))
def way(f):
    f=f.removeprefix('equational_theories/').removesuffix('.lean'); m=re.match(r'Generated/([^/]+)',f); return 'Generated/'+m[1] if m else (f if sys.argv[2:]==['split'] else re.sub(r'\d+$','',f))
A=np.eye(n,dtype=np.float32); F={}; skip=0
for e in d:
    v=e['variant']
    if not e['proven']: continue
    if 'implication' in v:
        q=v['implication']
        if q.get('finite'): continue
        a,b=ix(q['lhs']),ix(q['rhs'])
        if big(a,b): skip+=1
        else: A[a,b]=1
    elif 'facts' in v:
        q=v['facts']
        s=[i for i in map(ix,q['satisfied']) if i<n]; r=[i for i in map(ix,q['refuted']) if i<n]; F.setdefault(way(e['filename']),[]).append((s,r))
        # a finite table refutes for infinite tables too
while True:   # everything that follows
    B=((A@A)>0).astype(np.float32)
    if (B==A).all(): break
    A=B
imp=A>0; print('laws',n,'| implied pairs without A=A:',int(imp.sum())-n,'| entries with larger laws skipped',skip)
def full(fs):   # obeys s, s=>a: obeys a; breaks r, b=>r: breaks b
    S=np.zeros((len(fs),n),np.float32); R=S.copy()
    for i,(s,r) in enumerate(fs): S[i,s]=1; R[i,r]=1
    S=((S@A)>0).astype(np.float32); R=((R@A.T)>0).astype(np.float32); return (S.T@R)>0
SMALL={'Generated/All4x4Tables','Generated/TrivialBruteforce','SmallMagmas'}; print('small tables found under',sorted(SMALL&set(F)))
base=np.zeros((n,n),bool)
for w in SMALL&set(F): base|=full(F[w])
cnt=np.zeros((n,n),np.int16); M={}
for w in F:
    if w not in SMALL: M[w]=np.packbits(m:=full(F[w])&~base); cnt+=m
ref=base|(cnt>0); print('refuted',int(ref.sum()),'| contradictions',int((ref&imp).sum()),'| settled together',int(ref.sum()+imp.sum())-n,'of 22,028,942')
rem=cnt>0; print('refuted by small tables',int(base.sum()),'| remainder',int(rem.sum()),'pairs, laws touched',int((rem.any(0)|rem.any(1)).sum()))
rows=[]
for w,m in M.items(): m=np.unpackbits(m,count=n*n).reshape(n,n)>0; rows.append((int((m&(cnt==1)).sum()),int(m.sum()),w))
rows.sort(reverse=True); print('U =',sum(r[1]>0 for r in rows),'| N =',sum(r[0]>0 for r in rows)); print('only this way | any | way')
for r in rows: print('%8d %8d  %s'%r)
