"""Scores S1-S8 as written in FORECAST.md. Written before the counted output was opened."""
import json, numpy as np
R=[json.loads(l) for i in (0,1) for l in open(f'results/X6/switch/run{i}.jsonl')]; B={}
for r in R: B.setdefault(r['table'],[]).append(r)
assert len(B)==10 and all(sorted(r['seed'] for r in v)==list(range(6700,6710)) for v in B.values())
ok=lambda r: r['unseen']>=.99; n=lambda t,f=ok: sum(bool(f(r)) for r in B[t])
for t,v in B.items():
    v.sort(key=lambda r:r['seed']); print(f"{t:10s} solved {n(t)}/10 | unseen",[round(r['unseen'],3) for r in v],'| val min-max',round(min(r['val'] for r in v),3),round(max(r['val'] for r in v),3),'| extra bits',sorted({round(r['extra_bits'],1) for r in v}),'| first found at try',sorted(r['found_at'] for r in v),'| true rows found',round(float(np.mean([r['rows_match'] for r in v])),2) if 'rows_match' in v[0] else '')
for s,t,k in (('S1','D24',8),('S2','Z2xZ24',8),('S3','Dic12',8),('S4','switch',8),('S5','D24:.1',8)): print(s,t,n(t),'need',k,'HIT' if n(t)>=k else 'MISS')
c=n('clean'),n('clean',lambda r:r['extra_bits']<=2.0); print('S6 clean solved',c[0],'(need 9), described with nothing extra',c[1],'HIT' if c[0]>=9 and c[1]==10 else 'MISS')
f=[r['val'] for t in ('isotope','random') for r in B[t]]; print('S7 floors: max validation',round(max(f),3),'HIT' if max(f)<.1 else 'MISS')
K=[r for t in B for r in B[t] if 'true_bits' in r]; beaten=[(r['table'],r['seed'],round(r['bits'],1),round(r['true_bits'],1),round(r['unseen'],3)) for r in K if r['bits']<r['true_bits']-1e-6]; longer=[(r['table'],r['seed'],round(r['bits'],1),round(r['true_bits'],1),round(r['unseen'],3)) for r in K if r['bits']>r['true_bits']+1e-6]
print('S8 shorter than the true account:',beaten,'| longer (search failed):',longer,'HIT' if all(b[4]>=.99 for b in beaten) else 'MISS')
print('CPU s',round(sum(r['sec'] for r in R)))
