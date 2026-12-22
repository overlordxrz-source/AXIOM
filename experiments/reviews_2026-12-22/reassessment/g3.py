exec(open('g2.py').read().split('for r in (2,3):')[0])
for r in (2,3):
    a=[];b=[]
    for rep in range(40):
        S=sum(1<<int(i) for i in rng.permutation(N)[:r]); a.append(ask({k:.2 for k in range(1,6)},S)[0]); b.append(ask({r:1.},S)[0])
    print(r,'roles: number of roles unknown %.1f +- %.1f | number known (the most this kind of experience can give) %.1f +- %.1f | saving %.0f%%'%(np.mean(a),1.96*np.std(a)/40**.5,np.mean(b),1.96*np.std(b)/40**.5,100*(1-np.mean(b)/np.mean(a))))
