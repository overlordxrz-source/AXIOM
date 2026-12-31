from lib import *
w0=World(); w0.B=w0.band(w0.X); sf=list(seenfiles(w0)); near=np.zeros(n,bool); rng=np.random.default_rng(2)
for back in range(1,1001): i=np.flatnonzero(w0.B[:w0.N-back,back]>=.8); near[w0.P[i+back]]=True
for lab,keep in (("registered pool",None),("without likeness>=.8 and samename",~near&~z["samename"])):
    w=World(keep=keep); w.B=w.band(w.X); end=np.searchsorted(w.mod,w.mod,"right")
    A=starts(w) if keep is None else rng.permutation(np.flatnonzero(~np.isin(w.mod,sf)[:w.N-1000]))[:3000]; A=A[end[A]-1-A>=9]; V={}
    for a in A:
        own=np.arange(a+1,min(end[a],a+1001)); s=w.B[a,own-a]; put=lambda k,g:V.setdefault(k,[]).append(w.overlap(np.r_[a,g]))
        put("file order",own[:9]); put("all-knowing",w.oracle(a,10)[1:]); put("grown (.2 nearness)",w.grown(a,10)[1:]); put("grown, statements only",w.grown(a,10,0)[1:]); put("start only",w.start(a,10)[1:]); put("start only, inside the file",own[np.argsort(-s,kind="stable")[:9]])
        put("by lot in the file",rng.choice(own,9,replace=False)); put("by lot anywhere",a+1+rng.choice(1000,9,replace=False))
    V={k:np.array(v) for k,v in V.items()}; print("==",lab,"; starts with 9 later problems in the file:",len(A)); table(w,A,V); M=w.mod[A]
    print("order - lot in file",f(boot(M,V["file order"]-V["by lot in the file"])),"start only - lot in file",f(boot(M,V["start only"]-V["by lot in the file"])),"start only inside file - lot",f(boot(M,V["start only, inside the file"]-V["by lot in the file"])))
    big=end[A]-1-A>=50; print("files with 50 or more left:",big.sum(),{k:v[big].mean().round(3) for k,v in V.items()})
