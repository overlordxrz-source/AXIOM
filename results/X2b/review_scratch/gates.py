import json,statistics as st
R=[json.loads(l) for l in open('results/X2b/main/net.jsonl')];S={(r['table'],r['entries']):r for r in map(json.loads,open('results/X2b/main/sym.jsonl')) if r['kind']=='sym'}
F=[r for r in R if r['kind']=='fit'];B=[r for r in R if r['kind']=='body'];A=('Z48','Z2xZ24','Z4xZ12')
print(len(F),len({(r['seed'],r['table'],r['frac'],r['arm']) for r in F}),[b['final_held'] for b in B])
def q(arm,f):return [r for r in F if r['arm']==arm and r['frac']==f and r['table'] in A]
def ok(arm,f):return sum(r['held']>=.9 for r in q(arm,f))
al=next((f for f in(.15,.2,.25,.3,.4) if ok('ALIGN',f)>=8),None);sc=next((f for f in(.4,.55,.7) if ok('SCRATCH',f)>=8),None)
sn=min(m for m in(40,60,80,120,160,230,460,691) if all(S[t,m]['GROUP']['complete']>=95 for t in A))
print('need',al,sc,sn)
g=dict(B1=all(S[t,160]['GROUP']['complete']>=95 for t in A),B2=all(S[t,230]['GROUP']['refuted']>=99 for t in('D24','isotope','comm_isotope')),
B3=all(S[t,460]['ISOTOPE']['complete']>=95 for t in('isotope','comm_isotope')) and S['D24',460]['ISOTOPE']['refuted']>=99,B4=ok('ALIGN',.4)>=8,B5=ok('SCRATCH',.4)<8,
B6='undefined->miss' if None in(al,sc) else '?',B7='undefined->miss' if al is None else sn<=al*2304/2,B8=(S['near1',230]['GROUP']['refuted']<=50 and S['near48',230]['GROUP']['refuted']>=99),B9=not any(r['accept'] for r in F if r['table']=='near48'))
print(g)
m=lambda a,f,k:st.mean(r[k] for r in q(a,f))
b=1152;bs=st.mean(x['charged_steps']*1152 for x in B)
for f in(.55,.7):print('conditional ALIGN .4 vs SCRATCH',f,'examples',b/(int(f*2304)-921),'with stop half',2304/(int(f*2304)-921),'example-steps',bs/(m('SCRATCH',f,'example_steps')-m('ALIGN',.4,'example_steps')),'body es',bs)
print('cap-bound:',{(a,f):(sum(r['ran']==(2000 if a=='ALIGN' else 10000) for r in q(a,f)),sum(r['step']>=(1750 if a=='ALIGN' else 9250) for r in q(a,f))) for a,f in(('ALIGN',.4),('SCRATCH',.4),('SCRATCH',.55))})
for r in q('SCRATCH',.4)+[r for r in q('SCRATCH',.55) if r['held']<.9]: print(r['seed'],r['table'],r['frac'],r['curve'][3::4])
for s in(3201,3202,3203): print(s,[(r['frac'],round(st.mean(x['held'] for x in q('ALIGN',r['frac']) if x['seed']==s),3)) for r in F if r['seed']==s and r['arm']=='ALIGN' and r['table']=='Z48'])
import numpy as np
from experiments import x2_groups as G,x2b_run as X
for s in(3201,3202,3203):
    p=np.random.default_rng(s+1).permutation(2304);v=p[:921][:307];f=p[:921][307:];h=p[921:]
    fs={(i%48)*48+i//48 for i in f};print(s,'mirror share of held at .4: %.3f'%np.mean([i in fs for i in h]),'overlaps',len(set(v)&set(f)),len(set(h)&set(f)),len(set(h)&set(v)))
    T=X.tables(s);bt,bh=G.split(48,.5,s);print('  body holds',len(bt),len(bh),'near48 altered',(lambda a:a)(48*4/2304))
    print({k:(bool((t==t.T).all()),all(len(set(r))==48 for r in t) and all(len(set(c))==48 for c in t.T)) for k,t in T.items()})
import sys;sys.path.insert(0,sys.argv[1]);import mysym
from experiments import x2b_sym as Y
d=n=0
for s in range(25):
    T=X.tables(50000+s)
    for t in T:
        for c in(40,60,120,230):
            idx=G.split(48,1.,60000+s)[0][:c];u=Y.solve(T[t],idx,'GROUP');w=mysym.solve(T[t],idx);n+=1;d+=(u['refuted']!=w[0]) or (u['pred']!=w[1]).any()
print('cellwise compare on registered samples',n,'disagreements',d)
