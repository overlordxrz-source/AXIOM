# exact: 3 variables, all 256 functions. AND/OR over literals. formula size in gates (tree) and circuit size (shared), literals free
import itertools, collections
M=255; V=[0b10101010,0b11001100,0b11110000]; L=[*V,*(M^v for v in V)]
F={v:0 for v in L}; lev={0:set(L)}
for g in range(1,30):
    new=set()
    for a in range(g):
        b=g-1-a
        if a>b or a not in lev or b not in lev: continue
        for x in lev[a]:
            for y in lev[b]:
                for z in (x&y,x|y):
                    if z not in F: new.add(z)
    for z in new: F[z]=g
    lev[g]=new
    if len(F)==256: break
# circuits: iterative deepening; inversion free (a stored gate usable negated)
C={v:0 for v in L}
def go(have,left,start):
    if left==0: return
    H=sorted(have)
    for i,x in enumerate(H):
        for y in H[i+1:]:
            z=x&y
            if z in have or z in(0,M): 
                if z not in C: C[z]=start+1; C[M^z]=start+1
                continue
            for w in (z,M^z):
                if C.get(w,99)>start+1: C[w]=start+1
            if left>1: go(have|{z,M^z},left-1,start+1)
import sys
for d in range(1,5): go(frozenset(L),d,0)
p=V[0]^V[1]^V[2]
print('functions reached by formulas',len(F),'largest formula',max(F.values()),'parity3 formula gates',F[p])
print('xor2 formula gates',F[V[0]^V[1]],'circuit',C.get(V[0]^V[1]))
gap=collections.Counter(F[f]-C[f] for f in F if f in C); print('formula minus circuit, functions with circuits of at most 4 gates:',dict(sorted(gap.items())),'not reached',256-len(C))
print('parity3 circuit gates <= 6 (two xors of 3)')
