"""How many KINDS does T1 need if each kind holds only 1, 2 or 4 problems instead of 8? The model is the size reviewer's (review_v3_size/t1_size.py), unchanged; only the shape is varied. Four answers per problem and arm.
Old pass rule (package beats nothing, random, false): the newer second half is not in this model. Assumed, not measured: gain differs between kinds by 10 points."""
src=open('../review_v3_size/t1_size.py').read().split("print('check at")[0]; exec(src)
Ks=[60,80,100,120,140,160,180,200,220,240,260,280,300,320,340,360,380,400,450,500,550,600,700,800]
f=lambda K,m:'over 800' if K is None else f'{K:4d} kinds, {K*m:5d} problems'
for mode in('same','wider'):
    for m in(1,2,4,8):
        a,b,c=(kinds(m,l,.10,mode,tries=4) for l in(.05,.07,0)); print(f'{mode:5s} {m} per kind | lead 5 seen in 8 of 10: {f(need(*a,0),m)} | lead 7: {f(need(*b,0),m)} | useless stopped in 8 of 10: {f(need(*c,1),m)}',flush=True)
