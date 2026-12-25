import io,contextlib
src=open('toys.py').read().split("for K,q in((12,8)")[0].split("pr('a)")[0]
src2=open('toys.py').read();i=src2.index('def pilot');j=src2.index("for K,q in((12,8)")
ns={};exec(src.split("print('=== T1")[0],ns);exec(src2[i:j],ns);import numpy as np
for K,q in((12,8),(50,2),(60,8),(120,4),(120,8)):
    s0=ns['pilot'](K,q,0,0,2000)[0];s1=ns['pilot'](K,q,.10,0,2000)[0]
    print(f'{K} kinds x {q}: true spread 10 told from 0 in {(s1>np.quantile(s0,.95)).mean():.2f}; estimate, middle 80%: {np.quantile(s1,.1):.0f} to {np.quantile(s1,.9):.0f} (true 10), {np.quantile(s0,.1):.0f} to {np.quantile(s0,.9):.0f} (true 0)')
for K,q in((12,8),(50,2)):
    for g in(.07,.15):print(f'{K} x {q}, near relative truly +{100*g:.0f}: yes in {ns["pilot"](K,q,.10,g)[2]:.2f}')
