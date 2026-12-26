"""LAYER1, controls on made-up states: how often does the program say YES when no law is in the states, and when a weak or strong one is?   calib.py STRENGTH:SEEDS,...   (2 splits, 19 shuffles: V1 needs every shuffle below)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import layer1 as L, numpy as np, io, contextlib
L.SPLITS=2
class Serial:
    def __enter__(s): return s
    def __exit__(s,*a): pass
    def map(s,f,x,chunksize=1): return [f(y) for y in x]
def go(a):
    import multiprocessing as m; st,seed=a; old=m.get_context
    m.get_context=lambda k:type('C',(),{'Pool':staticmethod(lambda n:Serial())}); b=io.StringIO()
    with contextlib.redirect_stdout(b): y=L.planted(seed,st,19)
    m.get_context=old; t=b.getvalue().splitlines(); return st,seed,y,[l.split()[-3] for l in t if l.startswith(('  trained  ','  untrained  '))],t
if __name__=='__main__':
    import multiprocessing as mp
    with mp.get_context('fork').Pool(3) as P:
        for st,seed,y,v,t in P.imap_unordered(go,[(float(s),i) for s,n in (z.split(':') for z in sys.argv[1].split(',')) for i in range(int(n))]): print('strength',st,'seed',seed,'V1','YES' if y else 'no','| trained, untrained',*v,'|',next(l for l in t if l.startswith('V1')).split('laws: ')[1],flush=True)
