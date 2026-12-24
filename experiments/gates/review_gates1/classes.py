# own class count: orbits under swapping/negating inputs, negating output (union-find on generators)
def app(h,f): return sum(((h>>f(i))&1)<<i for i in range(8))
def sw(a,b): return lambda i:(i&~((1<<a)|(1<<b)))|(((i>>a)&1)<<b)|(((i>>b)&1)<<a)
gens=[lambda h:app(h,sw(0,1)),lambda h:app(h,sw(1,2)),lambda h:app(h,lambda i:i^1),lambda h:h^255]
p=list(range(256))
def fd(x):
    while p[x]!=x: x=p[x]
    return x
for h in range(256):
    for g in gens:
        a,b=fd(h),fd(g(h)); p[max(a,b)]=min(a,b)
def nd(h): return sum(any(((h>>i)^(h>>(i^(1<<b))))&1 for i in range(8)) for b in range(3))
cl={}
for h in range(256): cl.setdefault(fd(h),[]).append(h)
if __name__=='__main__':
    print('classes',len(cl),'with >=2 inputs',sum(nd(k)>=2 for k in cl))
    for k,v in sorted(cl.items()): print(k,'inputs',nd(k),'members',len(v))
