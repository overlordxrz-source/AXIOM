# family together with the files whose named blocks it needs; only the family's own lines are cut. Also reports hits where either answer is an error
import sys,runpy,os
sys.argv=['b2.py','small.lst','0','999','soft']
g=runpy.run_path('b2.py'); strip,ask=g['strip'],g['ask']
P=[p for p in open('samples.lst').read().split('\n') if p]
for f,need in (('archive',['zip']),('cafebabe',['mach']),('msooxml',[]),('zip',['archive'])):
    n,a,b=strip(f); extra=''.join(strip(x)[1] for x in need)
    x,e,er=ask(a+extra,f+'.xa',P); y,e2,er2=ask(b+extra,f+'.xb',P)
    h=[p for p in P if x.get(p.encode())!=y.get(p.encode())]; errh=[p for p in h if b'ERROR' in x[p.encode()] or b'ERROR' in y[p.encode()]]
    print(f,need,'hits',len(h),'of which error',len(errh),'errors',er,er2,'warn',e,e2,flush=True)
    if f=='cafebabe': print(h[:5])
    open(f'm_soft/{f}.xhits','w').write('\n'.join(h))
