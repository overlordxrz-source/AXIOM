"""LAYER1: how much does the trained map gain over the tuned untrained one in made-up worlds, without the lots (fast)?   calibrate.py OUT WORLD:STRENGTH:FIRSTSEED:HOWMANY ..."""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import layer2 as M; from multiprocessing import get_context
G=M.prepare(M.frame())
def job(j): w,a,s=j; H=dict(G); H['S']=M.world(w,s,a,G); return dict(world=w,strength=a,seed=s,**M.test(H,-1,say=lambda *x:0,workers=1))
if __name__=='__main__':
    J=[(w,a,int(s)+i) for w,a,s,n in (x.split(':') for x in sys.argv[2:]) for i in range(int(n))]
    with get_context('fork').Pool(8) as P: R=P.map(job,J,chunksize=1)
    json.dump(R,open(sys.argv[1],'w'),default=float,indent=0)
    for k in dict.fromkeys((r['world'],r['strength']) for r in R):
        Q=[r for r in R if (r['world'],r['strength'])==k]; m=lambda f:sum(r[f] for r in Q)/len(Q); g=[r['gain'] for r in Q]
        print(f'{k[0]:8s}{k[1]:>4s}: {len(Q):3d} worlds | untrained {m("un"):.3f} (first five {m("un5"):.3f}) | gain mean {m("gain"):+.3f} ({min(g):+.3f} to {max(g):+.3f}), with any part left out {m("least"):+.3f} | V1 (without lots) {sum(r["v1"] for r in Q)} | LAW {sum(r["law"] for r in Q)}, without the same-kind rivals {sum(r["v1"] and r["kind_without_rivals"]<=.05 for r in Q)}',flush=True)
