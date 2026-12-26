from worlds import *; 
sys.path.insert(0,B); import layer1_masked as m; m.SE=np.array([[bool(set(a)&set(b)) for b in EN] for a in EN])
import io,contextlib
for prog,nme in((m,'one-entry pairs left out'),):
    for w,sd,kw in(('entry',0,dict(s=1.)),('entry',1,dict(s=1.)),('entry',2,dict(s=1.)),('yes',0,dict(s=.6)),('yes',1,dict(s=.6)),('author',0,dict(s=5.)),('batch',0,dict(s=2.)),('fields',0,dict(fs=8.))):
        if prog is L and w in('entry',): continue
        b=io.StringIO()
        with contextlib.redirect_stdout(b): y=prog.test(G(states(w,sd,3,**kw)),19)
        t=b.getvalue().splitlines(); print(nme,w,sd,kw,'V1','YES' if y else 'no',*[' '.join(l.split()[:-2]) for l in t if l.startswith(('  trained  ','  untrained  '))],[l for l in t if 'shuffled laws: mean' in l][0].strip(),'|',[l for l in t if l.startswith('V1')][0].split('laws: ')[1],flush=True)
