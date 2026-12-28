import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('own_read.py').read())
D=[r for r in load('../natural_cases.json') if r['p'] not in EX]; P=pred(D)
def bill(r,m): return r['c'][m] if r['ok'][m] else r['c'][m]+min(r['c'][k] for k in('table','middle','cutoff'))
for k in (1,3,5,10,20,50,100):
    s=gm([(k*bill(r,q)+r['mc']*r['n'])/(k*r['c'][r['w']]) for r,q in zip(D,P)]); t=gm([r['c']['table']/r['c'][r['w']] for r in D]); print(k,'structure x%.2f  table always x%.2f'%(s,t))
