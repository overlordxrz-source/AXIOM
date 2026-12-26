from worlds import *; sys.path.insert(0,B); import importlib,io,contextlib
m=importlib.import_module(sys.argv[1])
for w,seeds,kw in(('fieldtwins',range(1,13),dict(fs=8.)),('yes',range(0,2),dict(s=.6))):
    for sd in seeds:
        b=io.StringIO()
        with contextlib.redirect_stdout(b): y=m.test(G(states(w,sd,3,**kw)),19)
        t=b.getvalue().splitlines(); print(sys.argv[1],w,sd,'V1','YES' if y else 'no',*[' '.join(l.split()[:-2]) for l in t if l.startswith(('  trained  ','  untrained  '))],[l for l in t if 'shuffled laws: mean' in l][0].strip(),'|',[l for l in t if l.startswith('V1')][0].split('laws: ')[1],flush=True)
