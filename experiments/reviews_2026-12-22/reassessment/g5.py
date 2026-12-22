exec(open('g2.py').read().split('for r in (2,3):')[0])
# twelve problems per domain, names re-dealt per problem's concept; only the COUNT of relevant readings is carried over between domains
for r in (2,3):
    T=np.zeros((12,4))
    for rep in range(12):
        cnt={k:.05 for k in range(1,6)}
        for dom in range(4):
            z=sum(cnt.values()); S=sum(1<<int(i) for i in rng.permutation(N)[:r]); T[rep,dom]=ask({k:v/z for k,v in cnt.items()},S)[0]; cnt[r]+=12
    m=T.mean(0); print(r,'roles: questions in domains 1-4',np.round(m,1),'saving against domain 1: %',np.round(100*(1-m/m[0])),' 95%% half-width of domain 4: %.1f'%(2.2*T[:,3].std(ddof=1)/12**.5))
