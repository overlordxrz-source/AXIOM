"""Scores P1-P8 as written in FORECAST.md."""
import json, numpy as np
R=[json.loads(l) for i in (0,1) for l in open(f'results/X6/count/main/run{i}.jsonl')]; B={}
for r in R: B.setdefault(r['table'],[]).append(r)
assert all(sorted(r['seed'] for r in v)==list(range(6600,6610)) for v in B.values()) and len(B)==14
m=lambda t,f: round(float(np.mean([f(r) for r in B[t]])),3); n=lambda t,f: sum(bool(f(r)) for r in B[t]); Z='Z2xZ24'
print('table: first map unseen | scope acc | always hit | precision when it speaks, coverage | law+shift | after peel: law, law+shift, scope')
for t in B: print(f"{t:10s} {m(t,lambda r:r['unseen'])} | {m(t,lambda r:r['scope_acc'])} | {m(t,lambda r:r['always_hit'])} | {m(t,lambda r:r['precision'] or 0)}, {m(t,lambda r:r['coverage'])} | {m(t,lambda r:r['with_shift'])} | {m(t,lambda r:r['peeled']['law_alone'])}, {m(t,lambda r:r['peeled']['law_plus_shift'])}, {m(t,lambda r:r['peeled']['scope_acc'])} | one-to-one {n(t,lambda r:r['one_to_one'])}")
print('P1 typo 10%: unseen>=.99 in',n('typo:.1',lambda r:r['unseen']>=.99),'; 20%:',n('typo:.2',lambda r:r['unseen']>=.99),'(need 8)')
print('P2 Z2xZ24 map >= .70 unseen in',n(Z,lambda r:r['unseen']>=.7),'; after peel',n(Z,lambda r:r['peeled']['law_alone']>=.7),'(need 8)')
print('P3 scope >= .95:',{t:(n(t,lambda r:r['scope_acc']>=.95),'of those with map >= .7:',n(t,lambda r:r['scope_acc']>=.95 and r['unseen']>=.7)) for t in (Z,'region')},'peeled',{t:n(t,lambda r:r['peeled']['scope_acc']>=.95) for t in (Z,'region')})
print('P4 scattered: scope minus always hit',m('scattered',lambda r:r['scope_acc']-r['always_hit']))
print('P5 law+shift >= .95 unseen:',n(Z,lambda r:r['with_shift']>=.95),'peeled',n(Z,lambda r:r['peeled']['law_plus_shift']>=.95),'best',max(r['peeled']['law_plus_shift'] for r in B[Z]))
print('P6 rival right on Z2xZ24',m(Z,lambda r:r['rival_right']),'refuses',{t:n(t,lambda r:r['rival_refuses']) for t in B})
print('P7 leftover one constant (share >= .99):',n(Z,lambda r:r['leftover_one_shift']>=.99),'mean share',m(Z,lambda r:r['leftover_one_shift']))
T=[r['truth'] for r in B[Z]]; print('P8a best found by fit >= correct map:',sum(t['best_found_law']>=t['law']-1e-9 for t in T),'; P8b correct ranked above:',sum(t['law_plus_shift']>t['best_found_law_plus_shift'] for t in T)); [print('  ',{k:round(v,3) for k,v in t.items()}) for t in T]
print('region per seed',[(round(r['unseen'],2),round(r['scope_acc'],2)) for r in B['region']]); print('typo .2 / scattered unseen',[round(r['unseen'],2) for r in B['typo:.2']],[round(r['unseen'],2) for r in B['scattered']])
print('seam repair: mean agreement before/after',{t:(m(t,lambda r:r['seam']['before']),m(t,lambda r:r['seam']['after'])) for t in B}); print('seconds',round(sum(r['sec'] for r in R)))
