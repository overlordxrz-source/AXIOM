from lib import *
w=World(); w.B=w.band(w.X); A=starts(w); T=10; se=np.isin(w.mod,list(seenfiles(w))); print("problems",w.N,"starts",len(A))
rng=np.random.default_rng(1)
def go(w,A,T=10,extra=True):
    V={}; put=lambda k,g:V.setdefault(k,[]).append(w.overlap(g))
    for a in A:
        put("file order",w.order(a,T)); put("all-knowing",w.oracle(a,T)); put("grown",w.grown(a,T))
        if extra:
            put("grown, no nearness",w.grown(a,T,0)); put("start only",w.start(a,T)); put("better all-knowing",w.oracle(a,T,"ratio",20))
            put("by lot anywhere",np.r_[a,a+1+rng.choice(w.W,T-1,replace=False)])
    return {k:np.array(v) for k,v in V.items()}
if __name__=="__main__":
    V=go(w,A); table(w,A,V); print("share of better room, grown:",f(boot(w.mod[A],V["grown"]-V["file order"],V["better all-knowing"]-V["file order"])))
    print("grown - no nearness",f(boot(w.mod[A],V["grown, no nearness"]-V["file order"])))
    for b in (5,10): print("bootstrap in blocks of",b,"neighbouring files:",f(boot(w.mod[A],V["grown"]-V["file order"],V["all-knowing"]-V["file order"],block=b)))
    M=w.mod[A]; dg=V["grown"]-V["file order"]; r=V["all-knowing"]-V["file order"]
    print("-- groups better/equal/worse",(dg>1e-9).sum(),(abs(dg)<1e-9).sum(),(dg<-1e-9).sum(),"median",np.median(dg))
    ms=np.unique(M); e=np.array([dg[M==m].sum() for m in ms]); o=np.argsort(-e); print("files up/down",(e>0).sum(),(e<0).sum(),"top file gains",e[o[:6]].round(2),"bottom",e[o[-6:]].round(2),"total",e.sum().round(2))
    for t in (1,3,5,10): i=~np.isin(M,ms[o[:t]]); j=~np.isin(M,ms[np.argsort(-np.array([(M==m).sum() for m in ms]))[:t]]); print("without the",t,"best files",f(boot(M[i],dg[i],r[i])),"| without the",t,"biggest files",f(boot(M[j],dg[j],r[j])))
    fm=np.array([dg[M==m].mean() for m in ms]); print("each file counted once: gain",fm.mean().round(4),"+-",(1.96*fm.std()/len(fm)**.5).round(4))
    for q in range(4): i=w.fam[A]==q; print("family",q,i.sum(),f(boot(M[i],dg[i],r[i])),"without it",f(boot(M[~i],dg[~i],r[~i])))
    inw=np.array([se[a+1:a+1001].mean() for a in A]); print("part of a window in seen files",inw.mean().round(3)); 
    # unseen only: candidates in seen files removed for every arm
    U={}
    for a in A:
        m=~se[a+1:a+1001]; c=a+1+np.flatnonzero(m)
        U.setdefault("file order",[]).append(w.overlap(np.r_[a,c[:9]])); U.setdefault("all-knowing",[]).append(w.overlap(w.oracle(a,10,mask=m))); U.setdefault("grown",[]).append(w.overlap(w.grown(a,10,mask=m)))
    U={k:np.array(v) for k,v in U.items()}; print("-- candidates from unseen files only"); table(w,A,U)
    # all other unseen starts: a second draw
    al=np.flatnonzero(~se[:w.N-1000]); al=np.setdiff1d(al,A); A2=np.random.default_rng(77).choice(al,6000,replace=False); print("-- 6,000 other unseen starts"); table(w,A2,go(w,A2,extra=False))
    # facts that exist before the group starts
    sh=[];ol=[]
    for a in A:
        for lab,g in (("o",w.order(a,10)),("k",w.grown(a,10))):
            u=np.concatenate([w.need[i] for i in g]); x,c=np.unique(u,return_counts=True); old=w.cols[x]<w.P[a]; ol.append((lab,(c-1)[old].sum(),(c-1).sum(),len(u)))
    for lab in "ok": q=np.array([x[1:] for x in ol if x[0]==lab]).sum(0); print("repeated needs",lab,"existing before the first problem:",(q[0]/q[1]).round(3))
