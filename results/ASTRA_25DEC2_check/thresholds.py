import sys; sys.path.insert(0,'results/ASTRA_25DEC2_check'); exec(open('results/ASTRA_25DEC2_check/range.py').read().split("if __name__=='__main__':")[0])
f=lambda m:float(M.loss(M.ints(A),M.ints(B),M.hexa(m))[0])
for x in(.05,.1,1.,10.,50.):
    lo,hi=1e3,1e13
    while hi/lo>1.001:
        m=(lo*hi)**.5
        if f(m)>=x: hi=m
        else: lo=m
    print("Astra's example: extra cost reaches %g%% once a price may be %.3g times another"%(100*x,hi))
# memory price = waiting price, the only direction the author scanned
for x in(2.0e7,2.1e7,1e8): p=(F(x),1,1); a=[M.dot(r,p) for r in A]; b=[M.dot(r,p) for r in B]; print('  prices %.1e : 1 : 1, borrowed method costs %.3f times the cheapest'%(x,float(a[b.index(min(b))]/min(a))))
