import sys; sys.argv=[sys.argv[0],'x','19','0']+sys.argv[1:]; import mine as Q, layer2 as M, numpy as np
if __name__=='__main__':
    for j in sys.argv[4:]:
        w,a,s=j.split(':'); H=dict(Q.G); H['S']=Q.world(w,a,int(s)); r=M.test(H,-20,say=lambda *x:0,workers=4); v1=max(r['pu'],r['pd'],r['ps'])<=.05 and r['gain']>M.MARGIN
        print(w,a,'seed',s,'with 19 lots: V1','YES' if v1 else 'no','LAW','YES' if v1 and r['kind']<=.05 else 'no','trained %.3f untrained %.3f lots mean %.3f highest %.3f p lot %.3f pu %.4f pd %.4f kind p %.4f'%(r['tr'],r['un'],np.mean(r['lots']),max(r['lots']),r['ps'],r['pu'],r['pd'],r['kind']),flush=True)
