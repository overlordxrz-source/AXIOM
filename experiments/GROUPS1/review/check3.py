from lib import *
# order-only rivals (exploratory; chosen after the main number was known); the choice of the best is made on the SEEN files
w=World(); w.B=w.band(w.X); A=starts(w); se=np.isin(w.mod,list(seenfiles(w))); As=np.random.default_rng(4).permutation(np.flatnonzero(se[:w.N-1000]))[:3000]
end=np.searchsorted(w.mod,w.mod,"right"); beg=np.searchsorted(w.mod,w.mod,"left")
size=np.diff(w.S.indptr)
def rivals(a):
    c=np.arange(a+1,a+1001); r={"file order":c[:9]}
    for s in (2,3,5): r[f"every {s}th"]=c[::s][:9]
    for s in (1,2,5): r[f"leave out the first {s}"]=c[s:s+9]
    L=end[a]-beg[a]; same=c[c<end[a]]; r["same file, filled at even steps"]=c[:9] if len(same)<9 else c[:9]
    if len(same)<9:   # end of the file: what is missing comes from the same relative place / from after the next file's start
        nx=c[c>=end[a]]; g=9-len(same); rel=(a-beg[a])
        if len(nx): m=nx[0]; e=end[m]; p=min(m+rel,max(m,e-g)); q=np.arange(p,p+g); q=q[q<a+1001]; r["end of file: same place in the next file"]=np.r_[same,q] if len(q)==g else c[:9]
        big=[x for x in np.unique(w.mod[nx]) if (w.mod[nx]==x).sum()>=g]; r["end of file: next file that is long enough"]=np.r_[same,nx[w.mod[nx]==big[0]][:g]] if big else c[:9]
    for k in ("end of file: same place in the next file","end of file: next file that is long enough"): r.setdefault(k,c[:9])
    r["raw nearest in the file, no samename"]=c[~z["samename"][w.P[c]]][:9]
    del r["same file, filled at even steps"]; return r
for lab,Q in (("seen files",As),("registered unseen starts",A)):
    V={}
    for a in Q:
        for k,g in rivals(a).items(): V.setdefault(k,[]).append(w.overlap(np.r_[a,g]))
        V.setdefault("all-knowing",[]).append(w.overlap(w.oracle(a,10))); V.setdefault("grown",[]).append(w.overlap(w.grown(a,10)))
    V={k:np.array(v) for k,v in V.items()}; print("==",lab); table(w,Q,V)
    l=end[Q]-1-Q>=9; M=w.mod[Q]; d=V["grown"]-V["file order"]; r=V["all-knowing"]-V["file order"]
    print("starts with 9 later problems in their file",l.mean().round(3),f(boot(M[l],d[l],r[l])),"| near the end of the file",f(boot(M[~l],d[~l],r[~l])))
