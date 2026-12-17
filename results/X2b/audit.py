"""X2b recount with separate code, plus labelled post hoc lines."""
import json, numpy as np
N=[json.loads(l) for l in open('results/X2b/main/net.jsonl')]; F=[r for r in N if r['kind']=='fit']; A=('Z48','Z2xZ24','Z4xZ12')
for arm in ('ALIGN','SCRATCH'):
    for f in sorted({r['frac'] for r in F if r['arm']==arm}):
        q=[r for r in F if r['arm']==arm and r['frac']==f and r['table'] in A]
        print(arm,f,'entries',q[0]['examples'],'held>=.9:',sum(r['held']>=.9 for r in q),'of',len(q),'mean %.3f'%np.mean([r['held'] for r in q]),'accepted',sum(r['accept'] for r in q),'mean steps %d'%np.mean([r['ran'] for r in q]),'mean example-steps %.2fM'%(np.mean([r['example_steps'] for r in q])/1e6))
print('ALIGN accepted fits, held:',[round(r['held'],3) for r in F if r['arm']=='ALIGN' and r['accept']])
print('ALIGN by body at .4:',{s:round(np.mean([r['held'] for r in F if r['arm']=='ALIGN' and r['frac']==.4 and r['seed']==s and r['table'] in A]),3) for s in (3201,3202,3203)},'body steps',{r['seed']:r['charged_steps'] for r in N if r['kind']=='body'})
S=[json.loads(l) for l in open('results/X2b/main/sym.jsonl')][:-1]
for k in ('GROUP',): print('smallest entries with >=95/100 complete',{t:min(r['entries'] for r in S if r['table']==t and r[k]['complete']>=95) for t in A}); print('mean cpu seconds for one trial, both solvers and probes: %.2f'%np.mean([r['cpu']/100 for r in S if r['entries']==120]))
