import numpy as np, itertools as it, os, sys
from classes import cl,nd,fd
names={3:'and',60:'xor',1:'and3',105:'xor3',23:'maj',27:'choice',7:'a&(b|c)',6:'a&(b^c)',24:'alleq',22:'ex2of3',25:'c25',30:'c30'}
ks=sorted(names); assert sorted(k for k in cl if nd(k)>=2)==ks
def A(p,k): return np.fromfile(f'out/{p}_{k}',dtype=np.uint8).astype(int)
lift=lambda h:sum(((h>>(i&7))&1)<<i for i in range(16))
for p in sys.argv[1:] or ['g','w1','w0','y']:
    B=A(p,-1); have=[k for k in ks if os.path.exists(f'out/{p}_{k}')]; D={k:A(p,k) for k in have}
    print(f'== price {p}: mean {B.mean():.3f} max {B.max()} parity {B[0x6996]} missing',[names[k] for k in ks if k not in have])
    best=np.min([D[k] for k in have],0); bc=np.min([D[k]+B[lift(k)] for k in have],0); bc1=np.min([D[k]+B[lift(k)]-1 for k in have],0)
    for k in have:
        d=B-D[k]; c=B[lift(k)]; print(f'  {names[k]:8s} def {c:2d} shortens {(d>0).sum():6d} {(d>0).mean():.1%} mean saving(all) {d.mean():.3f} charged {(d>c).sum():6d} {(d>c).mean():.1%} tie {(d==c).mean():.1%} def-1: {(d>c-1).mean():.1%} max net {(d-c).max()}')
    print(f'  best: uncharged {(best<B).mean():.2%} ({(best<B).sum()}) charged {(bc<B).mean():.2%} ({(bc<B).sum()}) with def-1 {(bc1<B).mean():.2%}; without class 7: {(np.min([D[k]+B[lift(k)] for k in have if k!=7],0)<B).mean():.2%}; mean net saving when helper optional {np.maximum(B-bc,0).mean():.3f}')
