from t3c import go,T
print('=== STARTS. T3 finding, fields as given, 8 fields in turn: pass at lead 7 | 10 ; useless stopped')
for K in(120,200):
    for ss in(.03,.05,.08,.15):
        print(f'   {K} kinds x 8, starts vary {100*ss:2.0f}: '+' ; '.join(f'{R} starts %.2f | %.2f ; %.2f'%(go([.07,0,0,0,0,0,.22],T,K,8,ss,.10,.30,R,8,True)[0],go([.10,0,0,0,0,0,.25],T,K,8,ss,.10,.30,R,8,True)[0],go([0]*6+[.2],T,K,8,ss,.10,.30,R,8,True)[1]) for R in(5,10)))
