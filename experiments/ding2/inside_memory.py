# what in the optimiser's memory (AdamW: m = running mean of the gradient, v = running mean of its square) separates fast from slow? exploratory. python3 experiments/ding2/inside_memory.py
import torch,glob,re,math,numpy as np,warnings; warnings.simplefilter('ignore')
from scipy.stats import spearmanr
N=['x','k','a','ab','b','bb','out']
def look(f):
    B=torch.load(f); o=B['opt']['state']; r={}
    for i,n in enumerate(N):
        v=o[i]['exp_avg_sq']; m=o[i]['exp_avg']
        if n=='k': v=v[:1]; m=m[:1]      # only the practice token was ever used
        r['v_'+n]=math.log2(v.mean().sqrt().item()); r['m_'+n]=math.log2(m.pow(2).mean().sqrt().item())
    r['v_all']=math.log2(math.sqrt(sum(o[i]['exp_avg_sq'].sum().item() for i in range(7)))); r['m_all']=math.log2(math.sqrt(sum(o[i]['exp_avg'].pow(2).sum().item() for i in range(7)))); r['pu']=B['pupdates'] if 'pupdates' in B else o[0]['step'].item(); return r
if __name__=='__main__':
    print('TWINS of 212: log2 of the typical gradient size remembered (sqrt of v), per table')
    for i in range(1,10):
        f=f'scratch/ding2/twins/s212_n{i}'
        try: q=look(f+'.pt')
        except FileNotFoundError: continue
        T=[re.search(r'jump (\S+)',l).group(1) for l in open(f+'.txt')]; print(i,'/'.join(T),'| v_all %.2f m_all %.2f |'%(q['v_all'],q['m_all']),' '.join('%s %.2f'%(n,q['v_'+n]) for n in N),'| practice',int(q['pu']))
    J={}
    for f in glob.glob('results/DING2/cross1/p1/*.txt'):
        for l in open(f):
            m=re.match(r'CELL state (\d+) split (\d+) luck (\d+).*jump (\S+)',l); v=m.group(4); J.setdefault(int(m.group(1)),[]).append(math.log2(8000 if v=='none' else int(v)))
    R={s:look(f'scratch/ding2/states/state{s}_p1.pt') for s in range(201,225)}; t=np.array([np.mean(J[s]) for s in R])
    print('24 networks of CROSS1: rank correlation of the remembered gradient size at the end of practice with the time (mean of six cells)')
    for k in R[201]: c=spearmanr([R[s][k] for s in R],t); print('  %-6s %.2f p %.3f'%(k,c[0],c[1]))
    for s in sorted(R,key=lambda s:np.mean(J[s])): print(s,'time %5.0f v_all %.2f m_all %.2f practice %d'%(2**np.mean(J[s]),R[s]['v_all'],R[s]['m_all'],R[s]['pu']))
