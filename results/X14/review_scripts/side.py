import json,numpy as np
L=lambda w,s:json.load(open(f'results/X14/A_{w}_{s}.json'))['rec']
for q in('match','acc'):
    print(q); print('seed/pop  '+'  '.join(f'{n:>11s}' for n in('true','none','none_c','met','ref','gw','isomap','pca','ica','oracle')))
    M=[]
    for s in range(6):
        g=lambda w,n:np.mean([r['r'][n][q] for r in L(w,s)]); row=[(g('new',n),g('asym',n)) for n in('true','none','none_c','met','ref','gw','isomap','pca','ica','oracle')]; M.append([a-b for a,b in row]); print(f'{s}        ','  '.join(f'{a:5.1f}({a-b:+5.1f})' for a,b in row),f' true-none {row[0][0]-row[1][0]:+.1f}')
    M=np.array(M); print('corr of changes true vs gw',np.corrcoef(M[:,0],M[:,5])[0,1].round(2))
