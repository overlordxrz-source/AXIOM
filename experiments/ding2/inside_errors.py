import numpy as np,sys
P=59; a=np.repeat(np.arange(P),P-1); k=np.tile(np.arange(1,P),P)
for f in sys.argv[1:]:
    d=np.load(f); t=d['t']; acc=d['v'][:,0]; un=d['unseen']; F=np.clip(np.fft.rfft(d['mun'][-1]).real[1:],0,None); w=int(F.argmax())+1
    print(f.split('/')[-1],'jump',int(d['jump']),'wave',w)
    for goal in (.3,.5,.75,.9):
        if not (acc>=goal).any(): continue
        i=int(np.argmax(acc>=goal)); m=d['miss'][i][un]; bad=m!=0; ek=np.array([bad[k[un]==z].mean() for z in range(9,P)]); ex=np.array([bad[a[un]==z].mean() for z in range(P)]); nk=np.mean([(k[un]==z).sum() for z in range(9,P)]); nx=np.mean([(a[un]==z).sum() for z in range(P)]); q=bad.mean()
        ey=np.array([bad[(a[un]+k[un])%P==z].mean() for z in range(P)])
        off=(m[bad].astype(int)*w)%P; off=np.minimum(off,P-off); h=np.histogram(off,bins=[0,3,6,12,18,24,30])[0]/bad.sum()
        ex_sd=np.sqrt(q*(1-q)/nx); ek_sd=np.sqrt(q*(1-q)/nk)
        print('  t %5d acc %.2f | spread of the error rate over k %.2f, over x %.2f, over answers %.2f (by chance %.2f %.2f) | k all wrong %d, k all right %d of 50 | distance on the wave 0-2,3-5,6-11,12-17,18-23,24-29:'%(t[i],acc[i],ek.std(),ex.std(),ey.std(),ek_sd,ex_sd,(ek>=.99).sum(),(ek<=.01).sum()),' '.join('%.2f'%z for z in h))
