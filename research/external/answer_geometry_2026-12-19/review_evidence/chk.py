import an,numpy as np,experiment as X,json
from multiprocessing import Pool
keys=['PC1','mean_T1','logit_sum(T=inf)','PC1_of_logits','mean_T8','ridge_h_onemove','ridge_logits_onemove','ridge_h_six2100','ridge_logits_six2100','start','start+signs']
orig=an.paths
def show(n,o):
    print(n,'argmax acc',round(np.mean([x['R']['acc_round:argmax'] for x in o]),4)); 
    for k in keys: print('   ',k,round(np.mean([x['R']['order:'+k] for x in o]),4),np.round([x['R']['order:'+k] for x in o],3).tolist())
if __name__=='__main__':
    show('seeds0-4 fresh panels',[an.run(('arithmetic',s)) for s in range(5)])
    an.paths=lambda T,d,seed,tag: X.paths(T,d) if tag==1 else orig(T,d,seed,tag)
    show('seeds0-4 author panel',[an.run(('arithmetic',s)) for s in range(5)])
    o=[an.run(('arithmetic',s)) for s in range(1000,1040)]
    print('fresh seeds on author panel: PC1',np.mean([x['R']['order:PC1'] for x in o]),'mean',np.mean([x['R']['order:mean_T1'] for x in o]))
    a=[x for x in json.load(open('an.json')) if x['world']=='arithmetic']; v=np.array([x['R']['order:PC1'] for x in a]); d=v-np.array([x['R']['order:mean_T1'] for x in a])
    print('seed sd PC1',v.std(ddof=1),'range',v.min(),v.max(),'sd diff',d.std(ddof=1)); r=np.random.default_rng(0)
    m=np.array([d[r.choice(40,5,replace=False)].mean() for _ in range(20000)]); mv=np.array([v[r.choice(40,5,replace=False)].mean() for _ in range(20000)])
    print('random 5 of 40: diff<=0',(m<=0).mean(),'diff>=.0314',(m>=.0314).mean(),'PC1 mean>=.6734',(mv>=.6734).mean(),'sign test wins',(d>0).sum())
    from scipy.stats import ttest_1samp,wilcoxon; print(ttest_1samp(d,0),wilcoxon(d))
    print('author 5: ',ttest_1samp([.6773-.6548,.6820-.6285,.6373-.6350,.7203-.6367,.6499-.6550],0))
