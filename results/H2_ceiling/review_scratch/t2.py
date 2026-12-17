import sys,time,numpy as np; from rev import *; from experiments.h2_ceiling import new_laws,OLD
def rivals(d,m=16): return dict(scaleML=scaleML(d,m),two_zu=twonum(d,m,'zu'),two_y=twonum(d,m),grid=gridEB(d,m))
if __name__=='__main__':
    T={}
    for tag,(L,s0) in dict(old=(OLD,8700),new=(new_laws(),8801)).items():
        for i,(k,l) in enumerate(L.items()):
            d=generate(s0+i,l); A=lambda mu:act(d['z'],d['beta'],mu); f=A(d['u']); V=dict(told=A(told(d,l)[0]),broad=A(broad(d,(16,))[16]),scale=A(scale(d,16)))
            for n,m in (('two_y',twonum),('zu',lambda d,m:twonum(d,m,'zu')),('ML',scaleML),('grid',gridEB)):
                t=time.time(); mu=m(d,16); T[n]=T.get(n,0)+time.time()-t; V[n]=A(mu)
            print(f'{k:8s}',' '.join(f'{n} {(v-f).mean():+.3f}' for n,v in V.items()),'| broad-two_y %+.3f [%+.3f] broad-grid %+.3f [%+.3f] grid-scale %+.3f [%+.3f]'%(*st(V['broad']-V['two_y']),*st(V['broad']-V['grid']),*st(V['grid']-V['scale'])),'| block128 b-s %+.3f [%+.3f] (iid [%+.3f])'%(*stb(V['broad']-V['scale']),st(V['broad']-V['scale'])[1]),flush=True)
            np.savez(sys.argv[1]+f'/W_{tag}_{k}.npz',fixed=f,**V)
    print({k:v/20 for k,v in T.items()},'s per law')
