# model fully right, some object always fits; the only splitting question is a square root of c mod p; calculation counted in multiplications
import random
rng=random.Random(5)
def isp(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
ps=[p for p in range(100003,130000,2) if p%4==3 and isp(p)]
sea=[];rul=[]
def pw(b,e,p):
    r=1;c=0
    while e:
        if e&1:r=r*b%p;c+=1
        b=b*b%p;c+=1;e>>=1
    return r,c
for _ in range(200):
    p=rng.choice(ps);x=rng.randrange(1,p);c=x*x%p;o=rng.randrange(p);n=0
    while True:
        n+=1;s=(o+n)%p
        if s*s%p==c:break
    sea.append(n);r,k=pw(c,(p+1)//4,p);assert r*r%p==c;rul.append(k+1)
print("model's own search for a splitting question: mean %d multiplications; rule c^((p+1)/4): %.0f; questions asked: 1 in both"%(sum(sea)/200,sum(rul)/200))
