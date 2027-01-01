import sys; n=int(sys.argv[1]); sys.argv=['c',str(n)]; sys.path.insert(0,'experiments/VIEWPRICE'); import count as c, numpy as np, itertools
N=1<<n; F=np.arange(1<<N,dtype=np.uint64); G=((F[:,None]>>np.arange(N,dtype=np.uint64))&np.uint64(1)).astype(np.int8); C=c.const(G)
least=np.array([c.solve(C,c.one[d]) for d in range(n)]); avg=c.solve(C,c.STRICT[0]); no=avg>least.sum(0)
print(n,"questions",len(F),"without one way for all prices",int(no.sum()))
if no.any():
    w=G.sum(1); k=np.flatnonzero(no); i=k[np.lexsort((k,np.minimum(w,N-w)[k]))]; print("fewest yes",[(int(j),int(w[j])) for j in i[:6]]); j=i[0]; print("yes worlds",[format(x,f"0{n}b") for x in np.flatnonzero(G[j])],"least",least[:,j],"avg",avg[j])
    for name,p in (("d",[1]*n),("d^2",[2*d+1 for d in range(n)]),("2^d",[2**d for d in range(n)]),("late",[1]*(n-1)+[1000]),("early",[1000]+[1]*(n-1))): print(name,int(c.solve(C[:,[j]],np.array(p,np.int64))[0]))
