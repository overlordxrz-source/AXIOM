from audit import replay
from run import oracle,methods
from tables import threshold
from itertools import combinations

gt=threshold(2,2)
assert not gt(0,2) and gt(0,3)
for m,n in ((61,12),(42,12),(193,11),(11,20)):
    for side in (4,6,8):
        for method in methods:
            for seed in range(10):
                called=[]
                def read(i,j):
                    called.append((i,j))
                    return i+(i%5+1)*j
                assert replay(m,n,read,gt,side,method,seed) is None
                assert len(set(called))==len(called)==side**2
                # Plant opposite extremes on a rectangle in the scheduled panel when present.
                def broken(i,j):
                    return 4*((i+j)%2)
                if method=='square':
                    forced=replay(m,n,broken,gt,side,method,seed)
                    if len({i%2 for i,j in called})==len({j%2 for i,j in called})==2:
                        assert forced
    print(m,n,'clean panels and positive square controls OK')
for length in range(2,9):
    entries=[(i,j,0 if j==i else 4 if j==(i+1)%length else 2) for i in range(length) for j in range(length)]
    assert oracle(entries,gt)
    for k,item in enumerate(entries):
        assert oracle(entries[:k]+entries[k+1:],gt)==(item[2]==2)
    print('minimal cycle length',length,'requires',2*length)
print('PASS')
