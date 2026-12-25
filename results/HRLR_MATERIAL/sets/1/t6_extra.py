from common import *
import json
M={}; [M.update(json.load(open(f'main_{n}_{m}.json'))) for n in(1,2,4,8) for m in(1,4)]; t0=time.time()
print('case C, 1 problem 1 answer, right/wrong runs at exactly 3000 kinds, 6000 runs: below .80 means "over 3000"')
for nm,k in(('difficulty not shared D0',dict(D=0.)),('difficulty weak D.3',dict(D=.3)),('unfavourable D.3 T.3 spread20',dict(D=.3,T=.3,cov=effcov('base',20)))):
    print(' ',nm,dict(zip(VERD,simbin(['C'],1,1,[3000],6000,[9,1],**k)[0]['C'][0].round(4).tolist())),f'[{time.time()-t0:.0f}s]',flush=True)
print('one number for all six cases = the number case C needs; verdict shares (4000 runs)')
for n,m in((1,1),(4,1),(8,1),(1,4),(8,4)):
    K=M[f'C{n}{m}']['K']; p,_=simbin(list(CASES),n,m,[K],4000,[10,n,m])
    print(f' n{n} m{m} K{K}: '+' | '.join(f'{c} '+' '.join(f'{v[:2]} {x:.3f}' for v,x in zip(VERD,p[c][0])) for c in CASES),f'[{time.time()-t0:.0f}s]',flush=True)
print('table (kinds) and total answers for all 8 arms')
for c in CASES: print(c,' '.join(f"{n}/{m}: {M[f'{c}{n}{m}']['K']} ({M[f'{c}{n}{m}']['K']*n*m*8})" for m in(1,4) for n in(1,2,4,8)))
r=[M[k]['K']/M[k]['norm'] for k in M]; print('right/wrong K over bell-curve K, 48 cells: mean %.3f min %.3f max %.3f'%(np.mean(r),min(r),max(r)))
w=[M[k]['P'][VERD.index(WANT[k[0]])] for k in M]; print('fresh runs at chosen K: mean %.4f min %.4f max %.4f'%(np.mean(w),min(w),max(w)))
